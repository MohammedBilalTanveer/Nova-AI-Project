from __future__ import annotations

import re
from typing import Any

from app.content.catalog import controls_for, topic_by_id, waypoints_of
from app.content.loader import QUIZZES
from app.services.language_service import LANGUAGES


def validate_action(action: dict[str, Any], *, world_id: str | None = None, available_waypoints: list[str] | None = None, available_controls: list[str] | None = None) -> dict[str, Any] | None:
    """Keep only catalogue-backed fields and reject actions that cannot be trusted."""
    kind = action.get("type")
    if not isinstance(kind, str):
        return None
    result: dict[str, Any] = {"type": kind}
    if kind == "OPEN_TOPIC":
        topic = topic_by_id(str(action.get("topic_id", "")))
        if not topic or topic.status != "available":
            return None
        result.update(topic_id=topic.id, route=topic.route, world_id=topic.world_id)
        if action.get("start_tour"):
            result["start_tour"] = True
            if topic.tour_id:
                result["tour_id"] = topic.tour_id
        waypoint_id = action.get("waypoint_id")
        if topic.world_id and waypoint_id in {item["id"] for item in waypoints_of(topic.world_id)}:
            result["waypoint_id"] = waypoint_id
        return result
    if kind == "NAVIGATE_TO_WAYPOINT":
        target_world = world_id or action.get("world_id")
        waypoint = action.get("waypoint_id")
        allowed = {item["id"] for item in waypoints_of(target_world or "")}
        if not target_world or waypoint not in allowed or (available_waypoints is not None and waypoint not in available_waypoints):
            return None
        return {"type": kind, "world_id": target_world, "waypoint_id": waypoint, "mode": action.get("mode", "guide") if action.get("mode") in {None, "guide", "teleport"} else "guide"}
    if kind == "CONTROL_EXPERIMENT":
        control_id = action.get("control_id")
        control = next((item for item in controls_for(world_id or "") if item.id == control_id), None)
        if not control or action.get("world_id", world_id) != world_id or (available_controls is not None and control_id not in available_controls):
            return None
        result.update(control_id=control.id, world_id=world_id)
        missing = action.get("missing")
        if missing is not None and missing != "value" and missing not in {name for name, _ in control.params}:
            return None
        if missing:
            result["missing"] = missing
        value = action.get("value")
        if value is not None:
            if control.number is not None:
                if not re.fullmatch(r"-?[0-9]{1,4}(?:\.[0-9]{1,2})?", str(value)):
                    return None
                numeric = float(value)
                if not control.number[0] <= numeric <= control.number[1]:
                    return None
                result["value"] = f"{numeric:g}"
            elif str(value) in control.values:
                result["value"] = str(value)
            else:
                return None
        params = action.get("params", {})
        if not isinstance(params, dict) or len(params) > 4:
            return None
        known = dict(control.params)
        for name, param_value in params.items():
            if name not in known or param_value not in known[name]:
                return None
        if "from" in params and "to" in params and params["from"] == params["to"]:
            return None
        if "between" in known and "between" not in params and missing != "between":
            return None
        missing_required = [name for name in known if name not in params and name not in control.optional]
        if missing_required and missing != missing_required[0]:
            return None
        if not missing_required and missing is not None:
            return None
        result["params"] = params
        return result
    if kind in {"TOUR_CONTROL", "SPEECH_CONTROL", "QUIZ_CONTROL"}:
        field = "control"
        allowed = {"next", "previous", "pause", "resume", "free_explore"} if kind == "TOUR_CONTROL" else ({"stop", "repeat", "slower"} if kind == "SPEECH_CONTROL" else {"next", "repeat", "hint", "explain", "finish", "again"})
        if action.get(field) not in allowed:
            return None
        return {"type": kind, field: action[field]}
    if kind == "SET_LANGUAGE" and action.get("language") in LANGUAGES:
        return {"type": kind, "language": action["language"]}
    if kind == "START_QUIZ" and action.get("topic_id") in QUIZZES.quizzes:
        return {"type": kind, "topic_id": action["topic_id"]}
    if kind == "QUIZ_ANSWER":
        return {"type": kind, "value": action["value"]} if action.get("value") in {"a", "b", "c", "d"} else None
    if kind in {"SHOW_HINT", "EXPLAIN_FOCUS", "SUBMIT_MISSION_ANSWER", "CLOSE_PANEL"}:
        return {"type": kind}
    return None


def validate_actions(actions: list[dict[str, Any]], **context: Any) -> list[dict[str, Any]]:
    valid = [validate_action(action, **context) for action in actions]
    return [action for action in valid if action is not None]
