import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import check, load_cartridges, load_printers


class TestPrinterTonerCartridgeCompatibilityChecker(unittest.TestCase):
    CARTRIDGES = {
        "cf258a": {"name": "CF258A",
                   "models": {"hp laserjet pro m404n",
                              "hp laserjet pro m404dn"},
                   "type": "Standard yield"},
        "tn-760": {"name": "TN-760",
                   "models": {"brother hl-l2370dw"},
                   "type": "High yield"},
    }

    def printer(self, model, cartridge):
        return {"printer": "PRN-1", "model": model,
                "cartridge": cartridge}

    def test_compatible_cartridge(self):
        label, detail = check(self.printer("HP LaserJet Pro M404n", "CF258A"),
                              self.CARTRIDGES)
        self.assertEqual(label, "COMPATIBLE")
        self.assertIn("fits HP LaserJet Pro M404n", detail)

    def test_match_is_case_insensitive(self):
        label, _ = check(self.printer("hp laserjet pro m404dn", "cf258a"),
                         self.CARTRIDGES)
        self.assertEqual(label, "COMPATIBLE")

    def test_incompatible_model(self):
        label, detail = check(self.printer("Brother HL-L2350DW", "TN-760"),
                              self.CARTRIDGES)
        self.assertEqual(label, "INCOMPATIBLE")
        self.assertIn("does not list Brother HL-L2350DW", detail)

    def test_unknown_cartridge(self):
        label, detail = check(self.printer("HP LaserJet Pro M404n", "XX-9999"),
                              self.CARTRIDGES)
        self.assertEqual(label, "UNKNOWN CARTRIDGE")
        self.assertIn("not in the compatibility list", detail)

    def test_load_cartridges_reads_sample(self):
        cartridges = load_cartridges(
            os.path.join(os.path.dirname(__file__),
                         "sample-cartridges.csv"))
        self.assertEqual(len(cartridges), 4)
        self.assertEqual(len(cartridges["cf258x"]["models"]), 2)

    def test_load_printers_reads_sample(self):
        printers = load_printers(
            os.path.join(os.path.dirname(__file__), "sample-printers.csv"))
        self.assertEqual(len(printers), 6)
        labels = [check(p, load_cartridges(
            os.path.join(os.path.dirname(__file__),
                         "sample-cartridges.csv")))[0] for p in printers]
        self.assertEqual(labels.count("COMPATIBLE"), 3)
        self.assertEqual(labels.count("INCOMPATIBLE"), 2)
        self.assertEqual(labels.count("UNKNOWN CARTRIDGE"), 1)


if __name__ == "__main__":
    unittest.main()
