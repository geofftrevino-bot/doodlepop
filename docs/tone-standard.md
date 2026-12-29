# Tone standard: one mood for the whole Short

Samples approved 2026-12-28. The Veo wording is untested until the next main clip.

**One mood per Short: party, classroom or secret.** The main lines and the outro
use the same one (`docs/outro-standard.md` says when to use each). Until now Veo
chose the main tone: Clover's main lines measured about 276 Hz in Short 20 and
333 Hz in Short 23, so a fixed outro could land after any tone.

**Targets to match:** `audio/tones/tone_<character>_<mood>.mp3`, three typical main
lines each. They are references, not lines to reuse in a Short.

## 1. In the main prompt: add the mood block and the character line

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

One mood does not mean one note. Lines can still build, and the outro is the peak.

## 2. Before paying for the tail: the tone check (free)

1. Join the re-voiced main lines to the chosen outro and send that to the user with
   the matching tone sample. They approve the pair, not the main voice alone.
2. Compare pitch and loudness with the sample. A clear mismatch is a warning; the
   user's ear decides.

## 3. If the picture is right but the tone is wrong: re-voice, don't re-roll

Record the same lines with `eleven_v4` using the mood's tags (under $0.02 a line),
then fit each to its own mouth span (`atempo` 0.85-1.15, first word on the mouth
onset). A new main clip is $0.64 list, so only re-roll if the face or gestures
also show the wrong mood.

Generate all the lines in one go with `[pause]` between them, so the tone stays
even, then cut and place each phrase separately. Measure the placed file against
the old take: FFmpeg's `amix` with `adelay` landed everything 0.32s early (Short 23).

| Mood | `eleven_v4` tags |
|---|---|
| party | `[excited] [cheering]`, the key word in CAPITALS |
| classroom | `[warmly] [clearly, like a teacher]` |
| secret | `[hushed, sharing a secret] [playful]`, full stops, no exclamation marks |
