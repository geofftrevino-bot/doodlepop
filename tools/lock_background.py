#!/usr/bin/env python3
"""Hold ONE background still through a Short's main clip and outro (free, local).

  lock_background.py lock MAIN TAIL --out DIR [--windmill X,Y,R] [--keep X0,Y0,X1,Y1 ...]
                          [--scenery X0,Y0,X1,Y1 ...] [--preview]
  lock_background.py check MAIN TAIL [--cut N] [--sheet IMG]

`lock` takes the raw Veo clips, before any re-timing, and writes DIR/main_locked.mp4,
DIR/tail_locked.mp4 (picture only) and DIR/lock_sheet.png. The main clip is cut at the frame the
outro starts from. The background of the main clip's first
frame is used for every frame of both clips; only the characters, their moving props and a thin
rim round them come from Veo. The outro's colours are matched to the main clip first.
  --windmill  hub and sail length in 1080x1920 pixels: turning sails are recognised and stilled
  --clear-frames  A,B: main frames in which the character stands clear of the windmill; the sky behind
              him is taken from those (use it when bits of an ear or a hat are left beside the sails)
  --keep      a box in which every change is part of the story (a lamp, a second character, a
              prop). Without it, only what touches the lead character is kept, and anything
              else that moves is listed and stilled.
  --scenery   a box showing only hay, grass or the like that has the character's own colours
              (hay behind Nugget), so it isn't taken for part of him
`check` compares the join area by area, and looks for edge lines, stalled frames and jumps.
It exits 1 when something needs a look. Needs numpy and OpenCV (set FARM_PYLIB to their folder).
"""
import argparse, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
if os.environ.get("FARM_PYLIB"): sys.path.insert(0, os.path.abspath(os.environ["FARM_PYLIB"]))
import cv2
import numpy as np

cv2.setNumThreads(3)
W, H = 1080, 1920
BT = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
EXACT = ":flags=bicubic+accurate_rnd+full_chroma_int"   # without this every save comes out about 2 levels darker
ell = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
half = lambda f: cv2.resize(f, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
blur = lambda f, s: cv2.GaussianBlur(f, (0, 0), s)


def read(path, W=W, H=H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}:in_color_matrix=bt709" + EXACT,
                          "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def writer(path):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                             "-r", "24", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv" + EXACT, "-c:v", "libx264",
                             "-crf", "12", "-preset", "veryfast", "-threads", "4", "-pix_fmt", "yuv420p", *BT, path],
                            stdin=subprocess.PIPE)


def terms(x):
    b, g, r = (x.reshape(-1, 3).astype(np.float32) / 255).T
    return np.stack([np.ones_like(b), b, g, r, b * b, g * g, r * r, b * g, g * r, b * r], 1)


