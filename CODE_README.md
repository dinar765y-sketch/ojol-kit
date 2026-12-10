# Reference code — a working mini studio (Three.js + @react-three/fiber + Remotion, TypeScript)
Tested: installs, type-checks, passes the checkers and renders the example video.

## Run it
1. Install Node.js (LTS) from nodejs.org.
2. Mac: double-click `render.command` (installs once, runs the checks, asks LIGHT: Lite / Full / Both, renders to `out/`).
   Any OS: `npm install` → `npm run gates` → `npm run still` (one frame, Lite) / `npm run still:full` → `npm run preview` / `npm run preview:full`.
   Windows: set the light with `set REMOTION_LOOK=full` before the npx command.
3. Edit live: `npm run studio`.
Rendering happens on your own computer (fast). Don't render on a cloud machine.

## Make your own video
Copy `src/videos/01_example` to `src/videos/02_my_story`, then edit:
timeline.ts (words + shots; generated from your voice with `src/engine/tools/timeline.py`), stage.ts (who stands where),
takes.ts (camera), set.tsx (which sets/props), look.ts (story mood). Then run render.command and pick it.

| path | what |
|---|---|
| src/engine/chars/charparts.ts | 20 characters (LOOKS, SHAPES), body parts, faces, 16 expressions |
| src/engine/chars/rig.tsx | character rig: poses, walk, grips (cart handle), carrying, gaze, mouth |
| src/engine/kits/grocery/store.tsx | grocery interior + shop front + shopping cart + extras |
| src/engine/kits/downtown/* | 1930s street block (28 shops), cars, parking meters, street clock |
| src/engine/look/draw.ts | procedural textures (brick, tiles, wallpaper, signs, labels, coins, clock…) |
| src/engine/look/look.ts, premium.ts, ink.ts | Premium light + colour (Lite): sun shadows over the whole frame, grade, sunsets, AO (off on faces), outlines |
| src/engine/chars_full/* | Full light: sun-following ball face shading, brush line weight, wedge brows, black glasses (swapped in when REMOTION_LOOK=full) |
| src/engine/render/Video.tsx | Render: lights, post chain (AO > bloom > ink > lens > tone > colour > grade > grain), captions |
| src/engine/core/* | clock (shots/words → frames), staging (paths, cars, seats, auto-gaze) |
| src/engine/camera/* | framing solver + continuous camera "takes" |
| src/engine/check/* | logic checker, framing checker, hard gates |
| src/engine/tools/* | timeline.py (voice words → timeline), sheet.py (contact sheets), align.py, sbs.py |

Light tiers: see `../references/08_PREMIUM_LIGHT.md`.

## Kit kampung / SPBU (v2.1)
| path | what |
|---|---|
| src/engine/kits/spbu/spbu.tsx | KampungWorld, SpbuWorld, Pump, Scooter, PoliceCar, Can, Doc, Cable, GudangInside, Warung, Bengkel |
| src/engine/kits/spbu/spbuData.ts | layout (ZONES), solids for the checkers, SCOOTER footprint, seatOnScooter, fmtRp / fmtL, pumpShow |
| src/engine/tools/analyze_reference.py | measure a reference video: contact sheets, cuts, loudness, caption OCR (`npm run analyze -- video.mp4`) |
| src/engine/tools/measure_reference.py | v2.2: measure a reference in one JSON (cuts, camera, colour, caption band, loudness, sharpness); no OCR (`npm run measure -- video.mp4`) |
| src/engine/tools/check_output.py | v2.2: QA gate for OUR render: R1 exactly 1080x1920, R2 fps, R3 h264/yuv420p, R4 duration, R5 -14 LUFS, R6 not upscaled/soft, R7 caption position (`npm run check:output -- out/x.mp4`) |
| src/engine/tools/check_brief.py | v2.3: COMPARE a new video's spec.json with the 19 aspects, the 16-reference ranges and the variety registry BEFORE building (`npm run check:brief -- src/videos/<id>/spec.json`) |
| src/engine/tools/palette_of.py | v2.3: dominant colours of images (`npm run palette -- still.png`), used for `library/registry.json` |
| props_sharp.json | `--props=props_sharp.json` = sharp mode (DOF + grain off); see `../references/11_WORKFLOW_TEMA_BARU.md` section 4 |
| src/videos/02_ojol_telat | fictional example in Indonesian (12 shots, ~47 s); `npm run gates:ojol` |
Note: the 3D kit was type-checked and the logic checker was run, but a full render needs your machine (GPU + `npm install`).

## v2.2 notes
- Painted textures are HD (`src/engine/look/hdcanvas.ts`, `TEX_SCALE = 2`). Stills render in the cloud sandbox with `--gl=swangle` (see `../references/11_WORKFLOW_TEMA_BARU.md` section 7); full video renders belong on your machine.
- Caption key words in yellow: `export const HILITE = ['karcis']` in the video's `look.ts` (empty = all white).
- Pre-visualisation (2D concept art, storyboard from a mini 3D camera): see `src/videos/03_tukang_parkir/previz/` (copy and change the cast per video).
