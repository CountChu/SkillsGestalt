"""The python kernel of the app: it owns every unit, every factor and every rule of a conversion.

It reads one JSON request on stdin and prints one JSON answer on stdout. Standard library only.

Requests:
  {"op": "units"}
  {"op": "convert", "quantity": "length", "value": "12.5", "from": "m", "to": "ft"}

Answers always carry "ok". A refusal carries "error" (a stable code) and "message" (a sentence
for the reader), and never a number.
"""
from __future__ import annotations

import json
import math
import sys
from decimal import Decimal, InvalidOperation

# Each linear unit is its factor to the base unit of its quantity (metre, kilogram).
QUANTITIES = {
    "length": {
        "label": "Length",
        "units": [
            ("mm", "millimetre", 0.001),
            ("cm", "centimetre", 0.01),
            ("m", "metre", 1.0),
            ("km", "kilometre", 1000.0),
            ("in", "inch", 0.0254),
            ("ft", "foot", 0.3048),
            ("yd", "yard", 0.9144),
            ("mi", "mile", 1609.344),
        ],
    },
    "weight": {
        "label": "Weight",
        "units": [
            ("mg", "milligram", 0.000001),
            ("g", "gram", 0.001),
            ("kg", "kilogram", 1.0),
            ("t", "tonne", 1000.0),
            ("oz", "ounce", 0.028349523125),
            ("lb", "pound", 0.45359237),
        ],
    },
    "temperature": {
        "label": "Temperature",
        "units": [
            ("C", "degree Celsius", None),
            ("F", "degree Fahrenheit", None),
            ("K", "kelvin", None),
        ],
    },
}

# Absolute zero in each temperature unit: a value below it describes no temperature.
ABSOLUTE_ZERO = {"C": -273.15, "F": -459.67, "K": 0.0}
SYMBOL = {"C": "°C", "F": "°F", "K": "K"}
MAX_VALUE_LENGTH = 40


class Refusal(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def units_catalog() -> dict:
    return {
        "ok": True,
        "quantities": [
            {
                "id": qid,
                "label": q["label"],
                "units": [{"id": uid, "name": name} for uid, name, _ in q["units"]],
            }
            for qid, q in QUANTITIES.items()
        ],
    }


def parse_value(raw) -> float:
    if isinstance(raw, bool) or raw is None:
        raise Refusal("bad_value", "Type a number to convert.")
    text = str(raw).strip()
    if not text or len(text) > MAX_VALUE_LENGTH:
        raise Refusal("bad_value", "Type a number to convert.")
    try:
        d = Decimal(text)
    except InvalidOperation:
        raise Refusal("bad_value", "Type a number to convert.") from None
    if not d.is_finite():
        raise Refusal("bad_value", "Type a finite number to convert.")
    value = float(d)
    if not math.isfinite(value):
        raise Refusal("bad_value", "The number is too large to convert.")
    return value


def to_kelvin(value: float, unit: str) -> float:
    if unit == "C":
        return value + 273.15
    if unit == "F":
        return (value + 459.67) * 5.0 / 9.0
    return value


def from_kelvin(kelvin: float, unit: str) -> float:
    if unit == "C":
        return kelvin - 273.15
    if unit == "F":
        return kelvin * 9.0 / 5.0 - 459.67
    return kelvin


def tidy(x: float) -> float:
    """Twelve significant digits: enough for any reading, and no 0.30000000000000004."""
    y = float(f"{x:.12g}")
    return 0.0 if y == 0 else y


def convert(quantity, value_raw, from_unit, to_unit) -> dict:
    q = QUANTITIES.get(quantity) if isinstance(quantity, str) else None
    if q is None:
        raise Refusal("bad_quantity", "Choose length, weight or temperature.")
    factors = {uid: f for uid, _, f in q["units"]}
    if from_unit not in factors or to_unit not in factors:
        raise Refusal("bad_unit", "Choose two units of the same quantity.")
    value = parse_value(value_raw)
    if quantity == "temperature":
        zero = ABSOLUTE_ZERO[from_unit]
        if value < zero:
            raise Refusal(
                "below_absolute_zero",
                f"{fmt(value)} {SYMBOL[from_unit]} is below absolute zero "
                f"({fmt(zero)} {SYMBOL[from_unit]}), so it is not a temperature.",
            )
        result = from_kelvin(to_kelvin(value, from_unit), to_unit)
    else:
        result = value * factors[from_unit] / factors[to_unit]
    result = tidy(result)
    if not math.isfinite(result):
        raise Refusal("bad_value", "The number is too large to convert.")
    return {
        "ok": True,
        "quantity": quantity,
        "value": tidy(value),
        "from": from_unit,
        "to": to_unit,
        "result": result,
        "text": f"{fmt(value)} {label(quantity, from_unit)} = {fmt(result)} {label(quantity, to_unit)}",
    }


def fmt(x: float) -> str:
    return f"{tidy(x):.12g}"


def label(quantity: str, unit: str) -> str:
    return SYMBOL[unit] if quantity == "temperature" else unit


def handle(request) -> dict:
    if not isinstance(request, dict):
        raise Refusal("bad_request", "The request is not understood.")
    op = request.get("op")
    if op == "units":
        return units_catalog()
    if op == "convert":
        return convert(request.get("quantity"), request.get("value"),
                       request.get("from"), request.get("to"))
    raise Refusal("bad_request", "The request is not understood.")


def main() -> int:
    try:
        request = json.loads(sys.stdin.read() or "null")
        answer = handle(request)
    except json.JSONDecodeError:
        answer = {"ok": False, "error": "bad_request", "message": "The request is not understood."}
    except Refusal as r:
        answer = {"ok": False, "error": r.code, "message": r.message}
    sys.stdout.write(json.dumps(answer, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
