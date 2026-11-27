# actualremovecs — organised
I USED OPENCODE TO PUSH THIS TO GITHUB

The code was sorted from the old cryptic folders (`attempt/`, `stuff/`, `TORCH TESTING/`, `zzz…`) into topic-based categories. Numbered filenames (challenges, workbook questions, `Q05…`) were deliberately preserved.

## What lives where

### `education/` — School coursework and exercises

- `workbook/` — 31 workbook answer files (numbers 69–97 preserved)
- `classwork/` — Topic 2 class exercises, sequence/selection/iteration examples
- `student-code/` — Q05a–Q05d and Q06 answer files
- `exam-practice/` — 20-marker exam questions (2025, Q06 2018/2020)
- `exercises/` — PEP8 joke, string slicing, fetch-execute calculator, seconds-in-a-day, text-file example (+ data.txt)

### `practice/` — Self-directed programming practice

- `challenges/` — 55 numbered challenge files (challenge1–challenge59; 20, 33–35 were absent originally)
- `algorithms/` — search_and_sort.py

### `machine-learning/` — Regression, neural networks and datasets

- `classical/` — linear/logistic regression from scratch, torch sigmoid classifier, MLP + model_weights.json/pth
- `torch-cats/` — DCGAN cat-face training, kaggle download helper, upstream cat-face dataset scripts
- `datasets/` — cat-faces-part1 (10k images) and FashionMNIST (raw)

### `ai-experiments/` — AI experiments

- `local-llm/` — llama.cpp calculator GUI + terminal chat, SmolLM2 GGUF model
- `biggan/` — BigGAN ImageNet class-picker GUI
- `markov/` — Wikipedia Markov text, basic Markov chain, image-colour Markov chain

### `games-and-graphics/` — Games, visuals and animations

- `snake/` — arcade snake game + terminal snake, snake_sprite.png
- `interactive/` — pygame/arcade experiments: raycaster, dungeon map, pseudo-3D, rule 30, clock, mouse tracking
- `terminal/` — ASCII 3D projection, graph animation, wave animation
- `image-processing/` — cellular automaton image, checkerboard filter, wall.png, test.png

### `macos-tools/` — macOS sensors and menu-bar apps

- `sensors/` — lid angle, IMU/accelerometer, ambient light, multitouch scroll, force touch, speech, haptics
- `menubar-apps/` — cat-facts, Thor status apps, rumps demos, py2app setup

### `minecraft/` — Minecraft tooling

- worldgen datapack stripper + generated stripped_worldgen_datapack/

### `_archive/` — Empty/scratch files, .DS_Store, old build/dist output

- Nothing deleted; original paths preserved inside _archive/

Root level is left for project configuration only: `.git/`, `.venv/`, `.vscode/`, `src/actualremovecs/`, `pyproject.toml`, `uv.lock`, `requirements.txt`, `.python-version`, `.gitignore`, this README and `move-log.tsv`.

## Notes

- Scripts that referenced files by relative or absolute paths were updated to resolve paths from their own location, so they can be run from any working directory.
- `machine-learning/torch-cats/Cat-faces-dataset-master/{cut-faces.py,retrieve-coco-cats.py}` are upstream scripts whose `/home/federico/...` paths were already broken before the reorg; they need a local COCO dataset and haar cascade to work. The bundled `haarcascade_frontalcatface.xml` is in the same folder.
- The DCGAN script now reads `machine-learning/datasets/cat-faces-part1` (the old `dataset-part1` folder under `Cat-faces-dataset-master/` was empty).
- Sensor scripts that need root still say so in a comment at the top; run them from the project root with `sudo .venv/bin/python3.15 <path>`.
- `ai-experiments/local-llm/llm_calculator_gui.py` still points at the external `~/.lmstudio/...` model path; the terminal chat uses the GGUF copied into its own folder.
- A syntax check found four pre-existing errors in incomplete workbook answers: `87 Write files Student.py`, `89 Pattern check Student.py`, `92 Relational operators Student.py` and `97 Local and global variables Student.py`. Their code was not modified.
- `move-log.tsv` is the raw machine-readable record of every move; the tables below are the human-readable version.

## Original → new location: individual files

