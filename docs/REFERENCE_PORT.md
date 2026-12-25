# Reference port map

| Module | Decision | Rationale |
|---|---|---|
| `services` | replace from reference | Reference has the complete intent, conversation, language, guide, quiz, tutor, speech, circuit and mission implementation. Keep current `workshop_missions.py` because the current focused solver tests target it. |


| `services/providers` | merge | Keep the current provider adapter modules where names already match; add the reference provider implementations and compatibility exports. |
| `api` | replace from reference | Current API route surface is incomplete; reference includes routes, quiz and speech endpoints. |
| `schemas` | replace from reference | Reference schema module is part of its tested API contract. |
| `core` | keep ours | Current settings, HTTP utilities and limits are present; avoid replacing working infrastructure without a need. |
| `content` | keep ours | User confirms content data is identical; current loader/catalog are present and used by current modules. |
| `db` | keep ours | Current database/models exist and the unavailable-storage test exercises current behavior. |
| `tests` | merge | Add reference backend suite; preserve current health, corpus, storage, workshop solver and conversation engine tests and corpus fixtures. |

## Phase J deployment files

Copied from the read-only reference files byte-for-byte unless listed below. The only post-copy edits were appended exclusions in the two `.dockerignore` files:

- `backend/.dockerignore` lines 8–10: added `node_modules/`, `_reference/`, and `**/_reference/` to satisfy the required exclusions; the copied reference file did not contain them.
- `frontend/.dockerignore` lines 12–14: added `.venv/`, `_reference/`, and `**/_reference/` to satisfy the required exclusions; the copied reference file did not contain them.

No copied path, file, or service was changed for project compatibility.

## Backend modules with no active application imports

A repository grep of backend Python imports found these modules outside the active `app.main` import graph; review before removing or repurposing them:

| Module | Import/reference findings | Review note |
|---|---|---|
| `app.services.action_service` | No import found outside the module | Appears to be a legacy action path. |
| `app.services.phrases` | No import found outside the module | Phrase constants are not consumed by current code. |
| `app.services.providers.gemini` | No import found outside the module | Separate provider implementation from the active `gemini_provider.py`. |
| `app.services.providers.openai` | No import found outside the module | Separate provider implementation from the active `openai_provider.py`. |
| `app.content.loader` | Imported by the otherwise-unreferenced `action_service.py`; no active entry-point import found | Unused as part of the current application import graph. |
| `app.content.export_catalog` | No Python import found; test guidance names it as an explicit CLI command | Keep if the catalog-generation command remains useful. |

This is a grep-based import review, not a recommendation to delete; confirm ownership and any external invocation before cleanup.

Port scope: only `backend/` is modified. `_reference/` remains read-only and is excluded from Git. The mandated pytest invocation explicitly selects `backend/pytest.ini` to avoid collecting reference tests.
