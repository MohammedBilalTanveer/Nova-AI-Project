from __future__ import annotations

import json
from pathlib import Path

from pydantic import ValidationError

from app.content.schema import (
    CatalogFile,
    ElectricityMissionsFile,
    LanguageTemplatesFile,
    Lesson,
    LessonsFile,
    QuizFile,
    SubjectsFile,
)

DATA_DIR = Path(__file__).resolve().parent / "data"


def _load_json(name: str) -> dict:
    path = DATA_DIR / name
    try:
        with path.open(encoding="utf-8") as source:
            value = json.load(source)
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Could not load content data {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise TypeError(f"Content data {path} must contain a JSON object")
    return value


def _validate(model, name: str, value: dict):
    payload = {key: item for key, item in value.items() if key != "_note"}
    try:
        return model.model_validate(payload)
    except ValidationError as exc:
        raise RuntimeError(f"Invalid content data in {DATA_DIR / name}: {exc}") from exc


lessons_data = _load_json("lessons.json")
LESSONS: dict[str, Lesson] = _validate(LessonsFile, "lessons.json", lessons_data).lessons
MISSION_INDEX = {
    mission.id: (lesson, mission)
    for lesson in LESSONS.values()
    for mission in lesson.missions
}

CATALOG = _validate(CatalogFile, "catalog_source.json", _load_json("catalog_source.json"))
for topic in CATALOG.topics:
    if topic.lesson_id is not None and topic.lesson_id not in LESSONS:
        raise RuntimeError(f"Catalogue topic {topic.id!r} references missing lesson {topic.lesson_id!r}")
    if topic.world_id and topic.start_waypoint:
        waypoints = CATALOG.world_waypoints.get(topic.world_id, []) + CATALOG.field_stops.get(topic.world_id, [])
        waypoint_ids = {waypoint.id for waypoint in waypoints}
        if topic.start_waypoint not in waypoint_ids:
            raise RuntimeError(
                f"Catalogue topic {topic.id!r} references missing waypoint "
                f"{topic.start_waypoint!r} in world {topic.world_id!r}"
            )
for alias, topic_ids in CATALOG.ambiguous.items():
    missing = set(topic_ids) - {topic.id for topic in CATALOG.topics}
    if missing:
        raise RuntimeError(f"Ambiguous alias {alias!r} references missing topics: {sorted(missing)}")

ELECTRICITY_MISSIONS = _validate(
    ElectricityMissionsFile,
    "electricity_missions.json",
    _load_json("electricity_missions.json"),
).missions
QUIZZES = _validate(QuizFile, "quizzes.json", _load_json("quizzes.json"))
LANGUAGE_TEMPLATES = _validate(
    LanguageTemplatesFile,
    "language_templates.json",
    _load_json("language_templates.json"),
)
SUBJECTS = _validate(SubjectsFile, "subjects.json", _load_json("subjects.json")).subjects

for topic_id, questions in QUIZZES.quizzes.items():
    topic = next((item for item in CATALOG.topics if item.id == topic_id), None)
    if topic is None:
        raise RuntimeError(f"Quiz topic {topic_id!r} is missing from the catalogue")
    for question in questions:
        if question.lesson_id not in LESSONS:
            raise RuntimeError(f"Quiz question {question.id!r} references missing lesson {question.lesson_id!r}")
        fact_ids = {fact.id for fact in LESSONS[question.lesson_id].facts}
        missing_facts = set(question.fact_ids) - fact_ids
        if missing_facts:
            raise RuntimeError(f"Quiz question {question.id!r} references missing facts: {sorted(missing_facts)}")
for topic_id, mission_ids in QUIZZES.topic_missions.items():
    missing_missions = set(mission_ids) - set(MISSION_INDEX)
    missing_missions -= set(ELECTRICITY_MISSIONS)
    if missing_missions:
        raise RuntimeError(f"Quiz topic {topic_id!r} references missing missions: {sorted(missing_missions)}")
