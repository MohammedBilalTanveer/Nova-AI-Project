from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / "backend"
OUTPUT = ROOT / "frontend" / "src" / "content" / "offline" / "lessons.json"


def export_offline(output: Path = OUTPUT) -> Path:
    import sys

    backend_path = str(BACKEND)
    if backend_path not in sys.path:
        sys.path.insert(0, backend_path)

    from app.content.loader import ELECTRICITY_MISSIONS, LESSONS

    payload = {
        "lessons": {key: lesson.model_dump(mode="json") for key, lesson in LESSONS.items()},
        "missions": [mission.model_dump(mode="json") for mission in ELECTRICITY_MISSIONS.values()],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return output


if __name__ == "__main__":
    print(export_offline())
