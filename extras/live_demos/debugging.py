"""Eine flache Kopie und ein Regressionstest."""
import unittest


def neuer_kontakt(name, vorlage):
    return {"name": name, "nummern": list(vorlage["nummern"])}


class TestKontakt(unittest.TestCase):
    def test_nummern_sind_unabhaengig(self):
        vorlage = {"nummern": []}
        anna = neuer_kontakt("Anna", vorlage)
        ben = neuer_kontakt("Ben", vorlage)
        anna["nummern"].append("123")
        self.assertEqual(ben["nummern"], [])
        self.assertEqual(vorlage["nummern"], [])


if __name__ == "__main__":
    vorlage = {"nummern": []}
    a = vorlage.copy()
    b = vorlage.copy()
    a["nummern"].append("123")
    print("Unerwartet geteilt:", b, flush=True)
    unittest.main()
