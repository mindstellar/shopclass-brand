"""Checks for the icon pack, run by build_icons.py before it writes anything.

The build stops when an icon:
- paints a part in two-tone that the one-colour version drops (a detail that vanishes in mono),
- uses a colour outside its tone (coral only on the icons allowed to carry it),
- has a sign with no teal, or a line icon with no teal part (plain controls excepted),
- puts ink outside the live area: 1/16 of the grid in from each edge (3 on 48, 1.5 on 24),
  or 4 on a 168 x 128 spot.
  Halos do not count; they only cut a gap.
"""
import math
import re
TOK = re.compile(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?')


def _arc(x1, y1, rx, ry, phi, fa, fs, x2, y2):
    """Points along an SVG arc (endpoint form)."""
    if rx == 0 or ry == 0:
        return [(x2, y2)]
    rx, ry = abs(rx), abs(ry)
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    xp, yp = c * dx + s * dy, -s * dx + c * dy
    lam = xp * xp / (rx * rx) + yp * yp / (ry * ry)
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * yp * yp - ry * ry * xp * xp
    den = rx * rx * yp * yp + ry * ry * xp * xp
    k = math.sqrt(max(0, num / den)) if den else 0
    if fa == fs:
        k = -k
    cxp, cyp = k * rx * yp / ry, -k * ry * xp / rx
    cx = c * cxp - s * cyp + (x1 + x2) / 2
    cy = s * cxp + c * cyp + (y1 + y2) / 2
    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a
    t1 = ang(1, 0, (xp - cxp) / rx, (yp - cyp) / ry)
    dt = ang((xp - cxp) / rx, (yp - cyp) / ry, (-xp - cxp) / rx, (-yp - cyp) / ry)
    if not fs and dt > 0:
        dt -= 2 * math.pi
    elif fs and dt < 0:
        dt += 2 * math.pi
    pts = []
    for i in range(1, 33):
        t = t1 + dt * i / 32
        pts.append((cx + rx * math.cos(t) * c - ry * math.sin(t) * s,
                    cy + rx * math.cos(t) * s + ry * math.sin(t) * c))
    return pts


def path_points(d):
    toks = TOK.findall(d)
    pts, i, cmd = [], 0, None
    x = y = sx = sy = 0.0
    lc = None  # last control point for S/T
    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            cmd = toks[i]; i += 1
            if cmd in 'Zz':
                x, y = sx, sy; pts.append((x, y)); lc = None
                continue
        rel = cmd.islower()
        C = cmd.upper()
        ox, oy = (x, y) if rel else (0, 0)
        if C == 'M':
            x, y = ox + num(), oy + num(); sx, sy = x, y; pts.append((x, y))
            cmd = 'l' if rel else 'L'; lc = None
        elif C == 'L':
            x, y = ox + num(), oy + num(); pts.append((x, y)); lc = None
        elif C == 'H':
            x = (x if rel else 0) + num(); pts.append((x, y)); lc = None
        elif C == 'V':
            y = (y if rel else 0) + num(); pts.append((x, y)); lc = None
        elif C in 'CSQT':
            if C == 'C':
                c1 = (ox + num(), oy + num()); c2 = (ox + num(), oy + num())
            elif C == 'S':
                c1 = (2 * x - lc[0], 2 * y - lc[1]) if lc else (x, y); c2 = (ox + num(), oy + num())
            elif C == 'Q':
                q = (ox + num(), oy + num()); c1 = c2 = q
            else:
                q = (2 * x - lc[0], 2 * y - lc[1]) if lc else (x, y); c1 = c2 = q
            e = (ox + num(), oy + num())
            for k in range(1, 17):
                t = k / 16
                if C in 'QT':
                    px = (1 - t) ** 2 * x + 2 * (1 - t) * t * c1[0] + t * t * e[0]
                    py = (1 - t) ** 2 * y + 2 * (1 - t) * t * c1[1] + t * t * e[1]
                else:
                    px = (1 - t) ** 3 * x + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t * t * c2[0] + t ** 3 * e[0]
                    py = (1 - t) ** 3 * y + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t * t * c2[1] + t ** 3 * e[1]
                pts.append((px, py))
            lc = c2 if C in 'CS' else c1
            x, y = e
        elif C == 'A':
            rx, ry, phi = num(), num(), num()
            # Arc flags may be written packed ("01" or "1-5.3"); split them off one digit at a time.
            flags = []
            while len(flags) < 2:
                tok = toks[i]
                flags.append(int(tok[0]))
                if len(tok) > 1:
                    toks[i] = tok[1:]
                else:
                    i += 1
            fa, fs = flags
            e = (ox + num(), oy + num())
            pts += _arc(x, y, rx, ry, phi, int(fa), int(fs), *e)
            x, y = e; lc = None
        else:
            raise ValueError(f'path command {cmd}')
    return pts


SHAPE = re.compile(r'<(path|circle|ellipse|rect)\b([^>]*?)/?>')
ATTR = re.compile(r'([\w-]+)="([^"]*)"')


def parts(svg_text):
    """Each drawn part with its painted fill and stroke, read from a built single-file SVG."""
    root = dict(ATTR.findall(re.search(r'<svg\b([^>]*)>', svg_text).group(1)))
    out = []
    for tag, attrs in SHAPE.findall(svg_text):
        a = dict(ATTR.findall(attrs))
        fill = a.get('fill', root['fill'])
        stroke = a.get('stroke', root['stroke'])
        width = float(a.get('stroke-width', root['stroke-width']))
        out.append((tag, a, fill, stroke, width))
    return out


def shape_points(tag, a):
    f = lambda k: float(a[k])
    if tag == 'path':
        return path_points(a['d'])
    if tag == 'circle':
        return [(f('cx') - f('r'), f('cy') - f('r')), (f('cx') + f('r'), f('cy') + f('r'))]
    if tag == 'ellipse':
        return [(f('cx') - f('rx'), f('cy') - f('ry')), (f('cx') + f('rx'), f('cy') + f('ry'))]
    return [(f('x'), f('y')), (f('x') + f('width'), f('y') + f('height'))]


def ink_box(svg_text, halos):
    xs, ys = [], []
    for (tag, a, fill, stroke, width), halo in zip(parts(svg_text), halos):
        if halo or (fill == 'none' and stroke == 'none'):
            continue
        pad = width / 2 if stroke != 'none' else 0
        for x, y in shape_points(tag, a):
            xs += [x - pad, x + pad]
            ys += [y - pad, y + pad]
    return min(xs), min(ys), max(xs), max(ys)


def check(name, family, size, markup, duo_svg, mono_svg, allowed, need_accent):
    """Return a list of problems for one icon (empty when it passes)."""
    bad = []
    halos = ['{h}' in attrs for _, attrs in SHAPE.findall(markup)]
    duo, mono = parts(duo_svg), parts(mono_svg)
    assert len(duo) == len(mono) == len(halos), name
    for (tag, a, fill, stroke, width), (_, _, mfill, mstroke, _), halo in zip(duo, mono, halos):
        if halo:
            continue
        for c in (fill, stroke):
            if c != 'none' and c not in allowed:
                bad.append(f'colour {c} not allowed')
        if (fill != 'none' or stroke != 'none') and mfill == 'none' and mstroke == 'none':
            bad.append(f'{tag} drawn in two-tone is gone in mono')
    for tag, a, fill, stroke, width in mono:
        for c in (fill, stroke):
            if c not in ('none', 'currentColor'):
                bad.append(f'mono colour {c}')
    if need_accent and not any(TEAL in (f, s) for _, _, f, s, _ in duo):
        bad.append('no teal part')
    w, h = size if isinstance(size, tuple) else (size, size)
    pad = min(w, h) / (32 if isinstance(size, tuple) else 16)  # spots are drawings, with a thinner margin
    x0, y0, x1, y1 = ink_box(duo_svg, halos)
    if min(x0, y0) < pad - 0.01 or x1 > w - pad + 0.01 or y1 > h - pad + 0.01:
        bad.append(f'ink {x0:.1f},{y0:.1f} to {x1:.1f},{y1:.1f} is outside {pad:g}..{w - pad:g},{h - pad:g}')
    return [f'{family}-{name}: {b}' for b in dict.fromkeys(bad)]


TEAL = '#12A6A0'
