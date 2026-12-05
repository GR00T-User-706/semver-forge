import tempfile
import unittest
from pathlib import Path

from semver_forge.discovery import discover
from semver_forge.errors import ConfigError
from semver_forge.master import load_master_config, master_project_metadata


class MasterConfigTests(unittest.TestCase):
    def test_missing_master_config_returns_none(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertIsNone(load_master_config(root))
            self.assertEqual(master_project_metadata(root), {})

    def test_master_config_project_metadata_is_read(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".forge.toml").write_text(
                '[project]\nname = "master-app"\ndescription = "Master wins"\n',
                encoding="utf-8",
            )
            self.assertEqual(
                master_project_metadata(root),
                {"name": "master-app", "description": "Master wins"},
            )

    def test_master_config_takes_precedence_in_discovery(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "pyproject.toml").write_text(
                '[project]\nname = "py-app"\ndescription = "From pyproject"\nversion = "1.0.0"\n',
                encoding="utf-8",
            )
            (root / ".forge.toml").write_text('[project]\nname = "master-app"\n', encoding="utf-8")
            result = discover(root)
            self.assertEqual(result["project"]["name"], "master-app")
            self.assertEqual(result["project"]["description"], "From pyproject")

    def test_invalid_master_config_raises_config_error(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".forge.toml").write_text("[project\nname = ", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_master_config(root)


if __name__ == "__main__":
    unittest.main()
