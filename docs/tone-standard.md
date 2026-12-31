# Tone standard: planned tones, a matched landing

Samples approved 2026-12-28. The Veo wording is untested until the next main clip.

Three **core tones** (also called moods): party, classroom, secret. Before this, Veo chose the main tone
(Clover's main lines measured about 276 Hz in Short 20 and 333 Hz in Short 23), so a
fixed outro could land after anything.

## What never bends

1. **Every tone is planned.** The plan names the tone of each line and why.
2. **The landing matches.** The last main line and the outro use the same core tone.
3. **A change of tone has a cause the viewer can see**: a reveal, a surprise, a
   fix, something falling asleep. It happens between lines, never inside one.
4. **It still sounds like the character**, and is never scary, mean or sarcastic.
5. **The user hears it before the tail is paid for** (the tone check below).

## What can flex: mixing tones

One tone all the way through is the simple default. Mix when it helps the Short land.
Normally one change, so two tones, because an 8s Short only has about three lines.
More than that needs a reason in the plan.

| Arc | Good for | Where it turns |
|---|---|---|
| secret → party | a surprise, a reveal | the reveal |
| classroom → party | learn it, then do it | the moment it works |
| party → classroom | big hook, then the lesson | when the explaining starts |
| classroom → secret | a lesson with a special tip | the tip |
| party → secret | winding down, bedtime | when things go quiet |
| secret → classroom | noticing something, then naming it | the answer |

These are starting points, not the only ones. **Choose the ending first**: how should
the viewer feel at the last line? That sets the outro. Then choose how to open.

If a change feels sudden, let a silent action or a clear pause carry it. Don't fix it
with a halfway voice.

## Guest tones: now and then

A moment may need something else: sleepy, amazed, worried, silly, proud. Use one when
no core tone fits, not for variety alone.

- One guest tone in a Short, normally for one line or beat.
- Return to a core tone by the last main line, so the outro still matches.
- Worried stays mild and is solved within the Short.
- Record the line as a sample first (`eleven_v4`, about a cent) and let the user hear
  it before the main clip. Save it as `audio/tones/guest_<character>_<tone>.mp3`.
- Add it to the log below, with what the user thought.

## How tones grow

- **Guest to standard:** when a guest tone has worked in about three Shorts, or the
  user asks, propose making it standard. That means a sample for each character who
  needs it, a prompt block, a gesture, and an outro if Shorts will end on it. It can
  belong to one character only.
- **A core tone can develop** (more playful, more detailed). Record the new version
  next to the old one, play both to the user, and replace it only on their yes.
  Finished Shorts keep what they shipped with.
- **Tone that keeps missing:** if one needs re-voicing twice, fix its prompt wording
  or sample before using it again.
- These rules can change too. Note the Short that showed why.

## Tone log

Add a row for every finished Short. Check it when planning: if the last few Shorts
all landed the same way, consider another landing, but the story decides.

| Short | Character | Tones | Lands on | Result |
|---|---|---|---|---|
| 23 | Clover | party all through | party | approved; main lines re-voiced after the clip |
| 24 | Sprocket | secret, secret, party, party | party | approved; first mixed Short, the turn is the pinwheel spinning; all lines re-voiced |
| 25 | Rocco | party, then secret, secret, secret | secret | approved; the turn is seeing Nugget asleep; whispers +6.5 dB, about 4 dB under the party line; all lines re-voiced |
| 26 | Nugget | classroom all through | classroom | approved; first classroom Short; all lines re-voiced, natural pace fitted within 4%; lines ~380 Hz into a ~310 Hz outro, and the user was happy with it |
| 27 | Clover | secret, classroom, classroom | classroom | approved; every line re-voiced |
| 28 | Sprocket | classroom, party, party | party | approved; every line re-voiced |
| 29 | Rocco | secret, party, party | party | approved; every line re-voiced |
| 30 | Nugget | secret, party, party | party | approved; every line re-voiced |
| 31 | Clover | party all through | party | approved; every line re-voiced |
| 32 | Sprocket | classroom all through | classroom | approved; every line re-voiced |
| 33 | Nugget | party all through | party | approved; every line re-voiced |
| 34 | Rocco | classroom all through | classroom | approved; every line re-voiced |
| 35 | Clover | secret all through | secret | approved; every line re-voiced |
| 36 | Sprocket | classroom, party, party | party | approved; every line re-voiced |
| 37 | Rocco | party all through | party | approved; every line re-voiced |
| 38 | Clover | secret, party, classroom | classroom | approved; every line re-voiced |
| 39 | Nugget | secret, party, party | party | approved; every line re-voiced |
| 40 | Sprocket | classroom, secret, classroom | classroom | approved; every line re-voiced |
| 41 | Nugget | classroom (pouty), secret, secret | secret | approved; every line re-voiced |
| 42 | Rocco | classroom all through | classroom | approved; every line re-voiced |
| 43 | Sprocket | classroom, party, party | party | approved; every line re-voiced |
| 44 | Clover | secret, party, classroom | classroom | approved; every line re-voiced |
| 45 | Nugget | secret, party, party | party | approved; every line re-voiced |
| 46 | Sprocket | party all through | party | approved; every line re-voiced |
| 47 | Rocco | party all through | party | every line re-voiced |
| 48 | Clover | secret, party, classroom | classroom | every line re-voiced |
| 49 | Nugget | party all through | party | every line re-voiced |
| 50 | Sprocket | classroom all through | classroom | every line re-voiced |
| 51 | Nugget | classroom, party, party | party | every line re-voiced |
| 52 | Clover | secret, party, classroom | classroom | every line re-voiced |
| 53 | Rocco | party, secret, party | party | every line re-voiced |
| 54 | Clover | secret all through | secret | every line re-voiced |
| 55 | Sprocket | classroom, party, classroom | classroom | every line re-voiced |
| 56 | Nugget | classroom (pouty), secret, secret | secret | every line re-voiced |
| 57 | Rocco | classroom, party, classroom | classroom | every line re-voiced |
| 58 | Clover | secret all through | secret | every line re-voiced |
| 59 | Nugget | party all through | party | every line re-voiced |
| 60 | Sprocket | classroom all through | classroom | every line re-voiced |
| 61 | Rocco | party all through | party | every line re-voiced |
| 62 | Nugget | party, party, classroom | classroom | every line re-voiced |
| 63 | Sprocket | secret, party, party | party | every line re-voiced |
| 64 | Clover | secret all through | secret | every line re-voiced |
| 65 | Rocco | classroom, party, party | party | every line re-voiced |
| 66 | Sprocket | classroom, party, classroom | classroom | every line re-voiced |
| 67 | Nugget | classroom, party, classroom | classroom | test, awaiting approval; every line re-voiced |
| 68 | Sprocket | classroom, party, party | party | test, awaiting approval; every line re-voiced |
| 69 | Clover | secret, secret, classroom | classroom | test, awaiting approval; every line re-voiced; user asked for a classroom outro |
| 70 | Rocco | party all through | party | test, awaiting approval; every line re-voiced |
| 71 | Nugget | secret, party, party | party | test, awaiting approval; every line re-voiced |
| 72 | Clover | secret, classroom, classroom | classroom | test, awaiting approval; every line re-voiced |
| 73 | Sprocket | party all through | party | test, awaiting approval; every line re-voiced |
| 74 | Clover | classroom all through | classroom | test, awaiting approval; every line re-voiced |
| 75 | Rocco | party, classroom, classroom | classroom | test, awaiting approval; every line re-voiced |
| 76 | Nugget | secret, secret, classroom | classroom | test, awaiting approval; every line re-voiced; user asked for a classroom outro |

**Targets to match:** `audio/tones/tone_<character>_<mood>.mp3`, three typical main
lines each. They are references: match the feeling, never reuse the lines or copy
the exact melody.

## 1. In the main prompt: add the tone block and the character line

**Mixed tones:** open with "At first the clip feels like…" instead of "The whole
clip…", write "from the first word to the last" as "until <the turn>", put
each line's tone on that line, and describe the turn as an action ("she gasps, then
in a bright, cheering voice says…"). Leave out negatives that forbid the other tone.

The mood block goes before the timed segments, and again in a few words on each
line ("says in the same hushed, playful voice").

- **party:** "The whole clip has the energy of a party. <NAME> speaks in a bright,
  excited, cheering voice from the first word to the last, with a big open smile,
  raised brows and quick, bouncy gestures. Loud and happy, never screaming."
- **classroom:** "The whole clip feels like a friendly classroom. <NAME> speaks in a
  warm, clear, steady teaching voice from the first word to the last, every word
  easy to copy, with a gentle smile and one calm, open gesture per line. Never
  shouting, never flat."
- **secret:** "The whole clip feels like sharing a secret. <NAME> speaks in a hushed,
  playful, close voice from the first word to the last, with wide eyes, a small
  smile and small, slow gestures. Quiet but every word clear. Never loud, never
  sad or scared."

| | party | classroom | secret |
|---|---|---|---|
| **Rocco** | big proud foreman cheering his crew | warm foreman showing the crew how | big voice trying to be small |
| **Clover** | delighted and sing-songy, not shouty | patient and gentle | soft and cosy, not sleepy |
| **Sprocket** | chatty inventor whose machine just worked | busy but clear, one step at a time | whispering about a new invention |
| **Nugget** | tiny and bursting with pride | small and careful, showing what he learned | breathy and giggly |

Negative prompt: party "whispering, flat voice"; classroom "shouting, whispering";
secret "shouting, cheering, loud voice".

One tone does not mean one note. Lines can still build toward the outro.

## 2. Before paying for the tail: the tone check (free)

1. Join the re-voiced main lines to the chosen outro and send that to the user with
   the matching tone sample (both samples if it's mixed). They approve the whole
   run, including the change, not the main voice alone.
2. Compare pitch and loudness with the sample. A clear mismatch is a warning; the
   user's ear decides.

## 3. If the picture is right but the tone is wrong: re-voice, don't re-roll

Record the same lines with `eleven_v4` using the mood's tags (under $0.02 a line),
then fit each to its own mouth span (`atempo` 0.85-1.15, first word on the mouth
onset). A new main clip is $0.64 list, so only re-roll if the face or gestures
also show the wrong mood.

Generate all the lines of one tone in one go with `[pause]` between them, so the
tone stays even (mixed tones: one go per tone), then cut and place each phrase
separately. Measure the placed file against the old take: FFmpeg's `amix` with `adelay` landed everything 0.32s early (Short 23).

**Whispers:** `eleven_v4` whispers come out almost all breath and about 8 dB under the
party lines. Raise them until they sit 3-5 dB under the cheers (Short 24: +8 dB), and set
`"keep_dynamics": true` in the spec, or the mix lifts them to the level of the cheers.

| Mood | `eleven_v4` tags |
|---|---|
| party | `[excited] [cheering]`, the key word in CAPITALS |
| classroom | `[warmly] [clearly, like a teacher]` |
| secret | `[hushed, sharing a secret] [playful]`, full stops, no exclamation marks |
