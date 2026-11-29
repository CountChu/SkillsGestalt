"""Unit tests of the python kernel, scripts/convert.py. Standard library only."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import convert  # noqa: E402


class LengthAndWeight(unittest.TestCase):
    def test_metre_to_foot(self):
        a = convert.convert("length", "1", "m", "ft")
        self.assertTrue(a["ok"])
        self.assertAlmostEqual(a["result"], 3.28083989501, places=9)

    def test_mile_to_kilometre(self):
        self.assertEqual(convert.convert("length", "1", "mi", "km")["result"], 1.609344)

    def test_pound_to_kilogram(self):
        self.assertEqual(convert.convert("weight", "1", "lb", "kg")["result"], 0.45359237)

    def test_same_unit_is_identity(self):
        self.assertEqual(convert.convert("weight", "2.5", "g", "g")["result"], 2.5)

    def test_no_float_noise(self):
        self.assertEqual(convert.convert("length", "0.3", "m", "m")["result"], 0.3)
        self.assertEqual(convert.convert("length", "10", "cm", "m")["result"], 0.1)

    def test_negative_length_converts(self):
        # Only temperature has a floor; a negative length is a direction, and converts.
        self.assertEqual(convert.convert("length", "-2", "m", "cm")["result"], -200.0)

    def test_unit_of_another_quantity_is_refused(self):
        with self.assertRaises(convert.Refusal) as c:
            convert.convert("length", "1", "m", "kg")
        self.assertEqual(c.exception.code, "bad_unit")

    def test_unknown_quantity_is_refused(self):
        with self.assertRaises(convert.Refusal) as c:
            convert.convert("volume", "1", "l", "ml")
        self.assertEqual(c.exception.code, "bad_quantity")

    def test_bad_values_are_refused(self):
        for raw in ("", "abc", "1e", "nan", "inf", "-Infinity", None, True, "1" * 41):
            with self.subTest(raw=raw), self.assertRaises(convert.Refusal) as c:
                convert.convert("length", raw, "m", "ft")
            self.assertEqual(c.exception.code, "bad_value")

    def test_overflow_is_refused(self):
        with self.assertRaises(convert.Refusal):
            convert.convert("length", "1e400", "m", "mm")


class Temperature(unittest.TestCase):
    def test_boiling_water(self):
        self.assertEqual(convert.convert("temperature", "100", "C", "F")["result"], 212.0)
        self.assertEqual(convert.convert("temperature", "212", "F", "K")["result"], 373.15)

    def test_absolute_zero_itself_converts(self):
        self.assertEqual(convert.convert("temperature", "0", "K", "C")["result"], -273.15)
        self.assertEqual(convert.convert("temperature", "-273.15", "C", "K")["result"], 0.0)
        self.assertEqual(convert.convert("temperature", "-459.67", "F", "K")["result"], 0.0)

    def test_below_absolute_zero_gets_a_message_not_a_number(self):
        for value, unit in (("-300", "C"), ("-1", "K"), ("-460", "F"), ("-273.16", "C")):
            with self.subTest(value=value, unit=unit), self.assertRaises(convert.Refusal) as c:
                convert.convert("temperature", value, unit, "K" if unit != "K" else "C")
            self.assertEqual(c.exception.code, "below_absolute_zero")
            self.assertIn("below absolute zero", c.exception.message)

    def test_refusal_answer_carries_no_number(self):
        out = subprocess.run(
            [sys.executable, str(SCRIPTS / "convert.py")],
            input=json.dumps({"op": "convert", "quantity": "temperature", "value": "-300", "from": "C", "to": "F"}),
            capture_output=True, text=True, check=True,
        )
        answer = json.loads(out.stdout)
        self.assertFalse(answer["ok"])
        self.assertEqual(answer["error"], "below_absolute_zero")
        self.assertNotIn("result", answer)


class Catalog(unittest.TestCase):
    def test_three_quantities(self):
        ids = [q["id"] for q in convert.units_catalog()["quantities"]]
        self.assertEqual(ids, ["length", "weight", "temperature"])

    def test_bad_request(self):
        with self.assertRaises(convert.Refusal):
            convert.handle({"op": "delete"})


if __name__ == "__main__":
    unittest.main()
