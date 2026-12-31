# DoodlePop Kids — Fix-It Farm

Production repo for the **Fix-It Farm** show on the DoodlePop Kids channel:
show bibles, reference art, shared audio, and every asset for each Short.

Any file can be attached to a generation by URL:

```
https://raw.githubusercontent.com/geofftrevino-bot/doodlepop/main/<path>
```

## Layout

```
docs/                     show bibles and production notes
  character-bible.md        locked character descriptions (current: v3)
  location-bible.md         sets and plates
  prop-rules.md             with-prop / no-prop reference rules
  audio-bible.md            voices, theme, catchphrases (current: v2)
  asset-pipeline.md         how assets move between the repo and ElevenLabs
  intro-shorts-pack.md      the first five Shorts and the repeatable formats
  file-renames.md           old root-level filename -> new path
  vo-retake-guide.md        recording + PR steps for single-take VO
  vo-retake-plan.md         timing anchors for re-timing takes to picture
  rebuild-workflow.md       step-by-step loop for rebuilding a Short, with costs
  shorts-catalog.md         every Short by premise + the duplicate check (read first)
  spec-format.md            fields of shortNN_spec.json
episodes/
  ep01/                     "Welcome to Fix-It Farm": script.md, shot-list.md
refs/
  characters/               approved character reference renders
    poses/                  four standard starting poses per character (plain bg)
  locations/                approved location plates (16:9)
  scenes/                   9:16 scene references: a character on-model in a set,
                            the start point for Shorts (see docs/location-bible.md)
audio/
  theme/                    theme_full.mp3, theme_sting.mp3
  catchphrases/             catch_<character>.mp3
  signoffs/                 signoff_<character>_<mood>.mp3 (party, classroom, secret)
  tones/                    tone_<character>_<mood>.mp3 (main-line targets)
shorts/
  shortNN_<slug>/           everything for one Short (see below)
tools/
  mix_short.py              prompt, frame grid, re-time, lip-sync track and mix from a spec
  lock_background.py        one still background through main clip and outro, and the join check
  picture_fixes/            older one-off picture repairs
archive/                  superseded takes, old doc versions, exact duplicates
```

## Shorts

| # | Folder | Lead |
|---|---|---|
| 1 | `short01_farm_intro` | ensemble |
| 2 | `short02_rocco_intro` | Rocco |
| 3 | `short03_clover_intro` | Clover |
| 4 | `short04_sprocket_intro` | Sprocket |
| 5 | `short05_nugget_intro` | Nugget (+ Sprocket shots b/c) |
| 6 | `short06_mystery_tool` | Sprocket |
| 7 | `short07_nugget_sorts` | Nugget |
| 8 | `short08_grow_test` | Clover |
| 9 | `short09_morning_checklist` | ensemble (shots a–d) |
| 10 | `short10_doesnt_belong` | Sprocket |
| 11 | `short11_what_sound` | Rocco |
| 12 | `short12_nugget_counts` | Nugget |
| 13 | `short13_color_garden` | Clover |
| 14 | `short14_before_you_fix_it` | Sprocket |
| 15 | `short15_stop_look_listen` | Rocco |
| 16 | `short16_droopy_sunflower` | Clover |
| 17 | `short17_nugget_learns_to_fly` | Nugget |
| 18 | `short18_wobbly_wheel` | Sprocket |
| 19 | `short19_everything_has_a_place` | Rocco |
| 20 | `short20_stuck_carrot` | Clover |
| 21 | `short21_up_and_down` | Nugget |
| 22 | `short22_new_year_countdown` | Rocco |
| 23 | `short23_look_how_youve_grown` | Clover |
| 24 | `short24_secret_spinner` | Sprocket |
| 25 | `short25_quiet_voice` | Rocco |
| 26 | `short26_nugget_circle` | Nugget |
| 27 | `short27_busy_bee` | Clover |
| 28 | `short28_sticky_magnet` | Sprocket |
| 29 | `short29_strawberry` | Rocco |
| 30 | `short30_little_light` | Nugget |
| 31 | `short31_clover_shares` | Clover |
| 32 | `short32_heavy_light` | Sprocket |
| 33 | `short33_puddle` | Nugget |
| 34 | `short34_sorry` | Rocco |
| 35 | `short35_nose_knows` | Clover |
| 36 | `short36_leaky_bucket` | Sprocket |
| 37 | `short37_umbrella` | Rocco |
| 38 | `short38_butterfly` | Clover |
| 39 | `short39_shadow` | Nugget |
| 40 | `short40_squeaky_gate` | Sprocket |
| 41 | `short41_big_breath` | Nugget |
| 42 | `short42_pattern` | Rocco |
| 43 | `short43_ramp` | Sprocket |
| 44 | `short44_will_it_float` | Clover |
| 45 | `short45_peekaboo` | Nugget |
| 46 | `short46_music` | Sprocket |
| 47 | `short47_stretch` | Rocco |
| 48 | `short48_rainbow` | Clover |
| 49 | `short49_freeze_dance` | Nugget |
| 50 | `short50_stop_go` | Sprocket |
| 51 | `short51_clean_wings` | Nugget |
| 52 | `short52_thank_you` | Clover |
| 53 | `short53_big_little` | Rocco |
| 54 | `short54_dandelion` | Clover |
| 55 | `short55_tall_tower` | Sprocket |
| 56 | `short56_sleepy_time` | Nugget |
| 57 | `short57_lost_hat` | Rocco |
| 58 | `short58_little_snail` | Clover |
| 59 | `short59_barn_echo` | Nugget |
| 60 | `short60_measures_first` | Sprocket |
| 61 | `short61_high_five` | Rocco |
| 62 | `short62_silly_face` | Nugget |
| 63 | `short63_string_phone` | Sprocket |
| 64 | `short64_orange_leaf` | Clover |
| 65 | `short65_takes_turns` | Rocco |
| 66 | `short66_recycles` | Sprocket |
| 67 | `short67_sneeze` | Nugget (test, awaiting approval) |
| 68 | `short68_right_tool` | Sprocket (test, awaiting approval) |
| 69 | `short69_big_hug` | Clover (test, awaiting approval) |
| 70 | `short70_warm_scarf` | Rocco (test, awaiting approval) |
| 71 | `short71_one_foot` | Nugget (test, awaiting approval) |
| 72 | `short72_pinecone` | Clover (test, awaiting approval) |
| 73 | `short73_goes_boing` | Sprocket (test, awaiting approval) |
| 74 | `short74_melting_ice` | Clover (test, awaiting approval) |
| 75 | `short75_heartbeat` | Rocco (test, awaiting approval) |
| 76 | `short76_rumbly_tummy` | Nugget (test, awaiting approval) |

