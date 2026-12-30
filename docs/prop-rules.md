# Fix-It Farm — PROP RULES

> **Channel:** DoodlePop Kids · **Show:** Fix-It Farm
> Companion to **Character Bible v3**

---

## THE PRINCIPLE

**A prop that's always there stops being a prop.** It becomes costume — like a
hat — and the audience stops seeing it. Sprocket holding a wrench in every
single shot means picking up the wrench can never be a moment.

Props should appear **when they're used** and be absent otherwise, so that
reaching for one is a visible beat a child notices.

This already caused a real problem: in Short 10, Clover reclaims a carrot as
the punchline while visibly *already having one* in her pocket. The joke
survived, but only just.

---

## REFERENCE VARIANTS

| Character | With prop | Without prop |
|---|---|---|
| **Sprocket** | `sprocket_ref.png` — silver wrench in raised hoof | `sprocket_noprop_ref.png` |
| **Clover** | `clover_ref.png` — carrot in overalls pocket, trowel in paw | `clover_noprop_ref.png` |
| **Rocco** | *(no prop — the straw hat is costume, always worn)* | — |
| **Nugget** | *(no prop — see the two-form rule instead)* | — |

**The tool belt is not a prop.** Sprocket's belt, with its red screwdriver and
blue-handled tool, is permanent costume and stays in every shot.

**Each tool is in one place at a time** (the user's rule, 2026-12-29). Sprocket may
use any of his tools, belt tools included. What matters is where the tool is:

| Where the tool is | So it is NOT |
|---|---|
| in his hoof | in his belt, on the ground or on the bench |
| in his belt | in his hoof or anywhere else |
| on the ground, bench or anywhere else | in his hoof or in his belt |

This replaces the older "he never uses a belt tool" rule, which was stricter than
the user meant. The problem was two red screwdrivers at once (the shelved "Rattly
Tractor"), not the tool use.

**How to get it from Veo**, which likes to refill a pouch:

- **Safest:** the start still already has the tool in his hoof and that tool's
  place in the pouch EMPTY. Prompt: "the red screwdriver is in his hoof; its place
  in the belt pouch is empty the whole time; there is only ONE red screwdriver".
- **Taking a tool out or putting it back on screen** is allowed, but riskier: use a
  start frame and an end frame that each show the right pouch, and step through
  the change frame by frame. If the pouch refills, paint it out or redo it.
- **Tools he isn't using** stay in the belt. Prompt: "the other tools stay in his
  belt". Negative: `second screwdriver, second wrench, duplicate tool`.

Same for Rocco's straw hat and Clover's green overalls — costume, always
present.

---

## WHEN TO USE WHICH

### Use the **prop-free** version

- Greeting, sign-off, or talking straight to camera
- Walking, reacting, watching, listening
- Standing in a group or establishing shot
- **About to pick the prop up** — so the pickup is visible
- Holding something *else* (a carrot, a box, a bucket)
- Any shot where the prop would just be dangling unused

### Use the **prop** version

- Actively using it — turning, tightening, digging, watering
- The prop is the subject: "what does this do?"
- Mid-task with hands on the object
- The prop is the punchline

---

## THE ENGAGEMENT LINK

This ties directly to the **Scenery & Engagement Standard**. A prop should
support the engagement, not float beside it:

- Sprocket **fixing the tractor** → wrench version, and the wrench is **on the
  bolt**, not held up in the air
- Sprocket **explaining a rule** → prop-free, hooves raised, nothing in them
- Clover **planting** → trowel in the soil, not waved about
- Clover **naming colours** → prop-free, a free paw to point with

**The test:** if the prop isn't touching anything or being demonstrated, it
shouldn't be in the shot.

---

## PROMPT LANGUAGE

**With prop** — say what it's doing, not just that it exists:
> "…fits the silver wrench onto the bolt and gives it one firm turn"

**Prop-free** — say the hands are empty, or the generator will add something:
> "…both hooves empty and open, holding nothing"

Add to the negative prompt for prop-free shots:
> `holding a wrench, holding a tool, holding a carrot, object in hand`

---

## THE SHORTS THIS AFFECTS

| Short | Currently | Should be |
|---|---|---|
| 4 — Sprocket intro | wrench held up, unused | wrench **on the engine** |
| 6 — Mystery Tool | wrench held up | correct — the tool **is** the subject |
| 13 — Colour Garden | Clover has pocket carrot while naming colours | prop-free; she needs a free paw to point |
| 14 — Before You Fix It | wrench held, then used at the end | correct |
| 10 — Doesn't Belong | Clover takes a carrot while having one | prop-free, so the taken carrot is her only one |

Not urgent, but Short 10 and 13 are the two where the prop actively works
against the scene.
