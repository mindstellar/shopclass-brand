#!/usr/bin/env python3
"""Check every text and background pair of the colour roles, in light and in dark.

Reads tokens.css: the primitives and light roles in :root, the dark roles in
:root[data-theme="dark"], and the same dark roles in the prefers-color-scheme block
(the two dark blocks must match). Fails when a text pair is under 4.5:1, or a
large-text or UI pair under 3:1.

Run from the design-language folder:  python3 tools/contrast_check.py
"""
import re
from pathlib import Path

CSS = Path(__file__).resolve().parent.parent / 'tokens.css'

TEXT, UI = 4.5, 3.0
BACKS = ('--ground', '--surface', '--wash')
CODE_TEXT = ('text', 'keyword', 'string', 'number', 'function', 'type', 'variable',
             'comment', 'punct', 'added', 'removed')
CODE_BACKS = ('bg', 'mark-bg', 'added-bg', 'removed-bg')
# (text, background, minimum)
PAIRS = [(t, b, TEXT) for t in ('--ink', '--ink-soft', '--ink-read', '--accent-text') for b in BACKS] + [
    ('--on-dark', '--dark', TEXT),
    ('--on-dark-soft', '--dark', TEXT),
    ('--accent', '--dark', UI),           # teal marks, links' underline and icons on a dark band
    ('--on-accent', '--accent', TEXT),    # a teal button or chip
    ('--ground', '--ink', TEXT),          # an ink button or pill with ground text
    ('--focus', '--ground', UI),
    ('--focus', '--surface', UI),
] + [(f'--code-{fg}', f'--code-{bg}', TEXT) for fg in CODE_TEXT for bg in CODE_BACKS]


def block(css, selector):
    i = css.index(selector)
    start = css.index('{', i) + 1
    return css[start:css.index('\n}', start)] if selector == ':root {' else css[start:css.index('}', start)]


def props(text):
    return dict(re.findall(r'(--[\w-]+):\s*([^;]+);', re.sub(r'/\*.*?\*/', '', text, flags=re.S)))


def rgba(value, env):
    value = value.strip()
    m = re.fullmatch(r'var\((--[\w-]+)\)', value)
    if m:
        return rgba(env[m.group(1)], env)
    if re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        return tuple(int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)) + (1.0,)
    m = re.fullmatch(r'rgb\(\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*(?:/\s*([\d.]+))?\s*\)', value)
    if m:
        return tuple(float(m.group(i)) / 255 for i in (1, 2, 3)) + (float(m.group(4) or 1),)
    m = re.fullmatch(r'color-mix\(in srgb,\s*(.+?)\s+([\d.]+)%,\s*(.+?)\s*\)', value)
    if m:
        a, p, b = rgba(m.group(1), env), float(m.group(2)) / 100, rgba(m.group(3), env)
        return tuple(a[i] * p + b[i] * (1 - p) for i in range(4))
    raise ValueError(f'cannot read colour {value!r}')


def over(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3))


def lum(c):
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c[:3]]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(fg, bg):
    hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main():
    css = CSS.read_text()
    light = props(block(css, ':root {'))
    dark_attr = props(block(css, ':root[data-theme="dark"] {'))
    media = css[css.index('@media (prefers-color-scheme: dark)'):]
    dark_media = props(block(media, ':root:not([data-theme]) {'))
    problems = []
    if dark_attr != dark_media:
        problems.append('the [data-theme="dark"] block and the prefers-color-scheme block differ')
    missing = [r for r in ('--ground', '--surface', '--ink', '--ink-soft', '--ink-read', '--rule', '--accent',
                           '--accent-text', '--wash', '--dark', '--on-dark', '--on-dark-soft', '--signal',
                           '--focus', '--on-accent') if r not in dark_attr]
    if missing:
        problems.append(f'no dark value for {", ".join(missing)}')
    for mode, env in (('light', light.copy()), ('dark', {**light, **dark_attr})):
        # light-dark() follows the code box's colour scheme, which can differ from the page.
        for role in CODE_TEXT + CODE_BACKS:
            key = f'--code-{role}'
            value = re.fullmatch(r'light-dark\(([^,]+),\s*([^,]+)\)', light[key])
            if not value:
                raise ValueError(f'{key} needs a light and a dark colour')
            env[key] = value.group(1 if mode == 'light' else 2)
        print(f'{mode}:')
        for fg_name, bg_name, need in PAIRS:
            bg = rgba(env[bg_name], env)
            bg = over(bg, (1, 1, 1)) if bg[3] < 1 else bg[:3]
            fg = over(rgba(env[fg_name], env), bg)
            r = ratio(fg, bg)
            mark = 'ok  ' if r >= need else 'FAIL'
            print(f'  {mark} {fg_name:15} on {bg_name:10} {r:5.2f}:1 (needs {need})')
            if r < need:
                problems.append(f'{mode}: {fg_name} on {bg_name} is {r:.2f}:1, needs {need}:1')
    if problems:
        raise SystemExit('Contrast check failed:\n  ' + '\n  '.join(problems))
    print('contrast check: every pair passes in light and dark')


if __name__ == '__main__':
    main()
