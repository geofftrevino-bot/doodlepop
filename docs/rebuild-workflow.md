# Fix-It Farm — REBUILD WORKFLOW

> **Tool:** `tools/mix_short.py` · **Spec:** `docs/spec-format.md`
> **Worked examples:** Short 6 (`short06_spec.json`), Short 7 (`short07_spec.json`), Short 5 for two speakers

One Short at a time. All `mix_short.py` steps are local and free. **Start with
*THE PLAYBOOK* below**; the older paths further down are kept for reference.

---

## CHARACTER CONSISTENCY (from Short 2 v2 on) — every new picture

The official look of each character is its reference in `refs/characters/`
(`rocco_ref.png` is the v2 look from Short 15). Veo copies whatever its start
frame shows, so the start frame decides whether a character is on model.

1. **Start frames come from the ref, never from an older Short's still or clip.**
   Make each new still with `gemini-3-pro-image`: the character's ref as image 1,
   the old still or a location plate as image 2 for the setting only, 9:16, 2K.
   Crop to 1080x1920.
2. **Paste the character bible's description into every Veo prompt** (the
   `> **NAME:**` line), plus "keep every character exactly on-model".
3. **List everyone on screen in the spec's `cast`** (e.g. `["rocco", "nugget"]`).
4. **Run `refcheck` on every new still and clip before any voice work:**
   `mix_short.py refcheck <spec> --out check.png` puts each cast member's ref beside
   frames from every shot. Off model → regenerate the still, not the voice.
5. **A tail starts from a frame of the clip it follows**, which is already on model.
6. **Changing a character's look** = a new ref in `refs/characters/`, the old one in
   `archive/refs/`, the bible updated, and the Shorts that show the old look listed
   in the bible until they're rebuilt.

## THE PLAYBOOK (Shorts 4–7 rebuilds) — use this

Veo's standard model speaks the lines on camera, the voice changer turns that
speech into the character's voice without moving a syllable, and a 4s tail clip
gives the sign-off a moving mouth. The sign-off's audio is always the shared
recording in `audio/signoffs/`, never a voice-changed tail. Every step below
comes from a fix in *What we learned*.

### CREDIT RULES (audit 2026-11-12 — read before any paid step)

October–November used about a month of ElevenLabs credits (~$76) on four
Shorts plus the reference stills. Where it went: **reference stills ~$50
(two-thirds)** — 128 image options bought to keep 26 — and Shorts 18–20 plus the
shelved Rattly Tractor ~$26. Rules that would have halved it:

| # | Rule | Saves |
|---|---|---|
| C1 | **Never let an image node run 4 options when you need 1–2.** `run_flow_nodes` always makes 4. For stills and any reference work use `creative_generate_in_flow` with `generations_count: 2` (1 for a small, safe change). The refs were run as 4 × 26 nodes. | ~50% of every image step |
| C2 | **Tails without audio: `generate_audio: false`.** 4s silent = **$0.20** on lite, $0.80 on standard ($1.60 standard with audio). The sign-off audio is always the shared recording, so the tail's own audio is only used to find the mouth onset — read that off a 6–8 fps face grid instead (free). | $0.80 / Short |
| C3 | **Price the main clip on `veo-3.1-lite-generate-001` first.** 8s 1080p with audio = **$0.64** vs $3.20 standard (resolution doesn't change the price; 720p = 1080p). **Lite passed on Short 21 (Nugget, both clips) and is the first choice for main and tail.** It's proven on one character with no props, so still run every check, above all to the last frame (its quirks are under *Short 21* in *What we learned*). Fall back to standard only when lite fails, and re-quote first. Fast (`veo-3.1-fast`, $1.20/8s) already failed on eyes, wings and mouths. | up to $2.56 / Short |
| C4 | **Skip the still** whenever the opening fits a scene ref as-is (step 3). | $1.61–$2.01 |
| C5 | **Duplicate check before scripting** (step 0). | a whole Short |
| C6 | **Estimate every run and tell the user the exact cost first**; never re-run a video to "see if it's better" — fix by cutting, re-timing or splicing audio (pennies). | — |
| C7 | **One generation per audio step** (steps 11–12); transcribe only the voice-changed main and, once, the final mix. | pennies, but adds up |

**Target per Short:** lite main $0.64 + silent lite tail $0.20 + audio ~$0.06 =
**~$0.90** with no still. On standard: ~$4.10. Old typical was ~$6.50.

**Before the first paid step, check the workspace:** `account_get_usage` (balance)
and `voices_list_mine` (all four character voices listed). There are two
ElevenLabs workspaces and only the Pro one has the voices.

**Story**
0. **Run the duplicate check in `docs/shorts-catalog.md` before scripting —
   every new Short, no exceptions.** Same lead + same problem, fix, lesson or
   hero prop (two or more) = a repeat; also skip anything on the *Retired* list.
   In the plan shown to the user, name the closest existing Short and why this
   one is different. The shelved "Rattly Tractor" repeated Short 14 (Sprocket,
   tractor, loose bolt) and wasted ~$4.90 because this check didn't exist.

0b. **Plan the tones** (`docs/tone-standard.md`). Choose the landing first (party,
   classroom or secret), then the opening: same tone all through, or a planned
   change at a story beat. The last main line and the outro always match. Name each
   line's tone in the plan and say why; a guest tone needs its sample heard first.
0c. **Choose the references in the plan, and open every one before using it:**
   - **Scene ref** for the set, by story, not habit. Check when that character last
     used it (`docs/shorts-catalog.md` and recent stills).
   - **Pose ref** that suits the opening line *and* its tone: wave or proud for
     party, point for classroom, thinking for a quiet or puzzled secret opening.
     Sidekick Nugget: cheer or hop for party, look up for secret, salute for
     classroom. **Attach the pose picture itself; describing the pose in words doesn't count**
     (Shorts 37-46 skipped all ten). Leave it out only when none fits, and write why.
   - **Write both in the spec** (`refs.scene`, `refs.pose`) and run
     `tools/mix_short.py refs SPEC` before paying for a still. It fails if either is missing.
     Show the plan's scene and pose pictures to the user with the plan.
   - **Keep the set as it is.** Only story props are added. Don't move, resize or swap the
     buildings, windmill or character size.
   - **Character ref**: right variant (hero or sidekick Nugget, with or without a prop).
   - **Tone samples** for the tones in the plan, and the outro file.
   Each reference has one job: set, pose, identity or voice. If two disagree (a pose
   ref's hand holds something, a prop in the ref isn't in the story), say in the
   prompt which one wins. After every still and clip, compare the result with the
   refs side by side before showing it. Never edit or overwrite an approved ref; add
   a new one beside it, with the user's OK.

**Setup**
1. Fast-forward the branch to `main` (start fresh once a PR has merged) and open
   a draft PR for the Short.
2. Move the old version to `archive/shorts/shortNN/v1_<problem>/`; keep
   `shortNN_final.mp4` in place until the new one is approved.

**Start still**
3. **Start from the character's scene reference** (`refs/scenes/<character>_<set>.png`,
   see *Scene references* in `docs/location-bible.md`) when one fits the story:
   - Neutral standing start, no props in hand → use the scene ref itself as the
     Veo start frame and skip the still (saves ~$1.61). **Crop it to true 9:16
     first** (`crop=1536:2730,scale=1080:1920`): the refs are 1536x2752, slightly
     too narrow, and Veo fills the difference with ~5px black bars down both
     sides of the clip (Shorts 21 and 22).
   - Otherwise `gemini-3-pro-image` **via `creative_generate_in_flow` with
     `generations_count: 2`** (rule C1; `run_flow_nodes` would make 4), 9:16 / 2K
     set on the node: image 1 = the
     scene ref, image 2 = a pose ref from `refs/characters/poses/` (wave, point,
     thinking, proud), image 3 = the character's ref. "Keep the set, framing and
     size of image 1; the pose of image 2; on-model to image 3; add `<props>`."
     The set and framing stay fixed, so only the props and pose need checking.
   No scene ref for that character or set yet → the old way: the character's ref
   from `refs/characters/` as image 1 (never an old still), a location plate as
   image 2 for the setting only. Hero Nugget gets his cream chest patch.
