"""Gemini export regressions. No host import or model execution."""
import importlib.util
import io
import json
from pathlib import Path
import unittest
import zipfile

spec = importlib.util.spec_from_file_location('gemini_export', Path(__file__).with_name('build_gemini.py'))
gemini = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gemini)


class GeminiExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = gemini.export_payload()
        cls.plugin = gemini.builder()
        cls.canonical = cls.plugin.payload(gemini.ROOT)
        cls.manifest = json.loads(cls.files['export-manifest.json'])

    def test_apps_single_entrypoint_and_source_identity(self):
        self.assertEqual(len(self.manifest['apps']), 11)
        for name, record in self.manifest['apps'].items():
            with self.subTest(archive=name), zipfile.ZipFile(io.BytesIO(self.files[name])) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual([p for p in archive.namelist() if Path(p).name.lower() == 'skill.md'], ['SKILL.md'])
                for path in archive.namelist():
                    self.assertEqual(archive.read(path), self.canonical[f"skills/{record['source_skill']}/{path}"])
                self.assertFalse(any(p.startswith(('tests/', 'agents/')) for p in archive.namelist()))

    def test_cli_and_knowledge_cover_every_runtime_resource(self):
        groups = self.manifest['knowledge_groups']
        self.assertEqual(sorted(s for slugs in groups.values() for s in slugs),
                         sorted(self.manifest['source_skill_versions']))
        for name, data in self.canonical.items():
            if not name.startswith('skills/') or '/agents/' in name:
                continue
            self.assertEqual(self.files['cli/.gemini/' + name], data)
            if name.endswith('.md'):
                slug = name.split('/')[1]
                group = next(key for key, slugs in groups.items() if slug in slugs)
                knowledge = self.files[f'gems/knowledge/{group}.txt'].decode()
                self.assertIn('# RESOURCE ' + name + '\n\n' + data.decode(), knowledge)

    def test_deterministic_manifest_and_export(self):
        self.assertEqual(self.files, gemini.export_payload())
        for entry in self.manifest['files']:
            self.assertEqual(gemini.digest(self.files[entry['path']]), entry['sha256'])
        self.assertEqual(self.manifest['validation']['gemini_apps_import'], 'NOT RUN')


if __name__ == '__main__':
    unittest.main()
