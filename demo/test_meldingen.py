import json
import unittest

from meldingen import ERASE_LINE, FIXTURE, verify_pair


class Meldingspaar(unittest.TestCase):
    def setUp(self):
        self.lines = FIXTURE.read_text(encoding="utf-8").splitlines()
        self.prefixed = [ERASE_LINE + line for line in self.lines]

    def test_leesfout_is_reproduceerbaar(self):
        with self.assertRaises(json.JSONDecodeError) as failure:
            verify_pair(self.prefixed, clean=False)
        self.assertEqual(failure.exception.pos, 0)

    def test_gelijke_fingerprint_na_correctie(self):
        self.assertEqual(verify_pair(self.prefixed), "demo-01")

    def test_normale_regels_blijven_werken(self):
        self.assertEqual(verify_pair(self.lines), "demo-01")

    def test_ander_alarm_geeft_geen_herstel(self):
        self.lines[1] = self.lines[1].replace("demo-01", "demo-02")
        with self.assertRaisesRegex(ValueError, "andere melding"):
            verify_pair(self.lines)

    def test_ontbrekend_of_extra_bericht(self):
        for lines in ([], self.lines[:1], self.lines + self.lines):
            with self.subTest(count=len(lines)), self.assertRaisesRegex(ValueError, "twee"):
                verify_pair(lines)

    def test_omgekeerde_volgorde(self):
        with self.assertRaisesRegex(ValueError, "eerst firing"):
            verify_pair(self.lines[::-1])

    def test_onbekende_prefix_of_kapotte_json(self):
        for bad in ("\x1b[31m" + self.lines[0], ERASE_LINE + "{", "tekst"):
            with self.subTest(bad=bad), self.assertRaises(json.JSONDecodeError):
                verify_pair([bad, self.lines[1]])

    def test_ongeldige_inhoud(self):
        for value in (None, [], {}, {"status": "firing"}, {"status": "firing", "fingerprint": " "},
                      {"status": "firing", "fingerprint": 2}, {"status": "open", "fingerprint": "x"}):
            with self.subTest(value=value), self.assertRaises(ValueError):
                verify_pair([json.dumps(value), self.lines[1]])


if __name__ == "__main__":
    unittest.main()