4. Put every prop the story needs in the frame from the start, placed where the
   action will use it. Nothing may appear later.
   **Keep faces, props and the action out of the bottom 30% of the frame** —
   YouTube's title, handle and buttons cover it (`docs/intro-shorts-pack.md`
   rule 3; Short 1's Nugget "went missing" there). The scene refs leave open
   ground in front of the character, and that ground *is* the bottom 30%: put
   story props at chest height or beside the character (on a bench, crate,
   fence rail, the tractor), never on the ground in front of them.
   **Each of Sprocket's tools is in one place at a time.** He can use any tool,
   belt tools included, but a tool in his hoof is not in his belt, and a tool on
   the ground or bench is not in his hoof or belt (`docs/prop-rules.md`). Veo
   likes to refill a pouch (the shelved "Rattly Tractor": a red screwdriver in his
   hoof *and* in the pouch), so start from a still with the tool in his hoof and
   its place in the pouch empty, and say so in the prompt.
5. The run returns 2 options (C1). **Check every one before picking** — fixing a still
   afterwards costs an edit batch (Short 18: $1.51 to remove a second wrench when
   a clean option was already in the batch):
   - **One of each prop.** Look for a second copy in a belt, pouch, pocket or the
     background.
   - **Counted props match the line** ("one, two, three carrots" = exactly three).
   - **The right character variant for the role**: hero Nugget (cream chest patch,
     leads) vs sidekick Nugget; Sprocket without goggles; and so on.
   - Closest to the ref.
   Pick a clean one. If none is clean, re-run the still rather than editing: the
   edit tool returns 16:9 at 1K whatever the input, so an edit needs the node set
   to 9:16 / 2K and run again (2 more). Commit and push the pick, then attach it
   to the flow by its `raw.githubusercontent.com/<owner>/<repo>/<sha>/…` URL
   (asset uploads are blocked).

**Main clip** — `veo-3.1-lite-generate-001`, 8s, $0.64 (fallback: standard `veo-3.1-generate-001`, $3.20 — rule C3)
6. Prompt:
   - **Hook in the first 0.8s** (`docs/intro-shorts-pack.md` rule 1): the
     character is already moving or speaking by 0.4s; no slow open.
   - **Sprocket:** name where each tool is (step 4): the one he uses is the only
     one of its kind and its pouch place is empty; "the other tools stay in his
     belt the whole time".
   - The bible's description line and "keep exactly on-model".
   - **The tone block** from `docs/tone-standard.md`, the character's line for that
     tone, a few tone words on every spoken line, and the tone's negatives. For mixed
     tones, the action that carries the change.
   - "The camera is LOCKED OFF… never pushes in"; crates/props "stay fully in frame".
   - Timed segments, each line in quotes, in plain lowercase (all caps gets spelled
     out) plus "He speaks in ordinary words, never spelling anything out".
   - **End the last line by ~7s, then a mouth-closed, eyes-open hold to 8s** facing
     camera. The tail starts from a frame in that hold, so there must be one after
     the last word (Short 18's "All fixed!" ran to 7.8s and the clip ended on a
     blink, so the tail started from an earlier frame and the cut jumped back).
   - **Only ONE line before the silent action beat.** Veo pushes a second
     pre-action line past the action (Shorts 17, 19, 20: "One more big pull" came
     after the carrot was out). Script: one line, the silent action, then one or
     two lines reacting to it.
   - Wings/hooves "SOLID, OPAQUE… never see-through, even when he moves them";
     give any free hoof a job; "only ONE <prop>… no new objects appear".
   - Two speakers: tag lines by species ("THE PIG says") and say whose mouth stays shut.
   - "Audio: only <character>'s voice and <quiet ambience>. No music."
   - Negative: see-through wings, camera push-in, spelling out letters, objects
     appearing, second <prop>, music, cuts, text.
7. New nodes default to 16:9 / 720p (images 1K). Set 9:16 and 1080p, read the
   node back, then run. Never the fast model: it drifted eye
   colours, smeared wings and gave lines to the wrong mouth.
8. Check: a 4fps frame grid (staging, props, camera), full-size crops of anything
   that could smear, and a transcript of the clip's audio. Two speakers: grid both
   faces through every line.

**Tail** — lite, **4s**, silent (`generate_audio: false`), $0.20 (standard: $0.80)
9. Grid the main clip's last second. Cut on a frame **in the hold after the last
   line**: eyes open, mouth closed, props held the way they should stay, before
   Veo's late camera push-in (usually the last ~0.7s). Never on a blink. Save it
   as `shortNN_tailstart.png`; **the main clip ends at this exact frame** (main
   `use` = its time), so there's no jump back at the cut.
