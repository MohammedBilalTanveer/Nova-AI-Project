# SEEKHSCAPE reference port map

This map compares the current `src/` inventory with `_reference/src/`. `_reference/` is read-only. The three protected content JSON files and all of `public/` stay in place.

| Area | Decision | Basis |
|---|---|---|
| pages | replace from reference | Current world pages render only `WorldFallback`; reference pages connect the real worlds. |
| components | replace from reference | Reference provides the full platform, world, learning, voice, quiz, and exploration UI. |
| features/voice | replace from reference | Current shared dock has a type error and lacks the full Wispr/captions/options wiring. |
| features/conversation | merge | Keep the passing current path-safety/offline/conversation coverage where equivalent; port the complete reference action and conversation wiring. |
| features/tours | replace from reference | Missing from current source; reference provides the catalog, state, runner, and tests. |
| features/quiz | replace from reference | Port full server-backed quiz state, controls, and tests. |
| exploration engine | replace from reference | Missing from current source; reference includes 3D movement, HUD, collision, and exploration state. |
| worlds | replace from reference | Current routes use placeholders; port laboratory, workshop, history, Egypt, geography, and field-trip scenes. |
| store | replace from reference | Current tree has no shared experiment/exploration stores; reference has the completed stores. |
| api | merge | Keep compatible API contract/client foundations where they match; incorporate reference functionality and tests. |
| content | keep ours | `catalog.json`, `offline/lessons.json`, and `geography/naturalEarth.json` are explicitly protected and are not copied. |
| styles | replace from reference | Reference styles cover the full immersive UI and world overlays. |
| tests | merge | Keep the current passing tests and add the reference Vitest suite; copy Playwright e2e/config for later use only. |

## Visual reference

The 19 intended-look screenshots are present in `_reference/docs_screenshots/` (including voice home, mobile immersion, lab, Sanchi, Mohenjo-daro, Giza, Nile seasons, and quiz). This tool session can enumerate files but cannot render local screenshot files for visual inspection, so no visual claims are made from their pixels here.