| Original | New location |
| --- | --- |
| `3-dee.py` | `games-and-graphics/terminal/ascii_3d_projection.py` |
| `LinearRegression.py` | `machine-learning/classical/linear_regression_scratch.py` |
| `Logistic Regression.py` | `machine-learning/classical/logistic_regression_scratch.py` |
| `Superawesomemarkovchain.py` | `ai-experiments/markov/markov_chain_wikipedia.py` |
| `attempt/TESTXIV.py` | `minecraft/minecraft_worldgen_stripper.py` |
| `attempt/TESTXV.py` | `macos-tools/sensors/imu_physics_simulation.py` |
| `attempt/attempyatsomething.py` | `machine-learning/classical/torch_sigmoid_classifier.py` |
| `attempt/test.py` | `macos-tools/sensors/lid_angle_guessing_game.py` |
| `attempt/test2.py` | `macos-tools/sensors/multitouch_scroll_control.py` |
| `attempt/test3.py` | `macos-tools/sensors/lid_angle_rich_monitor.py` |
| `attempt/test4.py` | `macos-tools/sensors/audio_scroll_control.py` |
| `attempt/test5.py` | `macos-tools/sensors/ambient_light_sensor.py` |
| `attempt/test6.py` | `games-and-graphics/interactive/dungeon_map_generator.py` |
| `attempt/test7.py` | `games-and-graphics/interactive/raycaster.py` |
| `attempt/test8.py` | `games-and-graphics/interactive/line_drawing_test.py` |
| `attempt/test9.py` | `macos-tools/sensors/imu_accelerometer.py` |
| `attempt/testX.py` | `games-and-graphics/interactive/pseudo_3d_rectangles.py` |
| `attempt/testXI.py` | `macos-tools/sensors/imu_mouse_control.py` |
| `attempt/testXII.py` | `macos-tools/sensors/imu_lid_pygame.py` |
| `attempt/testXIII.py` | `games-and-graphics/interactive/pygame_clock.py` |
| `attempt/testXVI.py` | `games-and-graphics/terminal/terminal_wave_animation.py` |
| `ayay.py` | `games-and-graphics/interactive/arcade_mouse_tracking.py` |
| `crapcalc.py` | `games-and-graphics/terminal/terminal_graph_animation.py` |
| `followsPEP8fine.py` | `education/exercises/pep8_joke.py` |
| `model_weights.json` | `machine-learning/classical/model_weights.json` |
| `noise?.py` | `games-and-graphics/image-processing/cellular_automaton_image.py` |
| `stuff/data.txt` | `education/exercises/textfile_example/data.txt` |
| `stuff/iuerghjigdbjiopdf.py` | `education/exercises/string_slice_demo.py` |
| `stuff/lidangle.py` | `macos-tools/sensors/lid_angle_monitor.py` |
| `stuff/nsspeechsynth.py` | `macos-tools/sensors/speech_synthesis.py` |
| `stuff/quasrt=adj.py` | `education/exercises/fetch_execute_calculator.py` |
| `stuff/setup.py` | `macos-tools/menubar-apps/thor/setup.py` |
| `stuff/test.py` | `education/exercises/seconds_in_a_day.py` |
| `stuff/tpadtest.py` | `macos-tools/sensors/trackpad_haptics.py` |
| `test.png` | `games-and-graphics/image-processing/test.png` |
| `tother stuff/markovchain.py` | `ai-experiments/markov/markov_text_basic.py` |
| `tother stuff/neat` | `macos-tools/sensors/trackpad_force_monitor.py` |
| `tother stuff/r30.py` | `games-and-graphics/interactive/rule_30_automaton.py` |
| `zzzughh/imageBS.py` | `games-and-graphics/image-processing/checkerboard_image_filter.py` |
| `zzzughh/mleh.py` | `ai-experiments/markov/image_markov_chain.py` |
| `zzzughh/wall.png` | `games-and-graphics/image-processing/wall.png` |

## Original → new location: whole folders

| Original | New location |
| --- | --- |
| `STUDENT_CODE` | `education/student-code` |
| `TORCH TESTING` | `machine-learning/torch-cats` |
| `attempt/dataset-part1` | `machine-learning/datasets/cat-faces-part1` |
| `data/FashionMNIST` | `machine-learning/datasets/FashionMNIST` |
| `gen` | `machine-learning/classical` |
| `stripped_worldgen_datapack` | `minecraft/stripped_worldgen_datapack` |
| `stuff/0 Workbook Code Files` | `education/workbook` |
| `stuff/20markers` | `education/exam-practice` |
| `stuff/application :)` | `macos-tools/menubar-apps/thor` |
| `stuff/cat :3` | `macos-tools/menubar-apps/cat-facts` |
| `stuff/classwork` | `education/classwork` |
| `stuff/fuckeryshittery` | `macos-tools/menubar-apps/experiments` |
| `stuff/programming challenges` | `practice/challenges` |
| `stuff/sorting` | `practice/algorithms` |
| `stuff/textfileexample` | `education/exercises/textfile_example` |
| `zlmshtuff` | `ai-experiments/local-llm` |
| `zzzai` | `ai-experiments/biggan` |
| `zzzzgenuinegame` | `games-and-graphics/snake` |

## Renamed files (inside the folders above)