10. **Tone check first (free):** play the re-voiced main lines straight into the
    outro and get the user's OK on the pair before paying for the tail. Wrong tone,
    right picture = re-voice the lines (`docs/tone-standard.md` step 3), no re-roll.
    The outro is the plan's landing tone (`docs/outro-standard.md`: gestures, file lengths).
    Then **size the SPEAKING window to that recording's
    length** (2.0-2.35s): mouth closed 0-0.3s, SPEAKING from 0.3s, mouth closed
    after, holding the end of the gesture; only the sign-off in quotes; face to
    camera, no walking. The old 1.1-1.2s Clover and Sprocket recordings trailed off
    because Veo won't mouth the line in under ~1.7s. **Run the tail silent (`generate_audio:
    false`, $0.80 — rule C2)** and read the mouth span off a 6–8 fps face grid
    of the tail (first and last frame with the mouth open). Grid it and cut before the push-in, walk-off, or any extra
    unscripted word ("Huh?", "Ha.") Veo adds after the line.

**One background** — free, every Short from 57 on
10b. **Lock the background before any re-timing or mixing**, on the raw Veo clips:
    `tools/lock_background.py lock MAIN TAIL --out DIR --preview` (about a minute), look at
    `lock_sheet.png` (lit = from Veo, dark = locked), then the same without `--preview`.
    It holds the main clip's first frame as the background of both clips, stills the windmill,
    matches the outro's colours, and removes side lines and stray things that appear.
    - `--windmill X,Y,R` whenever the windmill shows (hub and sail length, 1080x1920 pixels).
    - `--keep` box round each second character and each prop that moves or changes (lamp, block, tub).
      **Read the `stilled_elsewhere` list: anything in it that belongs to the story needs a box.**
    - `--scenery` box on hay, grass or the like that has the character's own colours.
    Use the two `_locked.mp4` files in the spec. The older hand fixes in `tools/picture_fixes/` are
    only for what this can't do.
10c. `tools/lock_background.py check MAIN_LOCKED TAIL_LOCKED --sheet IMG`. "LOOK AT" is a prompt to
    look, not a fail: a pose that differs at the join also shows up. Then view full-size crops
    round the hat, ears and wings where they cross the windmill, in main and outro.
10d. **When no prop changes during the story,** give the main clip the outro's start picture as its
    end frame (lite takes start and end frames at no extra cost), so the pose matches at the join too.

**Voice** — pennies
11. **Main clip only.** Extract its audio, commit and attach it, then
    `audio_isolation` → `eleven_multilingual_sts_v2` with the character's voice id.
    `run_flow_nodes` on a node made by `creative_add_flow_node` makes 4
    variations and you use 1, so (confirmed on Short 19):
    - **Isolation:** `creative_generate_in_flow`, `connect_from` the audio node,
      **`generations_count: 1`** → 1 generation.
    - **Voice changer:** `creative_generate_in_flow` with `generations_count: 1`
      (its `voice_id` doesn't attach, so it fails free with "Select a voice"),
      then `creative_update_node` with the voice id on that same node, then
      `run_flow_nodes` it → 1 generation, because the node keeps its count of 1.
    Never voice-change raw audio (ambience makes it invent words); isolation
    needs ≥4.6s of audio, so pad shorter audio with silence.
12. Transcribe the converted main once. Fix a bad word by splicing it from an
    `eleven_multilingual_v2` read in the same voice (word cut from the loudness
    envelope, `atempo` 0.75–0.85 to fill the mouth span, no gain boost). Covers
    stretched ("beeolts"), shouted ("aah!nything") and garbled words. Don't try
    to turn a shout down; replace the word.
13. `silencedetect=n=-38dB:d=0.2` on the converted main gives each line's span.

**Assemble**
14. Take = the main clip's converted voice. **Sign-off = the shared
    `audio/signoffs/signoff_<character>_<mood>.mp3`**, silence trimmed, at natural speed
    (or `atempo` 0.9–1.15 at most, trimming the beat first), saved as `shortNN_vo_<character>_signoff.mp3`.
    Never voice-change the tail: on short clips the voice changer garbles words
    ("anythang", "Let him fix for me the lineman") and makes the first word
    halting. Check the shared file is in the right character's voice first
    (Short 5's `signoff_nugget.mp3` was once Sprocket). No transcript needed.
15. Spec: `lines` with `take` = [span start, end] and `at` = span start (plays each
    line where it was spoken, on the mouth); `signoff.at` = cut point + the tail's
    mouth onset (from the tail's face grid); `shots` (main
    `use` = cut point, tail `use` = ~0.5s past the sign-off), `cast`, beats. Then
    `check`, `seams`, `refcheck`, `mix`.
16. Commit, attach the mix's audio, transcribe it, and compare word for word.

**Approval**
17. Send `shortNN_v2_test.mp4`. Fix what the user flags (usually one word or one
    prop) and re-send.
18. On approval: test → `shortNN_final.mp4`, delete the test files, add the
    lessons below, update the PR description and mark it ready.

**Typical Short (from Short 21, see *Credit rules*):** ~$0.90 — no still, lite
main $0.64, silent lite tail $0.20, voice and transcripts ~$0.06; add
~$1.00 for a still at 2 options. Before: ~$6.50 (4 stills $1.60, tail with
audio $1.60). Short 18 cost ~$8.10, of which $1.51 was a still edit and
$0.13 unused audio variations. Don't pay for a lip-sync pass: it usually leaves
our cartoon faces unchanged (see *What we learned*).

Still valid from the older paths: prefer the user's own recorded take when one
exists (row 4c below), and record voice-over shots (character off screen) with
Eleven v3 + tags.

---

## NATIVE-DIALOGUE PATH (from Short 8 v2, fast model; superseded by *THE PLAYBOOK*)

The lip-sync pass doesn't work on our cartoon faces (see *What we learned*), so
the mouth and the words have to come from the same generation. Veo animates the
mouth to speech it generates itself; the voice changer then turns that speech
into the character's voice without moving a syllable.

| # | Step | Tool | Cost |
|---|---|---|---|
| 1 | **Speaking shots:** Veo with `generate_audio: true`, the exact line in quotes, the character facing camera, timed segments for the action, and "Audio: only <character>'s voice and <quiet ambience>" + `music` in the negative prompt | `veo-3.1-fast-generate-001` | $0.60 / 4s, $1.20 / 8s |
| 2 | Check the words: transcribe the clip's audio (Veo sometimes paraphrases) | `eleven_scribe_v1` | <1¢ |
| 3 | Strip ambience: voice isolator (needs ≥4.6s; pad shorter audio with silence) | `audio_isolation` | ~2¢ |
| 4 | Re-voice as the character: voice changer with their voice id, 2 variations. Timing stays within ~0.03s of Veo's | `eleven_multilingual_sts_v2` | ~2¢ |
| 4c | **Prefer the user's own recorded take when one exists** (Short 2 v3, approved over the voice-changed version). Split it at its natural pauses into phrases and fit each to Veo's mouth span: `at` = the span's onset minus the cut's lead-in, `tempo` = take phrase length / span length, kept within 0.85–1.15. Fit the shared sign-off the same way (pre-rendered with `atempo`). Transcribe the voice-only track (`lipsync-track --full`) to confirm no word was clipped | `mix_short.py` | free |
| 5 | **Voice-over shots** (character off screen): keep recording with Eleven v3 + tags, no lip sync needed | `eleven_v3` | ~1¢ / line |
| 4b | **Listen to / transcribe the re-voiced audio too.** The voice changer can garble a word (Short 12: "anything" → "anythang"). Fix a garbled line by fitting a v3 recording of it to Veo's speaking span (`atempo` to the span's length, placed at its onset); for the sign-off, use the shared `audio/signoffs/` file the same way | — | free |
| 6 | The sign-off is spoken in the last speaking shot the same way, so it matches the mouth; save it as `shortNN_vo_<character>_signoff.mp3` | — | — |
| 7 | Spec: `take` = the re-voiced audio, lines at their real positions, `shots` = the speaking clips + reused cutaways; `check`, `seams`, `mix` | `mix_short.py` | free |

Trade-off: Veo chooses the delivery, so v3 tags don't apply to speaking shots;
direct the read in the prompt ("says brightly and confidently"). No paid
lip-sync pass. Typical Short: ~$1.30–$2.

---

## FAST PATH (Shorts 3–8, superseded)

Fewer generations, fewer waits, and the timing and lip-sync gains kept. One
paid picture step and one paid lip-sync step per Short.

| # | Step | Command / tool | Cost |
|---|---|---|---|
| 1 | **Record each line separately with Eleven v3** and audio tags (`[excited]`, `[happy]`, `[curious]`…), 2 variations per line, all lines in parallel. v3 ignores `<break>`, which no longer matters. A bad line is redone alone | ElevenLabs speech | ~1¢ per line |
| 2 | Join the picked lines into the take and write the cut points | `assemble-take <spec> l1.mp3 l2.mp3 …` | free |
| 3 | Place lines on the story beats (the bloom, the reveal), not on mouths, and check | `retime`, `check` | free |
| 4 | **Picture:** reuse the existing clip if its staging works; otherwise one 8s Veo clip for staging. Chain 4s shots only when a gag needs a beat Veo won't hit in 8s (Short 3's bloom). End with a 4s tail for the sign-off | ElevenLabs video | $0.40–$1.60 |
| 4b | **Check every cut before paying for lip sync.** Fix any seam that jumps (see *Smooth handoffs* below) | `seams <spec> --out …` | free |
| 5 | Join everything into one silent picture and build one voice track (lines + sign-off) | `picture <spec>`, `lipsync-track <spec> --full` | free |
| 6 | **One lip-sync pass over the whole Short** (`sync-lipsync-v3`, `cut_off`). It fixes every line and the sign-off at once, so no 6fps face grids or per-line mouth matching | ElevenLabs video | ~$0.13/s (~$1.36 for 10s) |
| 7 | Set the synced picture as `clip` (drop `shots`/`tail`), mix, review, approve | `mix <spec>` | free |

**Before step 6, confirm shared assets are right** (each sign-off and catchphrase is in its own
character's voice). Short 5's `signoff_nugget.mp3` turned out to be Sprocket, and fixing
it after the pass meant re-syncing and splicing the ending.

### Smooth handoffs between sections

What made Short 5's cuts rough (seen with `seams`), and what to do instead:

| Problem | Fix |
|---|---|
| **Backgrounds don't match.** Each close-up was generated on a different set (shelves, pegboard, wagon wheel), so every cut jumped rooms | Make every shot of a Short from stills built on the **same location plate** (`refs/locations/`) and camera height. Or chain shots from cut frames (Short 3's chain was seamless) |
| **Shot scale jumps** close-up → wide → close-up | Use the wide shot once (open or button), and keep dialogue at one scale. One-character close-ups for lip sync, but matched framing |
| **Cutting mid-blink or mid-gesture** | Pick cut points on a settled pose; check both sides with `seams`, move `from`/`use` by a few frames |
| **Hard cut between separately generated clips** | Add `"xfade": 0.15`–`0.2` on the incoming shot (a short dissolve). Keep hard cuts for chained shots, where the frames already match. Each dissolve shortens the Short by its length, so re-place lines after |
| **Patching part of a synced picture** | Get every voice right first so the single lip-sync pass is final |

**Typical Short on the fast path:** ~$1.80–$3.00 and about 4 waits instead of 8–10.

What the docs say (ElevenLabs model guide, lip-sync family): the audio track
drives the result, so keep it clean (voice only, no music or SFX); the models
work best on clear, front-facing faces; `sync_mode` is the only setting. So:
stage speaking moments face-to-camera and give the pass a voice-only track.

---

## THE LOOP

| # | Step | Command / tool | Cost |
|---|---|---|---|
| 1 | Record the take with **Multilingual v2**, text and breaks from `docs/vo-retake-guide.md`. 2 variations | ElevenLabs speech | ~2¢ |
| 2 | Check the breaks rendered and pick the take that splits cleanly | `pauses <take>` | free |
| 3 | Write the spec: lines (cut points from step 2), planned beats, sign-off, SFX | edit `shortNN_spec.json` | free |
| 4 | Validate | `check <spec>` | free |
| 5 | **Grid the existing clip first.** If its action already matches the lines, skip to step 8 with it (Short 11 needed no new video). Otherwise generate the Veo prompt | `sheet <spec> --out …`, then `prompt <spec>` | free |
| 6 | **Estimate, get OK**, then generate the clip from `start_frame` | ElevenLabs video, `estimate_only` first | ~$0.80 |
| 7 | Download it as `shortNN_clip_vN.mp4` and make the frame grid | `sheet <spec> --clip … --out …` | free |
| 8 | Grid the face to see exactly when the mouth opens and closes. Update `beats` to what's on screen, then start each line when the mouth opens | `sheet <spec> --crop W:H:X:Y --fps 6 --to T --out …`, then `retime <spec> N=AT …` | free |
| 9 | Build the voice-only track and commit it, so ElevenLabs can fetch it by URL | `lipsync-track <spec>` | free |
| 10 | Optional: if the mouth still doesn't match after re-timing, **estimate, get OK**, then run the lip-sync pass: the **raw clip** + the track into `sync-lipsync-v3`, `sync_mode: cut_off` | ElevenLabs video | ~$1.06 |
| 11 | Download it as `shortNN_clip_vN_lipsync.mp4` and set it as `clip` in the spec | — | free |
| 11b | Optional: if the sign-off would play over a frozen frame, grab the clip's last frame, generate a **4s** Veo tail from it (Sprocket faces camera and speaks, then grins), save it as `shortNN_clip_tail.mp4`, and add a `tail` to the spec with `use` set to just past the sign-off. Set `signoff.at` to when the mouth starts moving in the tail | `ffmpeg -sseof`, ElevenLabs video | ~$0.40 |
| 12 | Mix | `mix <spec>` → `shortNN_final_test.mp4` | free |
| 13 | User watches and listens. Fix timing with `retime` and re-mix; don't regenerate unless the picture itself is wrong | — | free |
| 14 | On approval, rename to `shortNN_final.mp4` (replacing the old one) and delete the test | `git mv` | free |

**Typical Short:** 2¢ to about $2.30. Take ~2¢ always; clip ~$0.80 only if the existing picture doesn't fit; lip-sync ~$1.06 only if re-timing isn't enough; tail ~$0.40 only if the sign-off would freeze.

---

## WHAT WE LEARNED (Shorts 4, 14, 11, 10, 2, 3, 5 and 7)

- **Eleven v4 and v3 ignore `<break>` tags.** The pauses come out at ~0.4s, the
  same as pauses between sentences, so the lines can't be split. Use Multilingual v2.
- **Mix in stages, never one filter graph.** A single graph dropped the end of
  Short 4's last line ("Told you"). `mix` renders every stage to its own file.
- **Veo runs early and simplifies.** Both clips hit their beats about a second
  early, skipped a small beat, and moved the camera despite the prompt. So:
  4–6 big beats, mouth open/closed per beat, a locked-camera line, then re-time
  the voice to the picture rather than paying to regenerate.
- **Lip-sync with the voice only.** No music or SFX, the lines at their real
  positions, silence elsewhere. Leave the sign-off out if the face is off-screen by then.
- **ElevenLabs downloads work from the session.** Finished generations go
  straight into the repo; no manual download and upload needed.
- **Peak headroom.** Master to −1.5 dBTP so AAC encoding stays under −1 dB.
- **Re-time before paying.** Short 11's existing clip fit once the first line
  started when Rocco's beak opened (0.85s instead of the plan's 1.72s).
  Read mouth onset off a face-cropped `sheet`; plan anchors can be a beat late.
- **A line started late reads as bad lip sync.** A mouth moving with no voice
  is the most noticeable mismatch. Start lines on mouth onset, not after it.
- **Duck SFX under voice by hand.** Only the music is ducked automatically. An
  SFX that overlaps a line needs its own lower `gain_db` (−14 under voice, −8 alone).
- **Always record 2 variations.** One of the two Short 11 takes rendered no
  pause at all, even on Multilingual v2.
- **Rocco's sign-off is ~2s**, so his Shorts run ~9.5s with a longer held frame.
- **A tail beats a frozen frame.** Short 10's sign-off sat on a 1.7s freeze.
  A 4s Veo tail started from the last frame joins seamlessly; Veo's own mouth
  movement on a short catchphrase was close enough without a lip-sync pass.
  Use only as much of the tail as the sign-off needs, to keep Shorts ~10s.
- **Crops drift when the camera zooms.** On Short 10 a fixed face crop slid off
  the mouth; grid larger full frames instead.
- **The tails lip-synced almost perfectly without a lip-sync pass** (Shorts 10
  and 2). What they had that the 8s clips didn't:
  1. **The audio existed first.** The speaking window was sized to the actual
     sign-off (Rocco's 2.1s → a 0.4–2.6s SPEAKING beat), not to a plan guess.
  2. **One line per clip.** One speaking window, a closed beat before and after.
  3. **Face to camera the whole time**, no walking, turning or business with props.
  4. **Short clips (4s).** Veo holds timing far better over 4s than over 8s.
  5. **The audio went where the mouth actually opened** (read off a 6fps face grid).
- **Next Short to try it on: build the picture as a chain of 4s shots, one per
  line,** each started from the previous shot's last frame, with its SPEAKING
  window sized to that line's real length from the take. Trim each shot to its
  line plus the gap and join them. About $0.40 per line, so a 3-line Short plus
  sign-off tail is ~$1.60, less than an 8s clip + lip-sync pass (~$1.86), and
  it should sync better.
- **Chained 4s shots fix staging, not lip sync** (Short 3). Each shot joined
  seamlessly and the bloom landed, but Veo kept the talking to ~0.5–1s per shot
  however long the SPEAKING window was, and quoting the words in the prompt
  didn't change that. Only the ~1.3–2s sign-off tails line up on their own.
  Lines over ~1s need the lip-sync pass.
- **Veo starts the mouth at once and walks off at the end.** Put SPEAKING at
  0s, and cut a shot before the character turns away (Short 3 shot C at 3.3s).
- **Eleven v3 + tags for energy.** Multilingual v2 read Clover flat. v3 with
  `[excited]`/`[happy]` and a capitalised key word ("I GROW things!", "And LOOK
  what happens!") is livelier. Record line by line so v3's lack of `<break>`
  doesn't matter.
- **Watch for repeated words across a cut.** Short 3's "…and… look" read as an
  extra "and" between shots; script lines so each starts cleanly.
- **The fast path works with no new video** (Short 5: ~$1.85). Close-ups cut from
  existing clips, one character per shot, one lip-sync pass. But cutting between
  independently generated clips is where it shows its seams; see *Smooth handoffs*.
- **Match voice energy to the script's direction note with v3 tags.** Each line's
  note in `docs/vo-retake-guide.md` maps straight onto tags: "breathless, all-caps
  energy" → `[excited] [breathless]` + CAPS; "dry and fond" → `[warmly] [chuckles]`.
- **Stretch a clip with an inserted shot whose first and last frames are cut
  from the clip itself** (Short 7). The lines ran ~3s longer than the action
  before the carrot. A 4s Veo shot generated from the clip's frame at 5.4s to its
  frame at 5.5s slots between them with no visible join, and 1.1× `tempo` took
  up the rest.
- **Read the tail before setting `use`.** Short 7's tail walked off at ~3.4s, so
  the cut is at 2.9s (mouth onset 0.45s + 2.06s sign-off + a short grin).
- **The lip-sync pass often changes nothing on our cartoon faces** (found after
  Short 8). `sync-check` against the input shows Shorts 2, 5 (main picture), 6
  and 8 came back pixel-identical: the model found no face to sync, so the lip
  sync seen there was Veo's own mouth movement plus where we placed the lines.
  Only Short 5's sign-off, 7, 10 and 14 were edited at all. Wide shots with two
  characters and small rabbit or chick mouths fail most. **Run `sync-check`
  after every pass**, and don't pay for one on wide two-character shots.
- **The voice changer garbles short phrases** (Shorts 12–13). "Anything" came out
  as "anythang", and a 1s "…And Nugget." came out as "And magic" on both takes.
  Longer passages convert cleanly. Prefer the line as Veo spoke it inside a longer
  stretch (it's already on the mouth), and transcribe every re-voiced file.
- **Check every reused recording's voice, not just its file name.**
  `short13_vo_clover_tag.mp3` was Nugget's voice, like Short 5's sign-off.
  Short 5's `short05_vo_nugget_01/02` were Sprocket too (renamed `_SPROCKET_VOICE`).
- **Keep the action behind the speaker, not between lines** (Short 11). Prompting
  "a tractor rolls in" made Rocco stop and wait for it. Write the lines on a
  continuous timeline and put the event in the background while he talks.
- **Split a take only at word boundaries the transcript confirms** (Short 11).
  Splitting "trac-tor" at a dip in loudness read back as "the track"; Veo's long
  pauses inside a phrase are better matched with whole words ("It's the" /
  "tractor!").
- **Keep the smallest character out of the bottom 30% in group shots** (Short 1).
  Nugget at Sprocket's feet sat under YouTube's title and buttons and read as
  missing. Perch him on a shoulder or head instead. To move one character, edit
  the on-model still (it as image 1 + his ref) rather than re-rendering: a fresh
  five-reference render drifted Rocco off model.
- **Pull a shot's dialogue through to the end of the clip** (Short 1). Cutting
  the extract at Veo's last measured word clipped the tail of "…anything!".
  Trim silence afterwards, never before re-voicing.
- **Never start a tail from a blink** (Short 3). The main clip's last frame had
  Clover's eyes shut, so Veo invented her eyes and gave her blue, then brown
  irises (two fast tries and one standard try). Grid the last second, pick a
  frame with the eyes open, cut the main clip there and start the tail from it.
- **Props come from somewhere** (Short 3). Anything the action needs (a soil
  patch, a seed packet) is either in the start frame or pulled from a pocket on
  camera; otherwise Veo pops it in from nowhere.
- **Check a new node's settings before running it** (Short 5 v2). New image and
  Veo nodes default to 16:9 (images also to 1K, Veo to 720p) whatever the prompt
  says, and a 16:9 still cost a wasted pair of renders. Create with
  `estimate_only`, read the node, set `aspect_ratio: 9:16` and `2K` / `1080p`, then run.
- **Two speakers in one Veo clip: check who says each line** (Short 5 v2). With
  "SPROCKET says… / NUGGET says…" Veo gave "Wrench, please" to Nugget's beak and
  added a "Ha!" and a second "Wrench" for Sprocket; the full transcript still
  read almost right. Tag every line by species ("THE PIG says", "THE CHICK
  says"), say whose mouth stays closed, and transcribe each speaker's span on
  its own before re-voicing. A two-shot tail can also invent a second prop in
  the free hoof: say "only ONE carrot… his other hoof stays empty".
- **Grid both faces through every line, not just the speaker's** (Short 5 v2). Veo
  kept Nugget's audio running to 2.7s but only moved his beak to 1.1s; Sprocket's
  mouth moved over the rest. The fix was an insert shot generated between the
  clip's own frames (start 1.1s, end 2.8s), used only until the other character
  starts talking, then a 0.2s dissolve back. `mix` needed `settb` for a dissolve
  after a hard cut (fixed in `NORM`).
- **End an insert on a frame where nobody is talking, and cut where Veo actually
  lands on it** (Short 5 v2). An end frame with Sprocket's mouth open made Veo
  have him talk through the insert, and the dissolve needed to skip that ghosted.
  With a mouth-closed end frame, Veo reached it at 3.67s of 4s; a PSNR search
  (`ffmpeg -lavfi psnr`) found the matching main-clip frame (3.72s) for a hard cut.
- **Tails with a free hoof: give it a job.** Twice Veo filled Sprocket's empty
  hoof (a second carrot, then a wrench); an explicit empty-hoofed thumbs-up held.
- **When the fast model keeps giving a line to the wrong mouth, switch to
  `veo-3.1-generate-001`** (Short 5 v2 sign-off). Three fast tails in a row had
  Sprocket mouthing Nugget's "We can fix anything!" (with audio, re-sequenced,
  and silent); the first standard-model try kept the pig's mouth shut. A
  gesture such as a thumbs-up also draws Veo to animate that character's mouth,
  so cut before it or give the gesture after the line.
- **Start a tail from a frame where the prop is held the way you want it kept,
  and say so** (Short 6 v2). Tail v2 started as Sprocket swung the wrench to the
  floor; Veo dropped it and the floor wrench smeared under the sign-off. Cutting
  0.4s earlier (wrench upright) and prompting "holds it UPRIGHT in his right hoof
  for the WHOLE clip… never drops it… the floor stays empty" held it.
- **Fix one garbled word by splicing, not regenerating** (Short 6 v2). Veo
  stretched "BOLTS" to "beeolts". Keeping its "It tightens" and splicing "bolts"
  from an `eleven_multilingual_v2` read in the same voice (word cut from the
  envelope, `atempo` 0.78 to fill the mouth span) cost $0.003 and transcribed
  clean.
- **Short 6 eyes: the fast model gave Sprocket brown, then blue irises** in three
  tries; the standard model kept them black (now stated in the character bible).
- **Never write a short word in ALL CAPS in a Veo line** (Short 7 v2). Veo read
  "BIG" and "DID" as letters ("B-I-G bolts", "I D-I-D it"). Plain lowercase plus
  "He speaks in ordinary words, never spelling anything out" fixed it.
- **Nugget's wings: describe them as solid, opaque fluff "even when he moves
  them"** (Short 7 v2). With that in the prompt and "transparent / see-through /
  motion-blurred wings" in the negative, the standard model kept them solid
  through a hop with wings out and a wing wave; v1 (fast model) smeared them
  see-through.
- **Veo creeps the camera in during the last ~0.7s even when told it's locked.**
  Grid the last second and cut before it (Short 7: 7.32s main, 6.3s tail).
- **A shouted syllable can't be turned down into a normal one; replace the word**
  (Short 7 v2 sign-off). Veo's "aah!nything" peaked ~15 dB over the line; a 5 dB
  dip with a low-pass still read as a scream. Splicing "anything" from an
  `eleven_multilingual_v2` read in Nugget's voice (`atempo` 0.82 to fill the beak
  span, no gain boost) fixed it.

### Shorts 16–18 (Nov 2026)

- **A word Veo cuts the clip on starts clipped** (Short 16 tail "Look"): the
  audio starts at full volume with no consonant attack, and the voice changer
  can't restore it. Splice that word from an `eleven_multilingual_v2` read in the
  character's voice. Better: start every speaking window after a short
  mouth-closed beat.
- **Veo can front-load an 8s clip** (Short 17): all three lines landed in the
  first 3.3s with ~0.3s gaps. It was still usable once the gag was reframed
  around the delivery (an over-confident "Ta-da!" before the flop), so read the
  clip before re-rolling.
- **Never voice-change a short tail** (Short 17): the 4s tail's raw audio came
  back as "Let him fix for me the lineman". Padding it past 4.6s and isolating
  first fixed the words, but the shared sign-off recording would have skipped
  all of it. That is now step 14.
- **Size the tail's SPEAKING window to the sign-off recording** (Short 18): a 2s
  window for Sprocket's 1.18s recording gave a 1.78s drawled mouth; slowing the
  recording 20% to fit sounded sluggish. Step 10.
- **Plan an eyes-open hold after the last line** (Short 18): the main clip ended
  on a blink right after "All fixed!", so the tail started from an earlier frame
  and the cut jumped back. Step 6 and step 9.
- **Pick a clean still; don't edit a flawed one** (Short 18): a wrench in the hoof
  plus one in the belt. The edit tool returned 16:9 at 1K, the re-run at 9:16 2K
  cost another 4 variations, $1.51 in all, while a clean option was in the first
  batch. Step 5.
- **`run_flow_nodes` makes 4 variations of every image and audio node**; video
  nodes make 1. Use `creative_generate_in_flow` / `creative_edit_image` with
  `generations_count` where you only need one.
- **Short 18 (8s main + 4s tail) came back with well-spaced lines** (0.48 / 2.52 /
  6.74s and a ~3s silent fix beat) when each segment had one line and the silent
  beat was the longest one. Plan beats that way.
- **Short 19 confirmed the tail rules** (~$6.47, no rework). A 0.3–2.4s SPEAKING
  window for Rocco's 2.09s sign-off gave a 2.08s mouth, so the shared recording
  played at natural speed. Cutting the main at 7.40s on an eyes-open frame and
  starting the tail from that same frame made the cut invisible. Veo added an
  unscripted "Huh?" after the sign-off with the beak moving; set the tail `use`
  just before it.
- **Veo may still reorder lines in the main clip** (Short 19): it said "Ah… mm"
  while pointing and moved the pointing line to after the action. Read the
  transcript against the beats before accepting; a reordered clip can still play.
- **A misplaced line can be replaced instead of re-rolling** (Short 20, a few
  cents): read a line that fits the moment in the character's voice with
  `eleven_v3` + an `[excited]` tag (2 takes), trim it, `atempo` within 0.85–1.15
  to the mouth span, mute the voice-changed original there and mix the new read
  in at the span (the take becomes a composite). Transcribe the composite once.
- **Short 16's settled-ear still keeps Clover's ears stable** (Short 20): pass
  `shorts/short16_droopy_sunflower/short16_still_v2.png` as image 2 "for her ear
  length only" and her ears held all 8s. Use `clover_noprop_ref.png` when a carrot
  is the story prop, so her pocket carrot isn't a second one.
- **Veo can drop a held prop in the last ~0.4s** (Short 20: the carrot vanished
  at 7.66s). Grid the end and cut the main before it; the tail prompt should say
  the prop "never disappears".

### Short 21 (Dec 2026) — first Short on Veo lite

- **Lite held Nugget on-model** from a scene ref: eyes, chest patch, tuft, opaque
  wings and a camera that never moved. The whole Short listed at ~$0.90 (~$0.47
  charged with a 50% launch offer).
- **Lite can swap the whole scene near the end.** At 3.33s of the 4s tail Nugget
  vanished and a pinwheel stood in his place. Grid every clip to its last frame
  and cut early (the tail was used to 2.7s; the sign-off was done by 2.3s).
- **It ignored "both feet stay on the grass"**: asked for a tiptoe stretch, it
  flapped and hovered for 2s. Don't build a lesson on a small, precise movement.
- **Check that the words match the action, not just the script.** Every word was
  right, but Veo said "and down" while he was up in the air. Fixed for pennies: a
  new `eleven_v3` "Uuup!" in his voice, `atempo` 0.87, on the open beak.
- **A silent tail still syncs.** With the sign-off quoted and a 2.0s SPEAKING
  window, the beak ran 0.38-2.30s and the 2.0s recording fitted at `atempo` 1.05.
- **Voice changer, simpler:** after `creative_update_node` sets the voice,
  `run_flow_nodes` takes `generations_count: 1`.

### Short 22 (Dec 2026) — Rocco on Veo lite

- **Lite passed on a second character** (~$0.47 charged, ~$0.90 list): Rocco held
  on-model in both clips, first try, no re-rolls. (Props: see Short 23.)
- **Several one-word lines in a row worked**: "Three." / "Two." / "One." each got
  its own nod with the beak closed between. The gaps came out at 0.2-0.4s, not
  the 0.6s asked for.
- **Counting? Give the wings a job** ("wingtips stay on his hips for every
  number"), so a wrong number of fingers can't appear.
- **Listen past the last word.** The voice changer turned farm ambience into a
  stray vocal burst 0.5s after the last line (the user caught it). Fade out and
  silence the take after the last word, before sending any preview.
- **Black side bars** come from a scene ref that isn't exactly 9:16: crop it first
  (step 3). To fix a finished clip: `crop=1062:1888:9:16,scale=1080:1920`, and take
  the tail start frame from the cropped picture.
- **Check moving background parts.** The windmill blades went see-through at
  1.4-3.3s. Fixed for free by laying clean blades from later in the same clip
  over them (locked camera), replacing only the blade pixels because the clouds
  drift. Put "solid windmill blades that barely turn" in windmill prompts; the
  tail had that and stayed clean.
- **Tail:** beak 0.31-2.08s, sign-off at `atempo` 1.1. Used to 2.6s, before a blink.

### Short 23 (Dec 2026) — two characters and a prop on Veo lite

- **Lite passed with two characters and a prop**, both clips first try: ~$0.68
  charged, ~$1.30 list, including one still. Only one character speaks; the
  prompt says "NUGGET NEVER SPEAKS: his beak stays closed" and tags lines by species.
- **One still option was enough** (~$0.40 list). Its one flaw, the red line level
  with the top of Nugget's head, was moved to his eye level locally for free. Fix
  a flat, simple prop locally before paying for another still.
- **Pick the tail's start frame for the silent character too.** At 7.4s Nugget's
  beak was wide open, which would have looked like he said the sign-off. Cutting
  at 6.92s (beak closed) kept it shut for the whole tail.
- **Lite grows extras on background buildings**: windmill blades sprouted behind
  the silo from ~1s. The camera is locked, so a feathered patch of the clean barn
  from 0.33s covered them. The tail prompt said "nothing on the roof and nothing
  turning" and stayed clean.
- **Zoom in on small characters' blinks.** Nugget's eyes went glassy for 4 frames
  in the tail; his own later blink, played in reverse, replaced them.
- **The voice changer made a stray sound after the last word again** (birdsong,
  7.2-8.0s), as in Short 22. Silencing after the last word is a standard step.
- **Tail:** mouth 0.38-2.2s, Clover's sign-off at `atempo` 0.87, cut at 2.29s
  before she blinks and turns away.

### Short 24 (Dec 2026) — the first mixed-tone Short

- **Secret, then party, worked on lite**: still, main and tail all first try, ~$0.68
  charged, ~$1.30 list. The face changed with the turn. The voices were re-recorded.
- **One line before a silent action, again** (Shorts 17, 19, 20). The plan had two
  whispered lines before the blow, and Veo put the blow between them. Swapping the
  two lines in the re-voice fixed the story for free ("Watch this." → blows →
  "Come close."). Look at what the mouth does before paying for a re-roll.
- **When Sprocket lifts a leg, the silver tool in his pouch turns into a wrench.** It
  happened in both clips, even with "both feet flat" and "no wrench" in the tail
  prompt. Free fix: draw a rounded silver end over the jaws, tracked to the belt
  frame by frame. Check the pouch in every frame of a kick, not a sample.
- **He moved the pinwheel out of frame at the end** (from ~7.4s). Cut before it, and
  say "stays fully in the picture" in the tail prompt (that worked).
- **A spinning pinwheel gains a blade or two.** The blades stayed solid; accepted.
- **Mixed tones need `keep_dynamics`** in the spec (see `docs/tone-standard.md`).
- **Tail:** mouth 0.25-2.6s with a close at 0.67s. Sprocket's party outro: "We can
  fix" at `atempo` 1.12, beat trimmed to ~0.1s, "anything!" at natural speed. Cut at 3.2s.

### Short 25 (Dec 2026) — party to secret, with a sleeping sidekick

- **Loud to hushed worked on lite**: still, main and tail all first try, 4,041 credits,
  ~$0.67 charged, ~$1.29 list. One line before the silent beat kept the order right. Veo
  put "Oops." on the look at Nugget instead of after it, which played better.
- **Two refs were enough for the still** (scene + sidekick Nugget). Refs add to the
  price: four came to $0.60 list, two to $0.40. Skip the pose and identity refs when
  the scene ref already shows the lead on-model.
- **Crop the still tighter to lift a small character out of the bottom 30%**, instead of
  paying for another still (`crop=1368:2432:168:320` here).
- **A sleeping sidekick still moves.** Nugget's eyes stayed shut, but his beak opened and
  his wings lifted at 6.8-7.6s, once Rocco had stopped talking. Cut before it (6.75s).
- **Rocco's hat band grew white polka dots when he dipped his head** (tail, 0.29-0.63s).
  Repainted plain red locally, free. Say "a plain red band, no dots" in his prompts and
  check the band whenever his head tips.
- **Secret gesture:** name the side of the picture for the raised wing (away from the
  other character) and ask for clear space beside the beak. It stayed clear.
- **Tail:** beak 0.5-2.4s. Rocco's secret outro at natural speed, beat trimmed by 0.08s.
  Cut at 3.1s, before the wing drops.

### Short 26 (Dec 2026) — classroom, one big prop

- **The first still cut off the wheel** (~$0.20 wasted). A prop as tall as Nugget's body
  doesn't fit beside him in 9:16. When the whole shape matters, ask for it at about the
  size of his head, raised on something, with a clear gap to the picture edge, and on the
  LEFT (YouTube's buttons are on the right). Moving a set prop leaves a copy behind: the
  old wheel stayed in the background and was painted out locally, free.
- **Read the scene ref at full size before calling a prop "already there".** The wagon wheel
  was small and half hidden, so a still was needed after all.
- **Lite adds effects of its own.** A white ring glowed around the wheel during "Round and
  round." It suited the lesson, so it stayed. Nugget pointed instead of tracing a circle.
- **Nugget turned see-through from ~7.5s.** Cut at 6.625s, in the hold after the last line.
- **The tail's beak can pause too long** (0.8s before "anything", then a slow word). Re-timing
  the picture locally (that stretch at 1.6-2.5x) fitted it to the approved recording at
  natural speed, so no second tail was needed.
- **Cost:** 7,476 credits, ~$1.23 charged, with only the images at half price.

### Shorts 27-36 (Dec 2026) — ten Shorts in one batch, all approved

- **Batching works.** One flow, all stills, then all clips, then all tails. One transcript of
  the ten joined soundtracks (fixed 8s or 12s slots) replaces ten separate ones.
- **Lite can't be trusted to eat or drop a prop.** Rocco let the strawberry fall twice, with
  the redo prompt saying it never falls. Don't pay for a second try: end the shot on the bite,
  or skip the frames after it and paint out the leftover locally (Short 29).
- **Props vanish or drop near the end of a clip** (spoon 2.6s, apple 6s, feather 7.6s, and in
  tails after ~2.7s). Look at the last 2 seconds at 12 frames a second before choosing the cut.
  A still prop under a locked camera can be put back from an earlier frame, free (Short 31).
- **Restart from the last good frame.** When only the second half of a clip is wrong, start a
  4s clip from the last good frame ($0.32) instead of redoing 8s ($0.64) (Short 28).
- **Check the prop does its job.** The patch landed beside the hole, so the hole was painted
  over (Short 36).
- **Transcribe the finished mix, not only the takes.** It caught a second "shh" in Short 27. Its word times also showed three outros starting late (28, 29, 31).
- **Patch frames in one pass.** Mixing separately extracted frames slipped by a frame and
  left a double edge.
- **Cost:** about 67,800 credits, ~$11.19 for ten (~$1.12 each) including two redos.

### Shorts 37-46 (Dec 2026) — second batch of ten, all approved

- **Two of anything in his hands: put both in the first frame.** Sprocket's second drumstick
  popped in and another vanished. Restarting from a frame with both sticks held fixed it (46).
- **Say "no captions ever appear" in the prompt too, not only the negatives.** Veo burned in wrong
  captions (46). On a plain, locked background they paint out free from a clean frame.
- **Silent tails drop, roll away or add props after ~2.7s** (oil can 40, ball 43, a whole drum 46).
  Freeze just that patch from an earlier frame, or end before it and slow the hold.
- **Never crossfade a tail back into the main clip.** The body and prop sit in other places and
  ghost. Hold the last good pose and keep only the background moving (37).
- **Time words from a sound picture, free.** ffmpeg `showspectrumpic` at 200 px a second shows each
  word's start and end in Veo's audio and in the voice takes. One transcript at the end still
  checks the words.
- **Keep Veo's own effects** (squeak 40, rolling 43, taps 46): cut from its audio where nobody speaks.
- **Show the change itself.** An umbrella went from closed to open in two frames and nobody
  flagged it (37). Step through every prop change frame by frame; it needs about ten frames.
- **Look at the background for things that make no sense**, not only at the character. A windmill
  floated on a hill that faded into sky (40), and the flaw came from the approved scene ref.
- **The windmill drifts** when Veo turns it: extra windows, sticks, a stray paddle (40). Ask for
  still sails, and check it against `refs/props/windmill_standard.png` in the first and last frame.
- **Cost:** about 65,000 credits, ~$10.70 for ten (~$1.07 each) including one redo.

### Background lock (Dec 2026)

- **The background change is at the join, not inside a clip.** Measured on the raw clips of 47-56: about
  1-3 of 255 levels of drift within a clip, a jump of 2-7 at the outro. So one background is held
  through both clips (`tools/lock_background.py`), instead of matching colours afterwards.
- **Veo often dissolves to another picture after the hold** at the end of the main clip. The tool
  cuts at the frame the outro starts from.
- **Numbers miss local faults.** With a join score near zero, a sail was still drawn over Sprocket's ear.
  Always look at full-size crops.
- **Tested on the raw clips of 47-56; the approved Shorts were not changed.** What it still can't do
  cleanly is a character in front of the turning sails: a nick in Nugget's tuft (49), a green speck by
  Rocco's hat (47), a faint line in the sky (48), a soft edge on Sprocket's ear (50).
- **Keep the character clear of the windmill in the still:** hat, ears and wings beside or below the
  sails, not in front, with room for the biggest move. Sails turning behind a moving ear are the
  hardest thing to hold (Shorts 48, 50, 54), so choose a set and a side where they don't meet. Don't move the windmill.
- **One clip for the whole Short isn't worth it:** Seedance 2.5, 11 s, quoted $6.10 (720p) to $13.65 (1080p).

### Shorts 47-56 (Dec 2026) — third batch of ten, all approved

- **Scene ref plus attached pose ref worked:** all ten stills came from the approved pairs.
- **Veo lite turned the windmill's sails in all six Shorts that show it (47-50, 54, 55)**, though
  the prompt asked for still sails. Plan the free local freeze (`tools/picture_fixes/`), and keep small
  things from flying across the windmill: those had to be redrawn (54).
- **After freezing the sails, compare with the raw clip** round the character's whole outline, in
  every few frames of main and outro: the first freeze cut off Rocco's hat (47) and the rainbow (48).
  Freeze the sails' moving shadow on the tower and door as well (55).
- **Veo re-tints every outro from its first frame.** Match the outro's colours to the main clip's last
  frame before mixing (`tools/picture_fixes/match_outro_colours.py`, free), then compare the frames
  on both sides of the cut.
- **Alone, Nugget is the hero; in a shared Short he is the helper, for the whole Short.** Start the
  still with the full-size hero, keep his chest facing us in the action, and compare his size, body
  and patch in the first, middle and last frames (51 grew from small and round to tall).
- **Never re-time by repeating or skipping whole frames:** it looks like jitter (49, and the outros
  of 47, 51, 52, 55, 56). Use `tools/picture_fixes/smooth_retime.py`, and stretch a pause only where
  he is already still.
- **Silent tails keep talking after the outro ends.** Hold a closed-mouth pose for the last
  0.7s (47, 52), or play earlier frames backwards to a closed beak (56).
- **Veo said a line twice** (52). Voice only the one where her mouth moves.
- **Dirt comes back after "All clean!"** (51), even in the redo. Paint it out.
- **Straw, hay and grass can still change colour at the outro join** when the whole picture matches on
  average (51). Compare area by area; fix with `tools/picture_fixes/match_outro_background.py`.
- **Smooth in-betweens smear fast wings and flying foam** (51). Keep fast movement at its original
  speed and slow only the still moments (`mixed_speed_retime.py`). Look at the fastest frames.
- **Veo can leave thin dark lines on the side edges** (51). Check the outer 8 pixels of every clip.
- **Give the main clip the outro's start picture as its end frame,** and draw the start still from that
  same picture: size, place and background then match (51).
- **Things grow in the corners and behind props** (a striped stick 54, a second wrench 55). Look at
  an enlarged crop round every prop, not only the whole frame.
- **Cost:** about 78,000 credits, ~$13 for ten (~$1.30 each) including three redos (51 twice, 52).

### Shorts 57-66 (Dec 2026) — fourth batch of ten, all approved

- **Background lock held in all ten.** It does not catch things Veo grows *inside* the area kept around
  the character: a second windmill on the barn roof (58), an extra screwdriver behind Sprocket's belt
  (63), changing clouds behind the hat (57). Compare that area with the main clip's first frame.
- **Every save used to come out about 2 levels darker,** so an outro saved once more than its main clip
  looked duller. Read and write with `accurate_rnd+full_chroma_int` (now in `lock_background.py`).
- **Outros can drop a prop after the line** (63: the tin can vanished). End on a pose before that.
- **Check the final frame for a half-closed blink** (63, 64).
- **All ten Veo clips had 4-5 pixel dark side edges.** Trim before anything else.
- **Cost:** about 62,000 credits, ~$10.25 for ten including one redo (60).

### Shorts 67-76 (Dec 2026) — fifth batch of ten, test versions

- **Never trim (zoom) an outro whose start picture came from an already trimmed main clip.** The 1% zoom
  shifted every outro, which made the join jump and spoiled the colour matching. Clean only its side
  edges (`fillborders` smear), then the outro lines up to a tenth of a pixel.
- **Colour matching used to lift black pupils to brown** (about 30 levels). It is now fitted on softened
  pictures with dark, middle and bright tones counting alike: about 3 levels.
- **Whatever hasn't moved since the join keeps the main clip's own texture** (`lock_background.py`), so
  joins now measure 0.2 where 0.5-1 was normal.
- **Bits of an ear beside the sails** (69, 74): give `--clear-frames A,B`, main frames in which the
  character stands clear of the windmill.
- **Start an outro with wings and arms down.** Raised wings hide the background, and Veo invents what is
  behind them when they come down (71: extra sunflowers, no barrel).
- **Compare the character with the approved picture, head to toe, at large size** (68). Veo grew a pink knot on
  Sprocket's bald head from 1.2s and the checks missed it, because they only looked at joins, mouths and props.
- **Lesson Shorts land better in classroom than secret** (69, 76: the user asked for the change).
- **Veo dropped the hay in the barn window as Rocco's hat passed it** (70). Compare first and last frames at
  large size; restored from the first frame.
- **Outros still drop a prop or turn away after the line** (72: pinecone at 2.9s; 73: turns at 2.7s).
