"""Check the files Dify resolves from the checkout, without calling the API."""
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
def config(rel):
    return yaml.safe_load((ROOT / rel).read_text(encoding="utf-8"))

class CheckoutTest(unittest.TestCase):
    def test_manifest_references_resolve(self):
        manifest = config("manifest.yaml")
        self.assertTrue((ROOT / "_assets" / manifest["icon"]).is_file())
        for provider_file in manifest["plugins"]["tools"]:
            provider = config(provider_file)
            self.assertTrue((ROOT / provider["extra"]["python"]["source"]).is_file())
            for tool_file in provider["tools"]:
                tool = config(tool_file)
                self.assertTrue((ROOT / tool["extra"]["python"]["source"]).is_file())
