import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CRM_DIR = ROOT / "examples" / "external-crm-consumer"


class ExternalCrmConsumerTests(unittest.TestCase):
    def test_files_exist(self):
        self.assertTrue((CRM_DIR / "README.md").is_file())
        self.assertTrue((CRM_DIR / "src" / "app.ts").is_file())

    def test_only_imports_public_platform_kernel(self):
        source = (CRM_DIR / "src" / "app.ts").read_text(encoding="utf-8")
        imports = re.findall(r"""from\s+["']([^"']+)["']""", source)
        self.assertEqual(imports, ["@vibress/platform-kernel"])
        self.assertIn('asApplicationId("external-crm")', source)
        self.assertIn('permission: "deals.approve"', source)
        self.assertIn('path: "/crm/deals/:dealId/approve"', source)
        self.assertIn('auth: "member"', source)

    def test_provenance_is_documented(self):
        readme = (CRM_DIR / "README.md").read_text(encoding="utf-8")
        self.assertIn("9b45e0278845c80448744e3a3926ef91d0acdab7", readme)


if __name__ == "__main__":
    unittest.main()
