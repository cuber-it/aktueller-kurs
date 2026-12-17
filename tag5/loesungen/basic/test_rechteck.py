import unittest
from tag5.loesungen.basic.rechteck import Rechteck


class TestRechteck(unittest.TestCase):
    def test_berechnungen(self):
        r = Rechteck(4, 3)
        self.assertEqual(r.flaeche(), 12)
        self.assertEqual(r.umfang(), 14)
        self.assertFalse(r.ist_quadrat())

    def test_quadrat(self):
        self.assertTrue(Rechteck(5, 5).ist_quadrat())

    def test_ungueltige_seiten(self):
        for b, h in [(0, 3), (3, 0), (-1, 4), (4, -1)]:
            with self.subTest(b=b, h=h):
                with self.assertRaises(ValueError):
                    Rechteck(b, h)


if __name__ == "__main__":
    unittest.main()
