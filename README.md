# EcoQuest: Guardians of the Green City

A 2D waste-sorting game built with Java, JavaFX and FXGL. Play as Lena or Adam, whose twin was kidnapped by the evil **Queen Bijou of the Grand Heap**. Pick up litter, sort it into the right bins, row a boat to pick up trash in the river, plant and grow saplings, and fight your way through bosses to rescue your sibling from the Queen's palace.

> **Version 0.8.0.** Final build of the finals group project by group *codevibers* for Object Oriented Programming.

## Requirements
- JDK 21
- Maven

## Run
```bash
cd ecoquest-fxgl
mvn javafx:run
```
Progress, coins, cosmetics, and records are saved to `~/.ecoquest.properties`. Settings > Data > Resets All Progress erases them.

## Story and Game Flow
```
Pick a sibling -> Intro -> Kidnapping -> Levels 1-3 -> Boss 1: Muck Mound
  -> Levels 4-6 -> Sir Filament's cutscene -> Boss 2: the escape
  -> Levels 7-10 -> Mother Nature's grove -> Palace -> Boss 3: Queen Bijou
  -> Transformation -> Reunion and ending
```
1. **Story:** pick a sibling to play as (Lena or Adam). The other sibling is kidnapped. Mother Nature names you a Guardian of the Green City. After every level a villager thanks you and charges your Spirit Bottle.
2. **Campaign (10 levels):** Residential Area, Public Park, River, Industrial Zone, Market Rush, Sunny Beach, Toxic Landfill, Arctic Outpost, Jungle Delta, Mega City.
3. **Bosses:** encounters after levels 3, 6 and 10.
4. **XP and attributes:** sorting, planting, fishing and missions give XP. Every level-up (max level 30) offers 3 attribute choices.
5. **Coins and shop:** correct sorts earn coins for the cosmetics shop.

## Gameplay
- Carry litter to the bin that matches (plastic, paper, glass, metal, organic). A correct sort gives +10 score and -5 pollution. A wrong bin costs score and resets your combo. Chain sorts for up to x4.
- Plant seeds in empty spots for score and a growing tree. Row the boat to collect river litter worth more points.
- Bins fill up: press the spacebar key next to one to empty it. Eco Boost stars give x2 score.
- Leftover litter raises pollution. At 100% you lose. 3 stars need pollution under 25% and 2 or fewer mistakes.
- Later levels add swapping bins, currents, rain and factory bribes.
- Optional **level briefing** before each level (Settings > Gameplay).

### Game modes
Time attack (90s), Endless Survival, Chaos Mode (bins keep swapping), Speed Sort (25 items, get the fastest time) and Zen Garden (no pressure). Each pays a flat coin reward at the end and keeps your best record.

### Bosses
You have 3 hearts in boss fights. Bosses get faster and meaner at half health, and every attack shows a warning first.

| Boss | After | Type | Attacks |
|---|---|---|---|
| Muck Mound | Level 3 | Fight | Gunk Shot, Sludge Bomb, slime rain, puddles, sludge ring |
| Sir Filament | Level 6 | Escape chase (cannot be beaten) | Junk cubes, stink clouds that slow you down, ghosts, lunges |
| Queen Bijou of the Grand Heap | Level 10 | Fight, two phases | Phase 1: Jagged Bottle Caps (ricochet), Rusted Rebar and Pipes, Rolling Tires, Leaky Car Batteries, Tied Trash Bags. | Phase 2: **Play to experience**

- **Aiming:** move in eight directions, aim with the mouse and hold left-click, Enter or Z to fire the Spirit Bottle. Turn on auto aim in Settings > Controls to lock shots onto the boss.
- **The escape:** run for the exit and loop around the junk cubes to shake Sir Filament off. Enter or Z throws the bottle to stun him and pop ghosts.
- **Boss Replay:** Game Modes > Boss Replay lets you refight any beaten boss as Lena or Adam for 15-25 coins, with a best-time record and a one-time 30 coin bonus for a new record. No XP.

## Features
- **XP and attributes (11):** Swift Boots, Strong Gloves, Eco Scanner, Sturdy Boat, Helper Drone, Lucky Clover (primary) and Coin Purse, Fresh Air, Steady Hands, Green Thumb, Quick Learner (secondary). The first clear of a story level always levels you up. Replaying a cleared level gives 40% XP.
- **Cosmetics shop:** 6 outfits per sibling (some themed pairs: Christmas, Summer, School Uniform, Casual), 5 hair colors and 5 boat paints.
- **Settings** (main menu and pause menu):
  - Audio: music volume, SFX volume, sound on/off
  - Display: fullscreen, screen shake
  - Controls: auto aim or cursor aim, key reference
  - Gameplay: level briefing
  - Data: version, reset all progress (main menu only)
- **Cutscenes:** intro of the story, kidnapping of sibling, Sir Filament's introduction and the escape, Mother Nature's grove, palace, transformation, ending.
- **Music:** a track for the title and menus, every campaign level group, each boss (two for Queen Bijou), dialogue scenes, the chase, the villager scenes, the intro and the ending.
  
## Controls
| Key | Action |
|---|---|
| Arrows / WASD | Walk (also moves you in boss fights and the chase) |
| E / Z / Enter | A button (pick up / drop / sort / plant). In boss fights and the chase: fire the Spirit Bottle. After dying: retry |
| Space | Empty bin |
| B | Boat |
| P / Esc | Pause (also the PAUSE button, top right) |
| X | Back in menus. In boss fights: quit to menu |
| M | Mute |