## Naming convention

All lowercase, words separated by `_`, Short numbers zero-padded to two digits.
Every file in a Short's folder starts with its `shortNN_` prefix, so a file
still makes sense on its own once it's downloaded or uploaded somewhere else.

| What | Pattern | Example |
|---|---|---|
| Composite still (frame one) | `shortNN_still[_<shot>_<character>].png` | `short09_still_a_rocco.png` |
| First / last frame grab | `shortNN_firstframe.png`, `shortNN_lastframe.png` | `short08_lastframe.png` |
| Silent generated clip | `shortNN_clip[_<shot>][_vN].mp4` | `short12_clip_v3.mp4` |
| Finished Short with sound | `shortNN_final.mp4` | `short14_final.mp4` |
| Voice line | `shortNN_vo_<character>_NN.mp3` (or `_tag`) | `short07_vo_nugget_03.mp3` |
| Voice take (whole Short, one file) | `shortNN_vo_<character>_take.mp3` | `short07_vo_nugget_take.mp3` |
| Continuation tail clip | `shortNN_clip_tail.mp4` | `short06_clip_tail.mp4` |
| Lip-synced clip | `shortNN_clip_vN_lipsync.mp4` | `short14_clip_v3_lipsync.mp4` |
| Lip-sync voice track | `shortNN_vo_lipsync_track.mp3` | `short14_vo_lipsync_track.mp3` |
| Short spec | `shortNN_spec.json` | `short14_spec.json` |
| Sound effect | `shortNN_sfx_<name>.mp3` | `short11_sfx_tractor.mp3` |
| Character reference | `<character>[_<variant>]_ref.png` | `nugget_hero_ref.png` |

Rules of thumb:

- **Multi-shot Shorts** use a shot letter after the type: `_a_`, `_b_`, `_c_`…
- **Versions** are `_v1`, `_v2`… Don't add `_2`, `_final_final`, `(1)`, etc.
- **Retakes**: keep only the approved take in the Short's folder; move the
  replaced one to `archive/shorts/shortNN/`.
- **Docs** go in `docs/` with no `doodlepop-kids-` prefix and no version suffix.
  Replace the file in place and let git keep the history. Copy an old version
  to `archive/docs/` only if it needs to stay easy to find.
- **New Short**: create `shorts/shortNN_<slug>/` and add it to the table above.