| Original | New location |
| --- | --- |
| `ai-experiments/biggan/yipeee.py` | `ai-experiments/biggan/biggan_image_gui.py` |
| `ai-experiments/local-llm/m.py` | `ai-experiments/local-llm/llm_calculator_gui.py` |
| `ai-experiments/local-llm/test.py` | `ai-experiments/local-llm/llm_chat_terminal.py` |
| `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/1.py` | `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/age_from_birth_year.py` |
| `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/2.py` | `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/add_two_numbers.py` |
| `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/3.py` | `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/cylinder_surface_area.py` |
| `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/4.py` | `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/voting_age_check.py` |
| `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/5.py` | `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/odd_even_check.py` |
| `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/6.py` | `education/classwork/topic 2/2.2.2/work/work1 (seq. select)/password_check.py` |
| `education/classwork/topic 2/2.2.2/work/work2 (iteration)/1.py` | `education/classwork/topic 2/2.2.2/work/work2 (iteration)/odd_numbers_1_to_20.py` |
| `education/classwork/topic 2/2.2.2/work/work2 (iteration)/2.py` | `education/classwork/topic 2/2.2.2/work/work2 (iteration)/times_tables.py` |
| `education/classwork/topic 2/2.2.2/work/work2 (iteration)/3.py` | `education/classwork/topic 2/2.2.2/work/work2 (iteration)/countdown_timer.py` |
| `education/classwork/topic 2/2.2.2/work/work2 (iteration)/4.py` | `education/classwork/topic 2/2.2.2/work/work2 (iteration)/number_guessing_game.py` |
| `education/classwork/topic 2/2.2.2/work/work2 (iteration)/5.py` | `education/classwork/topic 2/2.2.2/work/work2 (iteration)/number_stats_loop.py` |
| `games-and-graphics/snake/Untitled.png` | `games-and-graphics/snake/snake_sprite.png` |
| `games-and-graphics/snake/main.py` | `games-and-graphics/snake/snake_arcade.py` |
| `games-and-graphics/snake/testing.py` | `games-and-graphics/snake/snake_terminal.py` |
| `machine-learning/classical/Logistic Regression but AWESOME.py` | `machine-learning/classical/logistic_regression_mlp.py` |
| `machine-learning/torch-cats/1.py` | `machine-learning/torch-cats/dcgan_cat_faces.py` |
| `macos-tools/menubar-apps/cat-facts/cat.py` | `macos-tools/menubar-apps/cat-facts/cat_fact_menubar_app.py` |
| `macos-tools/menubar-apps/cat-facts/cat2.py` | `macos-tools/menubar-apps/cat-facts/cat_breed_api_demo.py` |
| `macos-tools/menubar-apps/cat-facts/test.py` | `macos-tools/menubar-apps/cat-facts/cat_image_menubar_app.py` |
| `macos-tools/menubar-apps/experiments/Finn.py` | `macos-tools/menubar-apps/experiments/tax_joke.py` |
| `macos-tools/menubar-apps/experiments/balls.py` | `macos-tools/menubar-apps/experiments/rumps_menu_demo.py` |
| `macos-tools/menubar-apps/experiments/test.py` | `macos-tools/menubar-apps/experiments/thor_status_menubar.py` |
| `macos-tools/menubar-apps/experiments/test2.py` | `macos-tools/menubar-apps/experiments/thor_random_menubar.py` |
| `macos-tools/menubar-apps/experiments/testthethird.py` | `macos-tools/menubar-apps/experiments/thor_advisory_menubar.py` |
| `macos-tools/menubar-apps/thor/final.py` | `macos-tools/menubar-apps/thor/thor_menubar_app.py` |
| `practice/algorithms/Standard Algo.py` | `practice/algorithms/search_and_sort.py` |

## Archived (nothing deleted)

| Original | New location |
| --- | --- |
| `.DS_Store` | `_archive/.DS_Store` |
| `stripped_worldgen_datapack/.DS_Store` | `_archive/stripped_worldgen_datapack/.DS_Store` |
| `stripped_worldgen_datapack/data/.DS_Store` | `_archive/stripped_worldgen_datapack/data/.DS_Store` |
| `stripped_worldgen_datapack/data/minecraft/.DS_Store` | `_archive/stripped_worldgen_datapack/data/minecraft/.DS_Store` |
| `stripped_worldgen_datapack/data/minecraft/worldgen/.DS_Store` | `_archive/stripped_worldgen_datapack/data/minecraft/worldgen/.DS_Store` |
| `stuff/.DS_Store` | `_archive/stuff/.DS_Store` |
| `stuff/programming challenges/.DS_Store` | `_archive/stuff/programming challenges/.DS_Store` |
| `TORCH TESTING/Cat-faces-dataset-master/.DS_Store` | `_archive/TORCH TESTING/Cat-faces-dataset-master/.DS_Store` |
| `bruh.py` | `_archive/bruh.py` |
| `gen/test.py` | `_archive/gen/test.py` |
| `attempt/testXVII.py` | `_archive/attempt/testXVII.py` |
| `tother stuff/Untitled-1.py` | `_archive/tother stuff/Untitled-1.py` |
| `stuff/house coding/1.py` | `_archive/stuff/house coding/1.py` |
| `stuff/classwork/20 markers/1.py` | `_archive/stuff/classwork/20 markers/1.py` |
| `stuff/classwork/topic 2/2.2.2/etc/SUB-PROGRAM.py` | `_archive/stuff/classwork/topic 2/2.2.2/etc/SUB-PROGRAM.py` |
| `stuff/misc` | `_archive/stuff/misc` |
| `stuff/build` | `_archive/stuff/build` |
| `stuff/dist` | `_archive/stuff/dist` |
| `stuff/work` | `_archive/stuff/work` |
| `stuff/turtle challenges` | `_archive/stuff/turtle challenges` |
