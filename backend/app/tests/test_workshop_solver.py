from app.services.workshop_missions import InvalidWorkshopSettings, validate_and_solve
from app.services.workshop_solver import solve_circuit


def _led_circuit(*, reversed_led=False, resistor=True):
    parts = [{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "led", "kind": "led", "color": "red", "reversed": reversed_led}]
    wires = [["bat.a", "led.a"], ["led.b", "bat.b"]]
    if resistor:
        parts.insert(1, {"id": "r1", "kind": "resistor", "value": 150})
        wires = [["bat.a", "r1.a"], ["r1.b", "led.a"], ["led.b", "bat.b"]]
    return solve_circuit(parts, [{"from_terminal": a, "to_terminal": b} for a, b in wires])


def test_forward_led_lights_with_series_resistor_and_battery_current():
    result = _led_circuit()
    assert 0.024 <= result["parts"]["led"]["current"] <= 0.028
    assert result["parts"]["led"]["lit"] is True
    assert result["parts"]["led"]["overcurrent"] is False
    assert result["parts"]["bat"]["current"] == result["batteryCurrent"]


def test_reversed_led_is_dark():
    result = _led_circuit(reversed_led=True)
    assert result["parts"]["led"]["lit"] is False
    assert abs(result["parts"]["led"]["current"]) < 0.001


def test_led_without_resistor_is_overcurrent():
    result = _led_circuit(resistor=False)
    assert result["parts"]["led"]["lit"] is True
    assert result["parts"]["led"]["overcurrent"] is True


def test_series_and_parallel_bulbs_have_expected_voltage_distribution():
    parts = [{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "b1", "kind": "bulb"}, {"id": "b2", "kind": "bulb"}]
    series = solve_circuit(parts, [{"from_terminal": a, "to_terminal": b} for a, b in [["bat.a", "b1.a"], ["b1.b", "b2.a"], ["b2.b", "bat.b"]]])
    parallel = solve_circuit(parts, [{"from_terminal": a, "to_terminal": b} for a, b in [["bat.a", "b1.a"], ["b1.b", "bat.b"], ["bat.a", "b2.a"], ["b2.b", "bat.b"]]])
    assert abs(series["parts"]["b1"]["voltage"]) < 3.2
    assert abs(parallel["parts"]["b1"]["voltage"]) > abs(series["parts"]["b1"]["voltage"]) + 2.0
    assert abs(parallel["parts"]["b2"]["voltage"]) > abs(series["parts"]["b2"]["voltage"]) + 2.0


def test_ohms_law_readings_follow_resistor_current():
    result = solve_circuit([{"id": "bat", "kind": "battery", "voltage": 3}, {"id": "r1", "kind": "resistor", "value": 20}], [{"from_terminal": a, "to_terminal": b} for a, b in [["bat.a", "r1.a"], ["r1.b", "bat.b"]]])
    resistor = result["parts"]["r1"]
    assert abs(resistor["voltage"] / resistor["current"] - 20) < 0.2


def test_dimmer_accepts_only_specified_range():
    assert validate_and_solve("circuits_dimmer", {"parts": [{"id": "rh", "kind": "rheostat", "value": 24}], "wires": []})[1] != "invalid component settings"
    try:
        validate_and_solve("circuits_dimmer", {"parts": [{"id": "rh", "kind": "rheostat", "value": 25}], "wires": []})
    except InvalidWorkshopSettings:
        pass
    else:
        raise AssertionError("out-of-range dimmer value was accepted")


def test_short_circuit_blows_fuse():
    parts = [{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "fu", "kind": "fuse", "rating": 2}, {"id": "sw", "kind": "switch", "closed": True}, {"id": "b1", "kind": "bulb"}]
    result = solve_circuit(parts, [{"from_terminal": a, "to_terminal": b} for a, b in [["bat.a", "fu.a"], ["fu.b", "sw.a"], ["sw.b", "bat.b"], ["bat.a", "b1.a"], ["b1.b", "bat.b"]]])
    assert "fu" in result["blownFuses"]
