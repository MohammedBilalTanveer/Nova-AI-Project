from __future__ import annotations

from typing import Any

from app.services.workshop_solver import solve_circuit


class InvalidWorkshopSettings(ValueError):
    pass


_DEFINITIONS: dict[str, tuple[list[dict[str, Any]], dict[str, set[str]], str]] = {
    "circuits_led": ([{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "r1", "kind": "resistor", "value": 150}, {"id": "led", "kind": "led", "color": "red"}], {"led": {"reversed"}}, "led_not_safely_lit"),
    "circuits_series_parallel": ([{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "b1", "kind": "bulb"}, {"id": "b2", "kind": "bulb"}], {}, "needs_series_then_parallel"),
    "circuits_ohms_law": ([{"id": "bat", "kind": "battery", "voltage": 3}, {"id": "r1", "kind": "resistor", "value": 20}, {"id": "am", "kind": "ammeter"}, {"id": "vm", "kind": "voltmeter"}], {"bat": {"voltage"}, "r1": {"value"}}, "needs_valid_meters_and_three_readings"),
    "circuits_dimmer": ([{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "rh", "kind": "rheostat", "value": 0}, {"id": "b1", "kind": "bulb"}, {"id": "am", "kind": "ammeter"}], {"rh": {"value"}}, "needs_series_dimmer_and_adjustment"),
    "circuits_short": ([{"id": "bat", "kind": "battery", "voltage": 6}, {"id": "fu", "kind": "fuse", "rating": 2}, {"id": "sw", "kind": "switch", "closed": True}, {"id": "b1", "kind": "bulb"}], {"sw": {"closed"}, "fu": {"blown"}}, "short_or_blown_fuse"),
}


def validate_and_solve(mission_id: str, workshop: dict[str, Any]) -> tuple[bool, str, dict[str, Any]]:
    if mission_id not in _DEFINITIONS:
        raise InvalidWorkshopSettings("unknown workshop mission")
    base, allowed, reason = _DEFINITIONS[mission_id]
    settings = {str(part.get("id")): part for part in workshop.get("parts", [])}
    by_id = {part["id"]: dict(part) for part in base}
    if len(settings) > 12:
        raise InvalidWorkshopSettings("too many parts")
    for part_id, client in settings.items():
        if part_id not in by_id or set(client) - ({"id", "kind"} | allowed.get(part_id, set())):
            raise InvalidWorkshopSettings("invalid component settings")
        if "kind" in client and client["kind"] != by_id[part_id]["kind"]:
            raise InvalidWorkshopSettings("invalid component settings")
        for key in allowed.get(part_id, set()):
            value = client.get(key)
            if key in {"reversed", "closed", "blown"}:
                if type(value) is not bool:
                    raise InvalidWorkshopSettings("invalid component settings")
            elif isinstance(value, bool) or not isinstance(value, (int, float)):
                raise InvalidWorkshopSettings("invalid component settings")
            by_id[part_id][key] = value
    if mission_id == "circuits_ohms_law" and (by_id["bat"]["voltage"] not in {1.5, 3, 4.5, 6, 7.5, 9} or by_id["r1"]["value"] not in {10, 20, 50}):
        raise InvalidWorkshopSettings("invalid component settings")
    if mission_id == "circuits_dimmer" and not 0 <= float(by_id["rh"]["value"]) <= 24:
        raise InvalidWorkshopSettings("invalid component settings")
    wires = workshop.get("wires", [])
    if len(wires) > 40:
        raise InvalidWorkshopSettings("too many wires")
    for wire in wires:
        if not isinstance(wire, (list, tuple)) or len(wire) != 2 or any(not isinstance(end, str) or len(end) > 24 for end in wire):
            raise InvalidWorkshopSettings("invalid wire")
    normalized_wires = [{"from_terminal": wire[0], "to_terminal": wire[1]} for wire in wires]
    result = solve_circuit(list(by_id.values()), normalized_wires)
    parts = result["parts"]
    success = False
    if mission_id == "circuits_led":
        success = bool(parts["led"]["lit"] and not parts["led"]["overcurrent"])
    elif mission_id == "circuits_series_parallel":
        success = all(parts[name]["lit"] and abs(parts[name]["voltage"]) > 0.85 * result["terminalVoltage"] for name in ("b1", "b2")) and bool(workshop.get("observations", {}).get("saw_series"))
    elif mission_id == "circuits_ohms_law":
        observations = workshop.get("observations", {})
        readings = observations.get("readings", [])
        valid_readings = [item for item in readings if isinstance(item, dict) and all(isinstance(item.get(key), (int, float)) and not isinstance(item.get(key), bool) for key in ("volts", "meterV", "meterI", "resistance")) and item["meterI"] > 0 and abs(item["volts"] / item["meterI"] - item["resistance"]) <= 0.05 * item["resistance"]]
        success = abs(parts["r1"]["current"]) > 0.001 and abs(parts["am"]["current"] - parts["r1"]["current"]) <= 0.002 and abs(parts["vm"]["voltage"] - parts["r1"]["voltage"]) <= 0.03 and len(valid_readings) >= 3 and len({round(item["volts"], 4) for item in valid_readings}) >= 3 and len({item["resistance"] for item in valid_readings}) == 1
    elif mission_id == "circuits_dimmer":
        observations = workshop.get("observations", {})
        success = abs(parts["b1"]["current"]) > 0.01 and abs(parts["rh"]["current"] - parts["am"]["current"]) <= 0.005 and abs(parts["am"]["current"] - parts["b1"]["current"]) <= 0.005 and float(observations.get("max_brightness", 0)) - float(observations.get("min_brightness", 1)) >= 0.4
    else:
        success = not parts["fu"]["blown"] and parts["b1"]["lit"]
    return success, "ok" if success else reason, result