## Project Layout
- `model/`: pure Java game rules on a 15x10 tile grid (no JavaFX). `GameSession` holds the whole game state. Also `Levels` (campaign and modes), `Progression` (XP and level-ups), `Attribute`, `Cosmetics` and `Save`.
- `story/`: `StoryState`, the story wording and art shared by the cutscenes and boss fights.
- `view/`: FXGL/JavaFX screens.
  - Gameplay: `PlayScreen`, `MapView`, `Hud`, `DialogBox`, `MenuBox`, `PauseOverlay`.
  - Menus: `MainMenuScreen`, `LevelSelectScreen`, `ModesScreen`, `BossReplayScreen`, `ShopScreen`, `Wardrobe`, `AttributesScreen`, `AttributeChoiceScreen`, `SettingsScreen`, `HowToScreen`, `CharacterSelectScreen`, `ConfirmNewGameScreen`, `ConfirmResetAllScreen`.
  - Story and bosses: `IntroScreen`, `KidnapCutsceneScreen`, `VillagerRewardScreen`, `KnightCutsceneScreen`, `GroveCutsceneScreen`, `PalaceCutsceneScreen`, `TransformationScreen`, `VictoryScreen`, `BossStoryScreen`, `BossDef`, `BossFightScreen`, `ChaseScreen`.
- `EcoQuestApp` + `InputState`: window setup, screen switching, keyboard input.
- `src/main/resources/assets/`: textures, music and the Silkscreen font.
- `tools/`: art and music generators (see below).

## Art and Music Tools
All art and music is generated by the scripts in `tools/`. Run them from `ecoquest-fxgl/`. Install `pip install pillow numpy` (all scripts need Pillow, the music scripts and some art scripts also need numpy). You only need them if you want to change the assets, and you can swap in hand-made files with the same name and size.

Run `gen_sprites.py` first. It writes the base textures, and the scripts below redraw parts of them.

| Script | Output |
|---|---|
| `gen_sprites.py` | Base textures: sprite sheets, outfits, items, bins, tiles, backdrops, bosses, NPCs |
| `gen_level_art.py`, `gen_level_art_b.py`, `gen_level_art_c.py` | Backdrops and tiles for levels 1-3, 4-6 and 7-10 |
| `gen_title.py`, `gen_meadow.py` | Title screen and the ending meadow |
| `gen_sky_dusk.py`, `gen_mountain_road.py` | Story backdrops |
| `gen_cutscene_art.py <textures folder>` | Park and flower field for Sir Filament's cutscene |
| `gen_park_villagers.py` | Park villagers (`npc/park_*.png`) |
| `gen_knight_sprites.py` | Sir Filament sprites (needs `tools/knight_source.png`) |
| `gen_wood.py` | The wall of living wood, seed and glow |
| `gen_truck.py` | The dumpster truck |
| `gen_trash_sprites.py <output folder>` | Queen Bijou's thrown trash |
| `gen_edge_minions.py`, `gen_hazards.py` | Phase 2 guards, banana peel and meteor |
| `gen_title_music.py`, `gen_story_music.py`, `gen_level_music.py` | Title, story and campaign music |
| `gen_mound_music.py`, `gen_boss_music.py`, `gen_boss_music_p2.py` | Boss music |
| `gen_dialogue_music.py`, `gen_knight_music.py`, `gen_chase_music.py` | Dialogue and chase music |

`tools/ProgressionCheck.java` checks the XP and level-up rules headlessly (instructions at the top of the file).

The palace hall backdrops (`palace_hall.png`, `palace_hall_clean.png`) and `knight_source.png` are kept as finished art. Their source files are not in the repo.

## Testing and Development Status
- **Model layer:** compiled and fuzz-tested headlessly on all 15 levels/modes (10 campaign levels + 5 modes). A greedy bot clears level 1 with 3 stars. XP and level-up rules are covered by `tools/ProgressionCheck.java`.
- **View layer:** runs with FXGL 21.1 via `mvn javafx:run` / IntelliJ and has been playtested by the author.
- **Not done:** gamepad/mouse support, balance tuning (movement is tile-based, so speeds and reach differ from the earlier Swing prototype), animated clouds/factory smoke, background music (only the chase theme exists).

## Design Notes (OOP)
- **Abstraction and inheritance:** `Pickup` is an abstract class extended by `WasteItem`, `SeedItem` and `BoostItem`. `Screen` is the abstract base of all the game's screens, and `ListScreen` (also abstract) extends it for `LevelSelectScreen` and `ModesScreen`.
- **Polymorphism:** `EcoQuestApp` holds one `Screen` and calls `enter()`, `update()`, `exit()` and the input handlers (`onConfirm()`, `onPause()` and so on) without knowing which screen it is. Each `Pickup` subclass overrides `sprite()`.
- **Interfaces:** `SessionListener` is implemented by `PlayScreen`, so `GameSession` notifies the view without depending on it (observer pattern).
- **Encapsulation and separation of concerns:** the `model/` package has no JavaFX code. `GameSession` owns the game state, `Save` handles persistence and `Progression` holds the XP rules.
- **Enums with behavior:** `BossDef` holds each boss's stats, art, arena and story lines. `Attribute`, `Sibling`, `BinType` and `WasteType` carry their own data and methods.
- **Records:** `Cosmetic` and `Progression.Result` are immutable data holders.
- **Composition:** `Hud`, `DialogBox`, `MenuBox` and `PauseOverlay` are reusable pieces built into the screens.
  
## Disclaimer
- Parts of the code were AI-assisted.
- It runs from the terminal with `mvn javafx:run` or from an IDE. A standalone installer is not included.
- FXGL and JavaFX are third-party libraries and belong their respective authors and licenses.
