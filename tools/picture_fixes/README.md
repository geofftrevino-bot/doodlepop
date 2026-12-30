# Local picture fixes (free, no credits)

**Use `tools/lock_background.py` first** (from Short 57 on). It replaces the sail freeze, the sail
shadow, and both outro colour scripts below; the rest are for what it can't do.

The scripts used on Shorts 47-56, kept as worked examples. They hold numbers for those
Shorts (positions, frame numbers), so copy and adjust them; they don't run as they are.
They need numpy and OpenCV.

- `wz.py` (uses `wm.py`): keeps the standard windmill's sails still while the character moves in front
- `bow.py`: draws a rainbow that grows across the sky, behind the character
- `seeds_and_wrench.py`: redraws small things flying over the windmill; paints out a stray tool
- `hat_in_front.py`: keeps Rocco's whole straw hat in front of the stilled windmill (47)
- `sail_shadow.py`: removes the sails' moving shadow from the tower and door (55)
- `rainbow_outro.py`: puts the rainbow back behind the stilled windmill in the outro (48)
- `match_outro_colours.py`: matches an outro's colours to the main clip's last frame (all ten)
- `match_outro_background.py`: second pass, matches straw, hay and grass area by area (all ten)
- `mixed_speed_retime.py`: slows only the still moments, fills dark edge lines, eases the head into the outro pose (51)
- `smooth_retime.py`: slows or speeds a clip with true in-between frames, so nothing jitters