def colour_map(src, dst):
    """Smooth colour change that turns the outro's first frame into the main clip's matching frame."""
    # Fitted on softened pictures, with dark, middle and bright tones counting alike: on the sharp
    # pictures Veo's redrawn texture bent the fit and lifted black pupils to brown (Shorts 67-76).
    s = slice(2, None, 4)
    a, y = (blur(q.astype(np.float32), 3)[s, s].reshape(-1, 3) for q in (src, dst))
    A = terms(a)
    same = np.zeros((10, 3), np.float32)
    same[1, 0] = same[2, 1] = same[3, 2] = 255        # "change nothing", which the fit starts from
    tone = np.minimum(a.max(1) // 32, 7).astype(int)
    w, ok = same, np.abs(a - y).max(1) < 25
    for _ in range(3):
        k = 1 / np.bincount(tone[ok], minlength=8).clip(ok.sum() * .03)[tone]
        k = np.sqrt(k / k[ok].mean())[ok, None]
        G = A[ok] * k
        w = same + np.linalg.solve(G.T @ G + 1e-4 * ok.sum() * np.eye(10), G.T @ ((y[ok] - A[ok] @ same) * k))
        ok = np.abs(A @ w - y).max(1) < 12
    return w.astype(np.float32)


def recolour(f, w):
    return np.concatenate([terms(q) @ w for q in np.array_split(f, 16)]).reshape(f.shape)


class Windmill:
    """Explains any angle of the turning sails, so only what is in front of them counts as change."""
    def __init__(s, P, frames, x, y, r):
        s.c, s.r = (x / 2, y / 2), r / 2
        m = int(s.r + 10)
        s.b = (slice(max(0, int(y / 2) - m), int(y / 2) + m), slice(max(0, int(x / 2) - m), int(x / 2) + m))
        s.c = (x / 2 - s.b[1].start, y / 2 - s.b[0].start)
        s.P = P[s.b]
        s.C = np.median(np.stack([f[s.b] for f in frames]), 0).astype(np.float32)
        h, w = s.P.shape[:2]
        yy, xx = np.mgrid[:h, :w]
        s.disc = np.hypot(xx - s.c[0], yy - s.c[1]) < s.r + 5
        A = ((np.abs(s.P - s.C).max(2) > 26) & s.disc).astype(np.float32)
        A = cv2.morphologyEx(A, cv2.MORPH_CLOSE, np.ones((3, 3)))
        turn = [cv2.warpAffine(A, cv2.getRotationMatrix2D(s.c, a, 1), (w, h)) > .5 for a in (90, 180, 270)]
        s.A = A * (np.sum(turn, 0) >= 2)            # four equal sails: drops clouds and the character
        s.skin = None
        s.views = [s.view(a) for a in range(0, 90, 2)]

    def view(s, a):
        M = cv2.getRotationMatrix2D(s.c, -a, 1)
        size = s.A.shape[::-1]
        q = cv2.warpAffine(s.A, M, size)[..., None]
        return s.C * (1 - q) + cv2.warpAffine(s.P, M, size, borderMode=cv2.BORDER_REPLICATE) * q

    def unexplained(s, f):
        f = f[s.b]
        err = lambda v: np.minimum(np.abs(f - v).max(2), 60)[s.disc].mean()
        k = 2 * min(range(45), key=lambda i: err(s.views[i]))
        turn = min((k + d for d in (-1, -.5, 0, .5, 1)), key=lambda t: err(s.view(t)))
        v = s.view(turn)
        near = lambda q: np.maximum(cv2.erode(q, ell(7)) - f, f - cv2.dilate(q, ell(7))).max(2)  # 3px slack
        if s.skin is not None:                      # his colours are known: he is in front of the windmill
            d, own = np.abs(f - s.P).max(2), blur(s.skin[bins(f)], 1.5)
            sure = (((d > 24) & (own > .5)) | (own > .8)).astype(np.uint8)
            sure = cv2.morphologyEx(sure, cv2.MORPH_OPEN, ell(5))
            E = np.where(sure > 0, 99., 0.).astype(np.float32)
            M = cv2.getRotationMatrix2D(s.c, -turn, 1)
            sail = cv2.dilate(cv2.warpAffine(s.A, M, s.A.shape[::-1]), ell(7)) > .3
            return np.where(sail & (own < .8), np.minimum(E, near(v)), E)   # clearly his: keep him whole
        E = np.minimum.reduce([near(v), np.abs(f - s.P).max(2), np.abs(f - s.C).max(2)])
        return E

    def learn(s, P, first):
        """What the character's colours are, against the windmill's and the sky's."""
        def hist(px):
            h = np.zeros((32, 32, 32), np.float32); np.add.at(h, bins(px), 1)
            for ax in range(3): h = (np.roll(h, 1, ax) + 2 * h + np.roll(h, -1, ax)) / 4
            return h / max(1, h.sum())
        him = first.copy(); him[s.b][s.disc] = 0        # learn him outside the windmill only
        own = hist(P[him > 0])
        yy, xx = np.nonzero(s.disc)
        rest = hist(s.P[yy, xx])
        s.skin = own / (own + rest + 1e-6)


def bins(f):
    q = np.clip(f, 0, 255).astype(np.uint8) >> 3
    return q[..., 0], q[..., 1], q[..., 2]


def outline(P, core, box, seen, sets):
    """The characters in the first frame: whatever, in the area where things move, has colours and
    roughness seen on the moving parts but not in the rest of the picture. So hay, grass and fence
    are not taken for them. seen: (frame, moved pixels) pairs from the main clip."""
    n, parts = cv2.connectedComponents(core)
    area = np.maximum(core, box)
    for i in range(1, n):                           # still parts of a body lie between its moving parts
        cv2.fillConvexPoly(area, cv2.convexHull(np.argwhere(parts == i)[:, ::-1].astype(np.int32)), 1)
    area = cv2.dilate(area, ell(9))

    def keys(f):
        L = f.mean(2)
        rough = np.sqrt(np.maximum(blur(L * L, 3) - blur(L, 3) ** 2, 0))
        q = np.clip(blur(f, 1), 0, 255).astype(np.uint8) >> 4
        return q[..., 0], q[..., 1], q[..., 2], np.digitize(rough, (4, 8, 14, 22))

    def hist(pairs):
        h = np.zeros((16, 16, 16, 5), np.float32)
        for k, m in pairs: np.add.at(h, tuple(c[m] for c in k), 1)
        for ax in range(4):
            pad = np.pad(h, [(1, 1) if x == ax else (0, 0) for x in range(4)])
            h = (np.take(pad, range(0, h.shape[ax]), ax) + 2 * h + np.take(pad, range(2, h.shape[ax] + 2), ax)) / 4
        return h / max(1, h.sum())
    k = keys(P)
    own, rest = hist([(keys(f), (m > 0) & (area > 0)) for f, m in seen]), hist([(k, area == 0)])
    for m in sets: rest = np.maximum(rest, hist([(k, m > 0)]))
    odds = np.log((own[k] + 2e-6) / (rest[k] + 2e-6))
    m = ((blur(np.clip(odds, -3, 3), 4) > .7) & (area > 0)).astype(np.uint8)
    m = cv2.copyMakeBorder(cv2.morphologyEx(m, cv2.MORPH_OPEN, ell(15)), 40, 40, 40, 40, cv2.BORDER_CONSTANT)
    m = fill(cv2.morphologyEx(m, cv2.MORPH_CLOSE, ell(41))[40:-40, 40:-40], 1e9)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    for i in range(1, n):
        if st[i, 4] < .25 * st[1:, 4].max() and not box[lab == i].any(): m[lab == i] = 0
    return m


def fill(m, most=6000):
    p = cv2.copyMakeBorder(m, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    n, lab, st, _ = cv2.connectedComponentsWithStats(1 - p)
    for i in range(1, n):
        if lab[0, 0] != i and st[i, 4] < most: p[lab == i] = 1
    return p[1:-1, 1:-1]


def boxes(shape, bs):
    m = np.zeros(shape, np.uint8)
    for x0, y0, x1, y1 in bs: m[y0 // 2:y1 // 2, x0 // 2:x1 // 2] = 1
    return m


def masks(S, P, mill, keep, n_main, scenery=(), clean=False):
    """Per-frame outline of everything that belongs to the story, at half size."""
    P1, P4 = blur(P, 1), blur(P, 4)

    def changed(f):
        E = np.abs(blur(f, 1) - P1).max(2)
        E[np.abs(blur(f, 4) - P4).max(2) < 10] = 0       # redrawn texture (straw, grass), same colour
        E[:, :6], E[:, -6:] = E[:, 6:7], E[:, -7:-6]     # Veo's dark side lines are not part of the story
        if mill: E[mill.b] = np.where(mill.disc, mill.unexplained(f), E[mill.b])
        return cv2.morphologyEx((E > 24).astype(np.uint8), cv2.MORPH_OPEN, ell(5))
    with ThreadPoolExecutor(6) as ex: raw = list(ex.map(changed, S))
    U = np.maximum.reduce(raw)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(U, cv2.MORPH_CLOSE, ell(15)))
    lead = lab == 1 + np.argmax(st[1:, 4])
    box = boxes(U.shape, keep)
    others = [[int(2 * v) for v in st[i, :4]] for i in range(1, n)
              if st[i, 4] > 250 and not lead[lab == i].any() and not box[lab == i].any()]
    # the first-frame outline comes from the main clip only: its background holds still
    zone = ((lead | (box > 0)) & (np.maximum.reduce(raw[:n_main]) > 0)).astype(np.uint8)
    # the characters as they stand in the first frame
    first = outline(P, fill(cv2.morphologyEx(zone, cv2.MORPH_CLOSE, ell(25))), box, list(zip(S[:n_main], raw))[4::8],
                    [boxes(U.shape, [b]) for b in scenery])
    if mill:                                          # second look, now that his colours are known
        mill.learn(P, first)
        q = (blur(mill.skin[bins(mill.P)], 2) > .5).astype(np.uint8)
        q = cv2.morphologyEx(q, cv2.MORPH_OPEN, ell(11))
        first[mill.b] = np.where(mill.disc, 0 if clean else q & first[mill.b], first[mill.b])
        with ThreadPoolExecutor(6) as ex: raw = list(ex.map(changed, S))
    out, prev = [], first
    for m in raw:
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        near = cv2.dilate(prev, ell(13))
        k = np.zeros_like(m)
        for i in range(1, n):
            q = lab == i
            if st[i, 4] > 20 and (near[q].mean() > .15 or box[q].any()): k[q] = 1
        prev = np.maximum(k, first)
        out.append(fill(cv2.morphologyEx(prev, cv2.MORPH_CLOSE, ell(11))))
    out = [np.maximum.reduce(out[max(0, i - 2):i + 3]) for i in range(len(out))]
    out = [cv2.dilate(m, ell(9)) for m in out]
    if mill and clean:                                # a thin rim there, or bits of turning sail show beside him
        for m, q in zip(out, raw):
            tight = cv2.dilate(fill(cv2.morphologyEx(q[mill.b], cv2.MORPH_CLOSE, ell(7))), ell(3))
            m[mill.b] = np.where(mill.disc, m[mill.b] & tight, m[mill.b])
    return out, first, others


def lock(a):
    size = (W // 2, H // 2) if a.preview else (W, H)
    with ThreadPoolExecutor(2) as ex: M, T = ex.map(lambda q: read(q, *size), (a.main, a.tail))
    small = lambda f: cv2.resize(f, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
    t0 = small(T[0])
    lo = len(M) // 3
    if a.join is None:
        F = [small(f) for f in M]
        weight = np.std(F[::4], 0).mean(2)              # look at what moves, not at the scenery or the sails
        if a.windmill:
            x, y, d = (v / 8 for v in a.windmill)
            yy, xx = np.mgrid[:240, :135]
            weight[np.hypot(xx - x, yy - y) < d + 2] = 0
        gaps = [(np.abs(f - t0).mean(2) * weight).sum() / weight.sum() for f in F[lo:]]
        j = lo + int(np.argmin(gaps))
        if min(gaps) > 12: print(f"WARNING: no main frame matches the outro's start (closest: {j}). Give --join.")
    else: j = a.join
    M = M[:j + 1]                          # Veo often dissolves to something else after the hold
    w = colour_map(T[0], M[j])
    # what is left of the colour change, area by area; places where the pose differs are left out
    D = half(M[j]).astype(np.float32) - np.clip(recolour(half(T[0]), w), 0, 255)
    same = cv2.erode((np.abs(blur(D, 3)).max(2) < 20).astype(np.float32), ell(9))
    D = blur(D * same[..., None], 8) / (blur(same, 8) + .05)[..., None]
    ease = lambda t: max(0., 1 - t / 24)
    PF = M[0].astype(np.float32)
    for q in (PF, PF[:, ::-1]):            # a dark line down the side of the first frame would stay for good
        edge = q.mean((0, 2))[:12]
        bad = int(np.sum(np.cumprod(edge[:8] < edge[9:].mean() - 8)))
        if bad: q[:, :bad + 2] = q[:, bad + 2:bad + 3]
    P = half(PF)
    S = [half(f).astype(np.float32) for f in M] + [None] * len(T)
    with ThreadPoolExecutor(6) as ex:
        S[len(M):] = ex.map(lambda f: np.clip(recolour(half(f), w), 0, 255) + D, T)
    mill = Windmill(P, S[:a.sail_frames], *a.windmill) if a.windmill else None
    ms, first, others = masks(S, P, mill, a.keep, len(M), a.scenery)
    if mill:                               # paint him out of the windmill picture, from frames where he has moved on
        k = size[1] // (H // 2)
        ys, xs = (slice(q.start * k, min(q.stop * k, m)) for q, m in zip(mill.b, size[::-1]))
        near = cv2.dilate(first[mill.b] * mill.disc.astype(np.uint8), ell(13)) & mill.disc
        big = lambda q: cv2.resize(q.astype(np.uint8), (xs.stop - xs.start, ys.stop - ys.start), interpolation=cv2.INTER_NEAREST) > 0
        stack = np.stack([f[ys, xs] for f in M[::4]]).astype(np.float32)
        for f, q in zip(S[:len(M):4], stack):
            g = f[mill.b]
            q[big(blur(mill.skin[bins(g)], 1.5) > .4)] = np.nan
        ok = big(near) & (np.sum(~np.isnan(stack[..., 0]), 0) >= 6)
        PF[ys, xs][ok] = np.nanmedian(stack[:, ok], 0)
        if a.clear_frames:                 # frames in which he stands away from the sails show what is behind him
            clear = np.stack([f[ys, xs] for f in M[a.clear_frames[0]:a.clear_frames[1]]])
            yy, xx = np.mgrid[:mill.disc.shape[0], :mill.disc.shape[1]]
            far = np.hypot(xx - mill.c[0], yy - mill.c[1])
            sky = (far > .7 * mill.r) & (far < mill.r + 10)                       # a little past the sails, or an outline stays
            pale = mill.P.min(2) > .72 * mill.P.max(2)                             # white: cloud or ear, never sail
            sky &= pale | (cv2.dilate((mill.A > 0).astype(np.uint8), ell(3)) == 0)  # the still sails themselves stay
            PF[ys, xs][big(sky | near)] = np.median(clear[:, big(sky | near)], 0)
        P = half(PF)
        ms, first, others = masks(S, P, Windmill(P, S[:a.sail_frames], *a.windmill), a.keep, len(M), a.scenery, clean=True)
    os.makedirs(a.out, exist_ok=True)
    thumbs = []
    DF = cv2.resize(D, size)
    T0 = recolour(T[0], w)
    join = M[j].astype(np.float32) - T0
    ex = ThreadPoolExecutor(6)

    def carried(t):
        """Recoloured outro frame; whatever hasn't moved since the join keeps the main clip's own texture."""
        q = blur(np.abs(T[t].astype(np.float32) - T[0]).max(2), 4)
        q = np.clip((9 - q) / 5, 0, 1)[..., None]
        return recolour(T[t], w) + DF * ease(t) * (1 - q) + join * q
    for name, F, off in (("main", M, 0), ("tail", T, len(M))):
        p = None if a.preview else writer(f"{a.out}/{name}_locked.mp4")

        def one(t):
            al = cv2.resize(blur(ms[off + t].astype(np.float32), 3), size)[..., None]
            f = F[t].astype(np.float32) if name == "main" else carried(t)
            return f, np.clip(PF + (f - PF) * al + .5, 0, 255).astype(np.uint8)
        hop = 6 if a.preview else 1
        steps = sorted({*range(0, len(F), hop), len(F) - 1})
        # a few frames at a time, so memory stays low
        done = (q for i in steps[::12] for q in ex.map(one, [k for k in steps if i <= k < i + 12 * hop]))
        for t, (f, o) in zip(steps, done):
            m = ms[off + t]
            if p: p.stdin.write(o.tobytes())
            if t % 12 == 0 or t == len(F) - 1:
                z = lambda q: cv2.resize(q, (360, 640) if a.preview else (180, 320), interpolation=cv2.INTER_AREA)
                q = z(np.clip(f, 0, 255).astype(np.uint8))
                e = z(m) > 0
                q[~e] //= 3
                thumbs.append(np.vstack([z(o), q]))
        if p: p.stdin.close(); p.wait()
    while len(thumbs) % 13: thumbs.append(np.zeros_like(thumbs[0]))
    cv2.imwrite(f"{a.out}/lock_sheet.png", np.vstack([np.hstack(thumbs[i:i + 13]) for i in range(0, len(thumbs), 13)]))
    print(json.dumps({"outro_starts_from_main_frame": j, "locked_area_percent": round(100 * (1 - float(np.mean(ms)))),
                      "stilled_elsewhere": others}))


def check(a):
    bad = []
    with ThreadPoolExecutor(2) as ex: M, T = ex.map(read, (a.main, a.tail))
    cut = len(M) - 1 if a.cut is None else a.cut
    A, B = (blur(half(f).astype(np.float32), 4) for f in (M[cut], T[0]))
    d = np.abs(A - B).max(2)
    cells = d[:, :].reshape(24, 40, 12, 45).mean((1, 3))
    hot = [(int(x) * 90, int(y) * 80, round(float(cells[y, x]), 1)) for y, x in zip(*np.where(cells > a.limit))]
    print(f"join: average {d.mean():.1f}, worst area {cells.max():.1f}, areas over {a.limit:g}: {len(hot)}")
    if hot: bad.append("join"); print("   at (x, y, jump):", sorted(hot, key=lambda h: -h[2])[:6])
    for name, F in (("main", M[:cut + 1]), ("outro", T)):
        q = np.stack([cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (135, 240), interpolation=cv2.INTER_AREA) for f in F]).astype(np.float32)
        v = np.abs(np.diff(q, axis=0)).mean((1, 2))
        med = np.array([np.median(v[max(0, i - 3):i + 4]) for i in range(len(v))])
        stall = [i + 1 for i in range(len(v)) if v[i] < .25 * med[i] and med[i] > .5]
        jump = [i + 1 for i in range(len(v)) if v[i] > 1.8 * med[i] and v[i] > 2.5]
        dark = []
        for f in F[::24]:
            g = f.astype(np.float32).mean(2)
            for side, s in (("left", g[:, :10]), ("right", g[:, ::-1][:, :10])):
                c = s.mean(0)
                if c[:2].min() < c[7:].mean() - 12: dark.append(side)
        print(f"{name}: stalled frames {stall}, sudden jumps {jump}, dark edges {sorted(set(dark))}")
        if stall or jump or dark: bad.append(name)
    if a.sheet:
        z = lambda f: cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA)
        cv2.imwrite(a.sheet, np.hstack([z(M[cut]), z(T[0]), z(np.clip(cv2.resize(d, (W, H)) * 12, 0, 255).astype(np.uint8)[..., None].repeat(3, 2))]))
    print("LOOK AT: " + ", ".join(bad) if bad else "OK")
    return 1 if bad else 0


if __name__ == "__main__":
    ints = lambda n: lambda s: (lambda v: v if len(v) == n else sys.exit(f"need {n} numbers: {s}"))([int(q) for q in s.split(",")])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lock"); p.add_argument("main"); p.add_argument("tail"); p.add_argument("--out", required=True)
    p.add_argument("--clear-frames", type=ints(2)); p.add_argument("--windmill", type=ints(3)); p.add_argument("--keep", type=ints(4), action="append", default=[])
    p.add_argument("--scenery", type=ints(4), action="append", default=[])
    p.add_argument("--join", type=int, help="main clip frame the outro starts from (found by itself if left out)")
    p.add_argument("--preview", action="store_true", help="half size, only the sheet, no videos")
    p.add_argument("--sail-frames", type=int, default=70, help="early frames used to see behind the sails")
    p = sub.add_parser("check"); p.add_argument("main"); p.add_argument("tail"); p.add_argument("--cut", type=int)
    p.add_argument("--limit", type=float, default=6); p.add_argument("--sheet")
    a = ap.parse_args()
    sys.exit(lock(a) if a.cmd == "lock" else check(a))
