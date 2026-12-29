#!/usr/bin/env python3
"""Build the ShopClass icon pack from one source.

Two families, both drawn on the brand mark's rule: the stroke is 1/12 of the grid
(the mark is 8 on a 96 grid), with round caps and joins.

- line: 24 grid, 2 stroke. For actions, navigation and small labels.
- sign: 48 grid, 4 stroke. For features, section marks and empty states.

Each icon ships in two tones:
- duo:  two colours. Line: navy lines, the key part in teal.
        Sign: navy outline, teal body, off-white details, coral only for "here", "new" or "alert".
- mono: one colour (currentColor), for text runs, buttons and single-colour print.

Markup tokens (two-tone / one colour):
  {o} outline          navy / text colour
  {t} accent line      teal / text colour
  {b} body fill        teal / none (its outline stays)
  {d} detail fill      off-white / none, for a part with its own outline
  {e} detail line      off-white / text colour, a line drawn on a body
  {s} detail dot       off-white / text colour, a solid part with no outline
  {n} small solid      navy / text colour
  {a} here mark        coral / none (outline stays); only icons in CORAL may use it
  {h} halo             off-white / none, cuts a gap where one part sits over another

So every part drawn in two-tone is still drawn in one colour: a body becomes its outline,
a detail on it becomes a line or a dot in the text colour. tools/icon_check.py proves it on
every build, with the colour set and the live area.

Run from the design-language folder:  python3 tools/build_icons.py
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import icon_check  # noqa: E402

NAVY, TEAL, OFF, CORAL = '#0F2742', '#12A6A0', '#F7F5F1', '#FF6B4A'
OUT = Path(__file__).resolve().parent.parent / 'icons'

# ---- line icons: 24 grid, stroke 2. {t} marks the accent part. ----------------------
LINE = {
    # move and act
    'arrow-right': '<path d="M5 12h14"/><path d="M13 6l6 6-6 6" stroke="{t}"/>',
    'arrow-left': '<path d="M19 12H5"/><path d="M11 6l-6 6 6 6" stroke="{t}"/>',
    'arrow-out': '<path d="M7 17 17 7"/><path d="M9 7h8v8" stroke="{t}"/>',
    'arrow-down': '<path d="M12 5v14"/><path d="M6 13l6 6 6-6" stroke="{t}"/>',
    'chevron-down': '<path d="m6 9 6 6 6-6"/>',
    'chevron-right': '<path d="m9 6 6 6-6 6"/>',
    'close': '<path d="M6 6l12 12M18 6 6 18"/>',
    'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'minus': '<path d="M5 12h14"/>',
    'check': '<path d="m5 12.5 4.5 4.5L19 7.5" stroke="{t}"/>',
    'download': '<path d="M4 15v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3"/><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5" stroke="{t}"/>',
    'upload': '<path d="M4 15v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3"/><path d="M12 15V4M7.5 8.5 12 4l4.5 4.5" stroke="{t}"/>',
    'expand': '<path d="M4 9V6a2 2 0 0 1 2-2h3M15 4h3a2 2 0 0 1 2 2v3M20 15v3a2 2 0 0 1-2 2h-3M9 20H6a2 2 0 0 1-2-2v-3"/>',
    'refresh': '<path d="M19.5 12a7.5 7.5 0 0 1-13.4 4.6M4.5 12a7.5 7.5 0 0 1 13.4-4.6"/><path d="M18 3.5v4.5h-4.5M6 20.5V16h4.5" stroke="{t}"/>',
    'edit': '<path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16z"/><path d="m13.5 6.5 4 4" stroke="{t}"/>',
    'trash': '<path d="M4 7h16M10 4h4M6 7l1 12a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2l1-12"/><path d="M10 11v6M14 11v6" stroke="{t}"/>',
    'copy': '<path d="M15 9V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h3"/><rect x="9" y="9" width="11" height="11" rx="2" stroke="{t}"/>',
    'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3.1-3.1a4 4 0 0 0-5.7-5.7L12 6.3"/><path d="M14 10a4 4 0 0 0-5.7 0l-3.1 3.1a4 4 0 0 0 5.7 5.7L12 17.7" stroke="{t}"/>',
    'share': '<circle cx="17.5" cy="5.5" r="2.5"/><circle cx="6.5" cy="12" r="2.5"/><circle cx="17.5" cy="18.5" r="2.5"/><path d="m8.7 10.7 6.6-3.9M8.7 13.3l6.6 3.9" stroke="{t}"/>',
    'logout': '<path d="M10 4H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h4"/><path d="M10 12h10M16 8l4 4-4 4" stroke="{t}"/>',
    'play': '<path d="M8 5.5v13L18.5 12z"/>',
    'pause': '<path d="M9 6v12M15 6v12"/>',
    # find and view
    'search': '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5" stroke="{t}"/>',
    'filter': '<path d="M4 7h16M10 17h4"/><path d="M7 12h10" stroke="{t}"/>',
    'sort': '<path d="M7 5v14M4 16l3 3 3-3"/><path d="M17 19V5M14 8l3-3 3 3" stroke="{t}"/>',
    'grid': '<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5" stroke="{t}"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>',
    'list': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6h.01M4.5 12h.01M4.5 18h.01" stroke="{t}" stroke-width="2.6"/>',
    'eye': '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8" stroke="{t}"/>',
    'image': '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><circle cx="9" cy="9.5" r="1.6" stroke="{t}"/><path d="m4 17 5-5 4 4 2.5-2.5 4.5 4.5" stroke="{t}"/>',
    'map': '<path d="M9 5 3.5 7v12L9 17l6 2 5.5-2V5L15 7z"/><path d="M9 5v12M15 7v12" stroke="{t}"/>',
    'pin': '<path d="M12 21s6.5-5.6 6.5-11a6.5 6.5 0 0 0-13 0c0 5.4 6.5 11 6.5 11z"/><circle cx="12" cy="10" r="2.3" stroke="{t}"/>',
    'globe': '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c-4.5 4.5-4.5 11.5 0 16M12 4c4.5 4.5 4.5 11.5 0 16" stroke="{t}"/>',
    # people and talk
    'user': '<path d="M5 20a7 7 0 0 1 14 0"/><circle cx="12" cy="8.5" r="3.5" stroke="{t}"/>',
    'users': '<path d="M3.5 19.5a5.5 5.5 0 0 1 11 0"/><circle cx="9" cy="9.5" r="3"/><path d="M15.5 6.5a3 3 0 0 1 0 6M17 14.8a5.5 5.5 0 0 1 3.5 4.7" stroke="{t}"/>',
    'chat': '<path d="M7.5 5h9A3.5 3.5 0 0 1 20 8.5v5a3.5 3.5 0 0 1-3.5 3.5H11l-4.5 3.5V17a3.5 3.5 0 0 1-2.5-3.4v-5.1A3.5 3.5 0 0 1 7.5 5z"/><path d="M9 11h.01M12 11h.01M15 11h.01" stroke="{t}" stroke-width="2.6"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6" stroke="{t}"/>',
    'bell': '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 21h4" stroke="{t}"/>',
    'phone': '<rect x="6.5" y="3" width="11" height="18" rx="2.5"/><path d="M11 17.5h2" stroke="{t}"/>',
    'heart': '<path d="M12 20s-8-4.6-8-10.2A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 8 2.5C20 15.4 12 20 12 20z"/>',
    'star': '<path d="m12 3.8 2.5 5.2 5.7.8-4.1 4 1 5.6L12 16.7l-5.1 2.7 1-5.6-4.1-4 5.7-.8z"/>',
    'flag': '<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5" stroke="{t}"/>',
    # shop
    'shop': '<path d="M5 13v6.5A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5V13M10 21v-4.5h4V21"/><path d="M3 9 5 4h14l2 5a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z" stroke="{t}"/>',
    'tag': '<path d="M12.6 4H19a1 1 0 0 1 1 1v6.4a1 1 0 0 1-.3.7l-8 8a1 1 0 0 1-1.4 0l-6.4-6.4a1 1 0 0 1 0-1.4l8-8a1 1 0 0 1 .7-.3z"/><circle cx="16" cy="8" r="1.2" stroke="{t}"/>',
    'cart': '<path d="M3 4h2.5l2.2 11h10l2-7.5H6.6"/><circle cx="9.5" cy="19.5" r="1.2" stroke="{t}"/><circle cx="16.5" cy="19.5" r="1.2" stroke="{t}"/>',
    'parcel': '<path d="M4 8.5 12 4l8 4.5v7L12 20l-8-4.5z"/><path d="M4 8.5 12 13l8-4.5M12 13v7" stroke="{t}"/>',
    'truck': '<path d="M3 6h11v10H3zM14 9.5h4l3 3.5v3h-7"/><circle cx="7" cy="17.5" r="1.8" stroke="{t}"/><circle cx="17" cy="17.5" r="1.8" stroke="{t}"/>',
    'card': '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h3" stroke="{t}"/>',
    'receipt': '<path d="M6 3.5h12v17l-2-1.3-2 1.3-2-1.3-2 1.3-2-1.3-2 1.3z"/><path d="M9 8.5h6M9 12h6" stroke="{t}"/>',
    'percent': '<path d="M18 6 6 18"/><circle cx="7.5" cy="7.5" r="2" stroke="{t}"/><circle cx="16.5" cy="16.5" r="2" stroke="{t}"/>',
    'return': '<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3" stroke="{t}"/>',
    # run the site
    'settings': '<circle cx="12" cy="12" r="3" stroke="{t}"/><path d="M19 12a7 7 0 0 0-.1-1.2l2-1.5-2-3.4-2.3.9a7 7 0 0 0-2.1-1.2L14 3h-4l-.5 2.6a7 7 0 0 0-2.1 1.2l-2.3-.9-2 3.4 2 1.5a7 7 0 0 0 0 2.4l-2 1.5 2 3.4 2.3-.9a7 7 0 0 0 2.1 1.2L10 21h4l.5-2.6a7 7 0 0 0 2.1-1.2l2.3.9 2-3.4-2-1.5A7 7 0 0 0 19 12z"/>',
    'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5" stroke="{t}"/>',
    'shield': '<path d="M12 3.5 19 6v5.5c0 4.6-3 7.9-7 9-4-1.1-7-4.4-7-9V6z"/><path d="m9 12 2.2 2.2L15.5 10" stroke="{t}"/>',
    'calendar': '<rect x="4" y="5.5" width="16" height="15" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4" stroke="{t}"/>',
    'clock': '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2" stroke="{t}"/>',
    'chart': '<path d="M4 4v16h16"/><path d="M8 16v-4M12 16V8M16 16v-6" stroke="{t}"/>',
    'database': '<ellipse cx="12" cy="6" rx="7" ry="2.5"/><path d="M5 6v12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6"/><path d="M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5" stroke="{t}"/>',
    'server': '<rect x="4" y="4" width="16" height="7" rx="2"/><rect x="4" y="13" width="16" height="7" rx="2"/><path d="M8 7.5h.01M8 16.5h.01" stroke="{t}" stroke-width="2.6"/>',
    'terminal': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="m7 9.5 3 2.5-3 2.5M12.5 15H17" stroke="{t}"/>',
    'code': '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4"/><path d="M13.5 5l-3 14" stroke="{t}"/>',
    'plugin': '<path d="M9 7.5V3M15 7.5V3"/><rect x="5.5" y="7.5" width="13" height="8" rx="2.5"/><path d="M12 15.5V18a3 3 0 0 0 3 3h5" stroke="{t}"/>',
    'theme': '<rect x="3.5" y="3.5" width="15" height="6" rx="1.5"/><path d="M18.5 6.5h2v5h-9v3.5" stroke="{t}"/><rect x="10" y="15" width="3" height="6" rx="1"/>',
    'language': '<path d="M4 5.5h9M8.5 3.5v2M6 5.5c.8 3.8 3.4 6.6 6.5 8M11 5.5c-.8 3.8-3.4 6.6-6.5 8"/><path d="m12 20.5 4-10 4 10M13.4 17h5.2" stroke="{t}"/>',
    'branch': '<circle cx="7" cy="5.5" r="2"/><circle cx="7" cy="18.5" r="2"/><circle cx="17" cy="7.5" r="2" stroke="{t}"/><path d="M7 7.5v9M17 9.5a5 5 0 0 1-5 5H7" stroke="{t}"/>',
    'book': '<path d="M12 6.5C9.5 4.8 6.5 4.5 3.5 5v13c3-.5 6-.2 8.5 1.5 2.5-1.7 5.5-2 8.5-1.5V5c-3-.5-6-.2-8.5 1.5z"/><path d="M12 6.5v13" stroke="{t}"/>',
    'home': '<path d="M4 10.5 12 4l8 6.5V19a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 19z"/><path d="M9.5 20.5v-6h5v6" stroke="{t}"/>',
    'info': '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.8h.01" stroke="{t}"/>',
    'stop': '<path d="M8.5 3.5h7l5 5v7l-5 5h-7l-5-5v-7z"/><path d="M12 7.5v5M12 16.2h.01" stroke="{t}"/>',
    'bulb': '<path d="M9 18v-1.5c0-1-.4-1.7-1-2.5A6 6 0 1 1 16 14c-.6.8-1 1.5-1 2.5V18z"/><path d="M10 21h4" stroke="{t}"/>',
    'alert': '<path d="M10.3 4.6 3 17.5A2 2 0 0 0 4.7 20.5h14.6a2 2 0 0 0 1.7-3L13.7 4.6a2 2 0 0 0-3.4 0z"/><path d="M12 9.5v4.5M12 17h.01" stroke="{t}"/>',
    'sun': '<circle cx="12" cy="12" r="4" stroke="{t}"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>',
    'moon': '<path d="M19.5 14.5A7.5 7.5 0 0 1 9.5 4.5a7.5 7.5 0 1 0 10 10z"/>',
}

# ---- sign icons: 48 grid, stroke 4 ---------------------------------------------------
SIGN = {
    # the four parts of the mark
    'shop': (
        '<path d="M9.28 19.25v17.57a2.38 2.38 0 0 0 2.38 2.38h24.7a2.38 2.38 0 0 0 2.38-2.38V19.25" fill="{d}"/>'
        '<path d="M22.1 39.2V27.8H14.5v11.4" fill="{b}"/>'
        '<g class="shade-fall">'
        '<path d="M5 16.88 8.33 7.85h31.35l3.32 9.03v1.9c0 5.22-6.65 7.6-9.97 2.85-1.9 4.27-8.07 4.27-9.97 0-1.9 4.27-8.07 4.27-9.97 0C11.65 26.38 5 24 5 18.77z" fill="{b}"/>'
        '<path d="M14.97 17.82 16.4 8.8h7.6v9.5c0 6.65-9.03 6.65-9.03-0.47Zm18.52 0L32.08 8.8h7.6l3.32 8.55v0.95c0 6.65-9.5 6.65-9.5-0.47Z" fill="{d}" stroke-width="3"/>'
        '</g>'
    ),
    'tag': (
        '<g class="tag-swing">'
        '<path d="M8.5 8.5h14.5q1.5 0 3 1.5l14.5 14q3 3 0 6l-10.5 10.5q-3 3-6 0L7.5 25q-1.5-1.5-1.5-3.5V11.5q0-3 2.5-3Z" fill="{b}"/>'
        '<circle cx="14" cy="15.5" r="3.5" fill="{d}" stroke-width="3"/>'
        '<path d="M23 31.5 31.5 23m-3.5 11.5 6.5-6.5" stroke="{e}" stroke-width="3.5"/>'
        '</g>'
        '<path d="M14 15.5C18.5 5 3.5 2.5 5 11" stroke="{t}" stroke-width="3.5"/>'
    ),
    'pin': (
        '<ellipse cx="24" cy="38.26" rx="15.64" ry="3.68" stroke="{t}" stroke-width="3.5"/>'
        '<g class="pin-fall">'
        '<path d="M24 38.26C20.78 34.58 10.66 24.46 10.66 18.48a13.34 13.34 0 1 1 26.68 0c0 5.98-10.12 16.1-13.34 19.78Z" fill="{a}"/>'
        '<circle cx="24" cy="18.48" r="4.6" fill="{s}" stroke="none"/>'
        '</g>'
    ),
    'chat': (
        '<path d="M5 18Q5 6 18 6h12q13 0 13 12v6q0 12-14 12h-9L9 43l1-10q-5-3-5-10Z" fill="{b}"/>'
        '<path d="M15 21h.01M24 21h.01M33 21h.01" stroke-width="5.5"/>'
    ),
    # classifieds
    'sell': (
        '<path d="M5 14q0-5 5-5h17q2 0 4 2l11 11q2 2-1 5L28 40q-3 3-6 0L7 25q-2-2-2-4Z" fill="{b}"/>'
        '<circle cx="16" cy="19" r="3.5" fill="{d}"/><path d="m23 31 9-9" stroke="{e}"/>'
    ),
    'storefront': (
        '<path d="M9 23v16q0 4 4 4h22q4 0 4-4V23" fill="{d}"/><path d="M19 43V31h10v12" fill="{b}"/>'
        '<path d="M5 17 9 6h30l4 11q0 7-6.3 7T30 17q0 7-6 7t-6-7q0 7-6.4 7T5 17Z" fill="{b}"/>'
        '<path d="M6 16h36"/>'
    ),
    'nearby': (
        '<path d="M14.54 37.9q9.46 4.3 18.92 0"/>'
        '<path d="M24 34.46Q11.1 25 11.1 18.12a12.9 12.9 0 0 1 25.8 0q0 7.74-12.9 16.34Z" fill="{b}"/>'
        '<circle cx="24" cy="18.12" r="4.73" fill="{d}"/>'
    ),
    'translate': (
        '<path d="M5 11q0-5 6-5h14q5 0 5 5v9H17l-8 7v-7q-4 0-4-5Z" fill="{d}"/>'
        '<path d="M22 25q0-5 5-5h10q6 0 6 6v4q0 5-5 5v7l-8-7h-3q-5 0-5-5Z" fill="{b}"/>'
    ),
    'menus': (
        '<rect x="5" y="8" width="38" height="32" rx="6" fill="{d}"/>'
        '<path d="M6 17h36m-29 8h20m-20 7h12"/><path d="M11 13h25" stroke="{t}"/>'
    ),
    'filters': (
        '<path d="M7 13h4m10 0h20M7 24h20m10 0h4M7 35h7m10 0h17"/>'
        '<circle cx="16" cy="13" r="5" fill="{b}"/><circle cx="32" cy="24" r="5" fill="{b}"/><circle cx="19" cy="35" r="5" fill="{b}"/>'
    ),
    'listing': (
        '<rect x="7" y="5" width="34" height="38" rx="4" fill="{d}"/>'
        '<rect x="12" y="10" width="24" height="15" rx="2" fill="{b}"/>'
        '<path d="M12 32h24M12 38h14"/>'
    ),
    'category': (
        '<rect x="6" y="6" width="15" height="15" rx="3" fill="{b}"/><rect x="27" y="6" width="15" height="15" rx="3" fill="{d}"/>'
        '<rect x="6" y="27" width="15" height="15" rx="3" fill="{d}"/><rect x="27" y="27" width="15" height="15" rx="3" fill="{b}"/>'
    ),
    'area': (
        '<path d="M5 15V8a3 3 0 0 1 3-3h7M33 5h7a3 3 0 0 1 3 3v7M43 33v7a3 3 0 0 1-3 3h-7M15 43H8a3 3 0 0 1-3-3v-7" stroke="{t}"/>'
        '<path d="M24 36s8.5-6.8 8.5-14a8.5 8.5 0 0 0-17 0c0 7.2 8.5 14 8.5 14z" fill="{a}"/>'
        '<circle cx="24" cy="22" r="3" fill="{s}" stroke="none"/>'
    ),
    'search': (
        '<circle cx="21" cy="21" r="14" fill="{b}"/><path d="M31 31l11 11"/>'
        '<path d="M14 21a7 7 0 0 1 7-7" stroke="{e}"/>'
    ),
    'alert': (
        '<path d="M13.44 32.1V22.42a10.56 10.56 0 0 1 21.12 0v9.68l2.64 3.52H10.8z" fill="{b}"/>'
        '<path d="M20.48 39.14a3.52 3.52 0 0 0 7.04 0"/><circle cx="33.68" cy="12.74" r="4.4" fill="{a}"/>'
    ),
    'seen': (
        '<path d="M5 24C9 16 16 11.5 24 11.5S39 16 43 24C39 32 32 36.5 24 36.5S9 32 5 24Z" fill="{b}"/>'
        '<circle cx="24" cy="24" r="7" fill="{d}"/><circle cx="24" cy="24" r="2.5" fill="{n}" stroke="none"/>'
    ),
    'mail': (
        '<rect x="5" y="10" width="38" height="28" rx="5" fill="{b}"/>'
        '<path d="M7 13l17 13 17-13"/>'
    ),
    'star': (
        '<path d="M24 6l5.4 11 12.1 1.8-8.8 8.5 2.1 12L24 33.6l-10.8 5.7 2.1-12-8.8-8.5 12.1-1.8z" fill="{b}"/>'
    ),
    'heart': (
        '<path d="M24 41S7 31.5 7 19.5A8.8 8.8 0 0 1 24 15a8.8 8.8 0 0 1 17 4.5C41 31.5 24 41 24 41z" fill="{b}"/>'
    ),
    'flag': (
        '<path d="M10 43V6"/><path d="M10 7h26l-5 8.5 5 8.5H10" fill="{b}"/>'
    ),
    'job': (
        '<path d="M17 13V9a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v4"/>'
        '<rect x="5" y="13" width="38" height="27" rx="4" fill="{b}"/>'
        '<path d="M5 24h38"/><rect x="20" y="20" width="8" height="8" rx="1.5" fill="{d}"/>'
    ),
    'calendar': (
        '<rect x="6" y="9" width="36" height="33" rx="4" fill="{d}"/>'
        '<path d="M6 13a4 4 0 0 1 4-4h28a4 4 0 0 1 4 4v6H6z" fill="{b}"/>'
        '<path d="M16 5v8M32 5v8"/><rect x="14" y="26" width="7" height="7" rx="1.5" fill="{n}"/>'
    ),
    # shop
    'cart': (
        '<path d="M12 13h31l-5 17H16z" fill="{b}"/><path d="M5 7h5l6 23h22"/>'
        '<circle cx="19" cy="39" r="3" fill="{n}"/><circle cx="35" cy="39" r="3" fill="{n}"/>'
    ),
    'parcel': (
        '<path d="M8 15 13 7h22l5 8" fill="{d}"/>'
        '<rect x="7" y="15" width="34" height="26" rx="3" fill="{b}"/>'
        '<path d="M20 15v12l4-3 4 3V15" fill="{d}"/>'
    ),
    'truck': (
        '<rect x="5.6" y="12.04" width="22.08" height="20.24" rx="2.76" fill="{b}"/>'
        '<path d="M27.68 18.48h7.36l6.44 7.36v6.44H27.68z" fill="{d}"/>'
        '<circle cx="13.88" cy="35.04" r="3.68" fill="{n}"/><circle cx="34.12" cy="35.04" r="3.68" fill="{n}"/>'
    ),
    'invoice': (
        '<path d="M11 5h26a2 2 0 0 1 2 2v36l-4.7-3-4.6 3-4.7-3-4.6 3-4.7-3-4.7 3V7a2 2 0 0 1 2-2z" fill="{b}"/>'
        '<path d="M17 15h14M17 22h14M17 29h8"/>'
    ),
    'card': (
        '<rect x="5.6" y="11.12" width="36.8" height="25.76" rx="3.68" fill="{b}"/><path d="M5.6 19.4h36.8"/>'
        '<rect x="11.12" y="25.84" width="9.2" height="4.6" rx="1.38" fill="{d}"/>'
    ),
    'coupon': (
        '<path d="M6 13a3 3 0 0 1 3-3h30a3 3 0 0 1 3 3v6a5 5 0 0 0 0 10v6a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3v-6a5 5 0 0 0 0-10z" fill="{b}"/>'
        '<path d="M19 30l10-12"/><circle cx="19" cy="19" r="2" fill="{n}"/><circle cx="29" cy="29" r="2" fill="{n}"/>'
    ),
    'return': (
        '<rect x="7" y="15" width="34" height="26" rx="3" fill="{b}"/>'
        '<path d="M8 15 13 7h22l5 8" fill="{d}"/>'
        '<path d="M28 33h-6a5 5 0 0 1 0-10h8M26 19l4 4-4 4" stroke="{e}"/>'
    ),
    'download': (
        '<path d="M6 30v6a5 5 0 0 0 5 5h26a5 5 0 0 0 5-5v-6" fill="{b}"/>'
        '<path d="M24 6v24M15 21l9 9 9-9"/>'
    ),
    'tax': (
        '<rect x="6" y="6" width="36" height="36" rx="6" fill="{b}"/>'
        '<path d="M32 16 16 32"/><circle cx="17" cy="17" r="3" fill="{d}"/><circle cx="31" cy="31" r="3" fill="{d}"/>'
    ),
    # run the site
    'theme': (
        '<rect x="5" y="6" width="31" height="12" rx="3" fill="{b}"/><path d="M36 12h5v10H24v8"/>'
        '<rect x="20" y="30" width="8" height="12" rx="2" fill="{n}"/>'
    ),
    'plugin': (
        '<path d="M19 15V6M29 15V6"/><rect x="12" y="15" width="24" height="16" rx="5" fill="{b}"/>'
        '<path d="M24 31v4a6 6 0 0 0 6 6h12"/>'
    ),
    'language': (
        '<circle cx="24" cy="24" r="18" fill="{b}"/>'
        '<path d="M6 24h36M24 6c-8 9.5-8 26.5 0 36M24 6c8 9.5 8 26.5 0 36"/>'
    ),
    'shield': (
        '<path d="M24 5l16 6v11c0 10.5-7 18-16 21-9-3-16-10.5-16-21V11z" fill="{b}"/>'
        '<path d="M17 24l5 5 9-10"/>'
    ),
    'lock': (
        '<path d="M15 21v-5a9 9 0 0 1 18 0v5"/><rect x="8" y="21" width="32" height="21" rx="5" fill="{b}"/>'
        '<circle cx="24" cy="30" r="3" fill="{s}" stroke="none"/><path d="M24 31v5" stroke="{e}"/>'
    ),
    'role': (
        '<circle cx="19" cy="15" r="7" fill="{b}"/><path d="M5 41a14 14 0 0 1 28 0z" fill="{b}"/>'
        '<circle cx="36" cy="32" r="7" fill="{d}"/><path d="M33 32l2.2 2.2 4-4.2" stroke-width="3"/>'
    ),
    'review': (
        '<path d="M8 6h32a3 3 0 0 1 3 3v24a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3z" fill="{d}"/>'
        '<path d="M5 25h12l3 5h8l3-5h12v8a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z" fill="{b}"/>'
        '<path d="M16 15l5 5 11-11"/>'
    ),
    'speed': (
        '<path d="M5 41h38"/>'
        '<path d="M6 34a18 18 0 0 1 36 0z" fill="{b}"/>'
        '<path d="m24 34 9.5-8.5" stroke="{e}" stroke-width="3.5"/>'
        '<circle cx="24" cy="34" r="4" fill="{n}" stroke="none"/>'
    ),
    'chart': (
        '<path d="M6 6v36h36"/><rect x="13" y="24" width="7" height="12" rx="1.5" fill="{b}"/>'
        '<rect x="24" y="14" width="7" height="22" rx="1.5" fill="{b}"/>'
    ),
    'backup': (
        '<path d="M9 11v26c0 2.8 6.7 5 15 5s15-2.2 15-5V11" fill="{b}"/>'
        '<ellipse cx="24" cy="11" rx="15" ry="5" fill="{d}"/><path d="M9 24c0 2.8 6.7 5 15 5s15-2.2 15-5"/>'
    ),
    'server': (
        '<rect x="6" y="6" width="36" height="15" rx="4" fill="{b}"/><rect x="6" y="27" width="36" height="15" rx="4" fill="{b}"/>'
        '<circle cx="14" cy="13.5" r="2.4" fill="{s}" stroke="none"/><circle cx="14" cy="34.5" r="2.4" fill="{s}" stroke="none"/>'
        '<path d="M22 13.5h13M22 34.5h13" stroke="{e}"/>'
    ),
    'admin': (
        '<rect x="6" y="6" width="36" height="36" rx="5" fill="{b}"/>'
        '<path d="M6 16h36"/>'
        '<circle cx="12" cy="11" r="2" fill="{s}" stroke="none"/><circle cx="18" cy="11" r="2" fill="{s}" stroke="none"/>'
        '<path d="M12 25h4.5m7 0H36M12 34h12.5m7 0H36"/>'
        '<circle cx="20" cy="25" r="3.5" fill="{d}"/><circle cx="28" cy="34" r="3.5" fill="{d}"/>'
    ),
    'sites': (
        '<path d="M15 6h22q5 0 5 5v17q0 5-5 5" fill="{d}"/>'
        '<path d="M15 6q-5 0-5 5v4" />'
        '<rect x="6" y="15" width="28" height="27" rx="5" fill="{b}"/>'
        '<path d="M6 24h28"/>'
        '<circle cx="12" cy="19.5" r="1.8" fill="{s}" stroke="none"/><circle cx="17" cy="19.5" r="1.8" fill="{s}" stroke="none"/>'
        '<path d="M12 31h10m-10 5h15" stroke="{e}"/>'
    ),
    'terminal': (
        '<rect x="5.6" y="9.28" width="36.8" height="29.44" rx="4.6" fill="{b}"/>'
        '<path d="M13.88 19.4l5.52 4.6-5.52 4.6M24 30.44h9.2"/>'
    ),
    'code': (
        '<rect x="5" y="8" width="38" height="32" rx="6" fill="{b}"/>'
        '<path d="M17 18l-6 6 6 6M31 18l6 6-6 6M26.5 15l-5 18"/>'
    ),
    'api': (
        '<path d="M13.69 12.25h18.8q2.82 0 4.7 2.35l4.7 7.05q1.41 2.35 0 4.7l-4.7 7.05q-1.88 2.35-4.7 2.35H13.69q-6.58 0-6.58-6.58v-11.28q0-6.11 6.58-6.11Z" fill="{b}"/>'
        '<path d="m20.68 17.86-4.7 4.7 4.7 4.7m10.34-9.4 4.7 4.7-4.7 4.7M29.2 16.95 25.91 31.05"/>'
        '<circle cx="11.81" cy="24" r="1.69" fill="{n}" stroke="none"/>'
        '<path d="M11.81 24C3.35 22.12 4.29 7.08 14.63 7.08q4.23 0 5.64 4.7" stroke-width="3"/>'
    ),
    # story signs: one per blog story, drawn from the post's spot
    'shop-edit': (
        '<path d="M9 20v17a3 3 0 0 0 3 3h14V20" fill="{d}"/>'
        '<path d="M5 15 8 7h19l3 8q0 4.5-4.17 4.5t-4.16-4.5q0 4.5-4.17 4.5t-4.17-4.5q0 4.5-4.17 4.5T5 15Z" fill="{b}"/>'
        '<path d="M25 33 36 22q2.5-2.5 5 0l.5.5q2.5 2.5 0 5L30.5 38.5 24 40Z" stroke="{h}" stroke-width="9"/>'
        '<path d="M25 33 36 22q2.5-2.5 5 0l.5.5q2.5 2.5 0 5L30.5 38.5 24 40Z" fill="{b}"/>'
        '<path d="m25 33 5.5 5.5L24 40Z" fill="{d}" stroke-width="3"/><path d="m33 25 5.5 5.5" stroke-width="3"/>'
    ),
    'trend': (
        '<path d="M6.52 39.64h34.96"/>'
        '<rect x="8.36" y="26.76" width="7.36" height="11.04" rx="1.84" fill="{d}"/>'
        '<rect x="20.32" y="21.24" width="7.36" height="16.56" rx="1.84" fill="{b}"/>'
        '<rect x="32.28" y="15.72" width="7.36" height="22.08" rx="1.84" fill="{b}"/>'
        '<path d="M7.44 14.8q13.8 0 20.24-8.28m-5.06 0H28.6v5.06"/>'
    ),
    'file-tag': (
        '<path d="M15 6H9a3 3 0 0 0-3 3v9q0 1.8 1.2 3l11 11a3 3 0 0 0 4.2 0l8-8a3 3 0 0 0 0-4.2L17.1 6.9Q16.2 6 15 6Z" fill="{b}"/>'
        '<circle cx="12" cy="13" r="2.5" fill="{s}" stroke="none"/><path d="m17 24 5-5" stroke="{e}" stroke-width="3"/>'
        '<path d="M35 8v19m-6.5-6.5L35 27l6.5-6.5M27 35v2a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3v-2" stroke="{h}" stroke-width="9"/>'
        '<path d="M35 8v19m-6.5-6.5L35 27l6.5-6.5M27 35v2a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3v-2"/>'
    ),
    'edge-cache': (
        '<path d="M14 37h21a7.5 7.5 0 0 0 .5-15A11.5 11.5 0 0 0 14 21.5a7.75 7.75 0 0 0 0 15.5Z" fill="{b}"/>'
        '<path d="m19 24.5 5 4.5-5 4.5m8-9 5 4.5-5 4.5" stroke="{e}" stroke-width="3.5"/>'
    ),
    'places': (
        '<path d="M5 15l12-4 14 4 12-4v23l-12 4-14-4-12 4Z" fill="{b}"/>'
        '<path d="M9.5 32.5 15 28.5l4 2.5M29 31l3-1.5 5-5.5" stroke="{e}" stroke-width="3.5"/>'
        '<path d="M24 32Q14 23 14 15a10 10 0 0 1 20 0q0 8-10 17Z" stroke="{h}" stroke-width="8"/>'
        '<path d="M24 32Q14 23 14 15a10 10 0 0 1 20 0q0 8-10 17Z" fill="{a}"/>'
        '<circle cx="24" cy="15" r="3.5" fill="{s}" stroke="none"/>'
    ),
    'deploy': (
        '<rect x="5" y="7" width="28" height="13" rx="4" fill="{b}"/><path d="M11 13.5h6M23 13.5h.01M27.5 13.5h.01"/>'
        '<rect x="15" y="27" width="28" height="13" rx="4" fill="{b}"/><path d="M21 33.5h6M33 33.5h.01M37.5 33.5h.01"/>'
        '<path d="M36.5 9Q40 9 40 12.5V20m-3-3 3 3 3-3M11.5 39Q8 39 8 35.5V28m-3 3 3-3 3 3" stroke-width="3.5"/>'
    ),
    'webhook': (
        '<path d="M21 18.5 15 28M27 18.5 33 28M19.5 34h9"/>'
        '<circle cx="24" cy="12.5" r="7" fill="{b}"/><circle cx="12" cy="34" r="7" fill="{b}"/><circle cx="36" cy="34" r="7" fill="{b}"/>'
        '<circle cx="24" cy="12.5" r="2.2" fill="{s}" stroke="none"/><circle cx="12" cy="34" r="2.2" fill="{s}" stroke="none"/>'
        '<circle cx="36" cy="34" r="2.2" fill="{s}" stroke="none"/>'
    ),
    'source': (
        '<rect x="6" y="6" width="36" height="36" rx="7" fill="{b}"/>'
        '<path d="M17 17v2a4 4 0 0 0 4 4h6a4 4 0 0 0 4-4v-2M24 23v8" stroke="{e}" stroke-width="3.5"/>'
        '<circle cx="17" cy="14.5" r="3" fill="{s}" stroke="none"/><circle cx="31" cy="14.5" r="3" fill="{s}" stroke="none"/>'
        '<circle cx="24" cy="34" r="3" fill="{s}" stroke="none"/>'
    ),
    'course': (
        '<path d="M24 12c-5-4-12-4-19-3v29c7-1 14-1 19 3 5-4 12-4 19-3V9c-7-1-14-1-19 3z" fill="{b}"/>'
        '<path d="M24 12v29"/>'
    ),
    'install': (
        '<path d="M8 15 13 7h22l5 8" fill="{d}"/><rect x="7" y="15" width="34" height="26" rx="3" fill="{b}"/>'
        '<path d="M24 20v13M19 28l5 5 5-5" stroke="{e}"/>'
    ),
    'upgrade': (
        '<circle cx="24" cy="24" r="18" fill="{b}"/><path d="M24 33V16M16 23l8-8 8 8" stroke="{e}"/>'
    ),
}

# ---- spot drawings: 168 x 128 grid, stroke 5.4. One per blog story, shown large in lists. ----
SPOT = {
    'shop-edit': (
        '<path d="M26 51v42q0 10 10 10h66V51" fill="{d}"/>'
        '<path d="M15 45 26 20q2-4 8-4h62q6 0 8 4l10 25q0 16-16 16-11 0-17-9-5 9-17 9t-16-9q-6 9-16 9T15 45Z" fill="{b}"/>'
        '<path d="M54 17 48 45m27-28 6 28M16 45h98"/>'
        '<path d="m74 90 55-54q7-7 15 0l2 2q6 7 0 14L91 106l-25 7Z" fill="{d}" stroke-width="12" stroke="{h}"/>'
        '<path d="m74 90 55-54q7-7 15 0l2 2q6 7 0 14L91 106l-25 7Z" fill="{a}"/>'
        '<path d="m74 90 17 16-25 7Z" fill="{d}"/>'
        '<path d="m119 46 16 16M42 78h18"/>'
    ),
    'shop-open': (
        '<path d="M24 51v42q0 10 10 10h58V51" fill="{d}"/>'
        '<path d="M15 45 26 20q2-4 8-4h62q6 0 8 4l10 25q0 16-16 16-11 0-17-9-5 9-17 9t-16-9q-6 9-16 9T15 45Z" fill="{b}"/>'
        '<path d="M54 17 48 45m27-28 6 28M16 45h98"/>'
        '<path d="M44 103V80q0-6 6-6h12q6 0 6 6v23"/>'
        '<path d="M100 62h42l5 42q1 9-8 9h-36q-9 0-8-9Z" fill="{b}" stroke="{h}" stroke-width="12"/>'
        '<path d="M100 62h42l5 42q1 9-8 9h-36q-9 0-8-9Z" fill="{b}"/>'
        '<path d="M109 62v-5a12 12 0 0 1 24 0v5"/>'
    ),
    'trend': (
        '<path d="M19 103H149"/>'
        '<rect x="28" y="55" width="24" height="46" rx="6" fill="{d}"/>'
        '<rect x="72" y="44" width="24" height="57" rx="6" fill="{b}"/>'
        '<rect x="116" y="31" width="24" height="70" rx="6" fill="{b}"/>'
        '<path d="M27 36q50 1 77-24m-16 0h18v16"/>'
    ),
    'file-tag': (
        '<path d="M75 16H27q-9 0-9 9v45q0 7 5 11l36 34q6 6 13 0l52-51q5-6 0-11L84 20q-4-4-9-4Z" fill="{b}"/>'
        '<circle cx="43" cy="39" r="9" fill="{d}"/>'
        '<path d="m65 80 18-18" stroke="{e}"/>'
        '<path d="M118 24v52m-17-17 17 17 17-17m-45 29v8a8 8 0 0 0 8 8h41a8 8 0 0 0 8-8v-8" stroke="{h}" stroke-width="16"/>'
        '<path d="M118 24v52m-17-17 17 17 17-17m-45 29v8a8 8 0 0 0 8 8h41a8 8 0 0 0 8-8v-8"/>'
    ),
    'edge-cache': (
        '<path d="M39 75q-23 0-23-21 0-20 21-22 8-20 30-20 23 0 31 20 23 0 23 21 0 22-24 22Z" fill="{d}"/>'
        '<path d="M27 94h23m-8 14h22M113 22a46 46 0 0 1 34 21m1-18v20h-20"/>'
        '<path d="M77 79v24q0 9 8 9h48q9 0 9-9V79" fill="{d}"/>'
        '<path d="m69 76 9-19h63l9 19q0 15-14 15-9 0-13-8-4 8-13 8t-14-8q-5 8-13 8-14 0-14-15Z" fill="{b}"/>'
    ),
    'speed': (
        '<path d="M24 104H144M29 79a55 55 0 1 1 110 0" fill="{d}"/>'
        '<path d="M41 78a43 43 0 0 1 76-27" stroke="{t}" stroke-width="13"/>'
        '<path d="m83 76 38-30" stroke-width="8"/>'
        '<circle cx="83" cy="76" r="10" fill="{a}"/>'
    ),
    'places': (
        '<path d="M15 47 57 33l51 14 44-13v64l-44 14-51-14-42 14Z" fill="{d}"/>'
        '<path d="M57 34v64m51-50v63" opacity=".25"/>'
        '<path d="m23 78 14-4 15-17 19 18 25 9 20-20 29-10m-22 5 22 24" stroke="{t}" stroke-width="8"/>'
        '<path d="M85 81Q56 52 56 37a29 29 0 1 1 58 0q0 15-29 44Z" fill="{a}"/>'
        '<circle cx="85" cy="37" r="10" fill="{d}"/>'
    ),
    'deploy': (
        '<rect x="18" y="21" width="108" height="46" rx="12" fill="{d}"/>'
        '<path d="M34 42h20m22 0h1m12 0h1m12 0h1"/>'
        '<rect x="41" y="61" width="108" height="46" rx="12" fill="{b}"/>'
        '<path d="M57 84h20m22 0h1m12 0h1m12 0h1"/>'
        '<path d="m21 87 8-10 9 10m-9-10v15q0 14 17 14" stroke="{h}" stroke-width="15"/>'
        '<path d="m17 88 10-12 10 12m-10-12v13q0 17 14 17m99-65v-7q0-13-13-13m3 12 10 12 10-12"/>'
    ),
    'stack': (
        '<rect x="40" y="14" width="112" height="30" rx="10" fill="{d}"/>'
        '<path d="M56 29h1m11 0h1m11 0h1m18 0h34"/>'
        '<rect x="28" y="50" width="112" height="30" rx="10" fill="{b}"/>'
        '<path d="M48 65h46" stroke="{e}"/>'
        '<rect x="16" y="86" width="112" height="30" rx="10" fill="{d}"/>'
        '<path d="M34 101h14m12 0h14m12 0h14"/>'
    ),
    'downsize': (  # three servers that get smaller, for a story about lower server cost
        '<path d="M12 112H156"/>'
        '<rect x="18" y="14" width="36" height="98" rx="9" fill="{d}"/>'
        '<path d="M30 32h12M30 50h12M30 68h12"/>'
        '<rect x="66" y="42" width="36" height="70" rx="9" fill="{d}"/>'
        '<path d="M78 60h12M78 78h12"/>'
        '<rect x="114" y="70" width="36" height="42" rx="9" fill="{b}"/>'
        '<path d="M126 88h12" stroke="{e}"/>'
        '<path d="M72 20q42-4 58 30m-12-7 13 9 7-14"/>'
    ),
    'shop-upgrade': (  # an old shop, and the same shop one step higher, for a story about an upgrade
        '<path d="M10 112h72V88h76"/>'
        '<path d="M24 82v30h38V82" fill="{d}"/>'
        '<path d="M16 80 23 64q2-4 7-4h26q5 0 7 4l7 16q0 9-9 9t-9-6q0 6-9 6t-9-6q0 6-9 6t-9-9Z" fill="{d}"/>'
        '<path d="M100 48v40h46V48" fill="{d}"/>'
        '<path d="M90 45 99 25q2-5 8-5h32q6 0 8 5l9 20q0 11-11 11t-11-8q0 8-11 8t-11-8q0 8-11 8t-11-11Z" fill="{b}"/>'
        '<path d="M117 88V74h12v14"/>'
        '<path d="M34 46q2-26 38-28m-11-10 12 10-11 11"/>'
    ),
}
SPOT_SIZE, SPOT_STROKE = (168, 128), 5.4

# Coral marks "here", "new" or "alert", and only on these signs.
CORAL_SIGNS = {'alert', 'area', 'pin', 'places'}
# Spots: the pin on the map, the needle on the gauge, the pencil that changes the theme.
CORAL_SPOTS = {'places', 'speed', 'shop-edit'}
# Plain controls and single-shape line icons: one colour by design, no teal part.
PLAIN_LINE = {'chevron-down', 'chevron-right', 'close', 'menu', 'plus', 'minus', 'play', 'pause',
              'expand', 'heart', 'star', 'moon'}

DUO = dict(o=NAVY, t=TEAL, b=TEAL, d=OFF, e=OFF, s=OFF, n=NAVY, a=CORAL, h=OFF)
MONO = dict(o='currentColor', t='currentColor', b='none', d='none', e='currentColor', s='currentColor',
            n='currentColor', a='none', h='none')


def tone(markup, duo):
    return markup.format(**(DUO if duo else MONO))


# The web version: each part reads a CSS variable, so one class on the <svg> changes the tone.
# Variables inherit into <use> copies of sprite symbols, which plain selectors cannot reach.
CSS_PARTS = {
    'fill="{b}"': 'style="fill:var(--icon-body,#12A6A0)"',
    'fill="{d}"': 'style="fill:var(--icon-detail,#F7F5F1)"',
    'fill="{s}"': 'style="fill:var(--icon-detail-line,#F7F5F1)"',
    'stroke="{e}"': 'style="stroke:var(--icon-detail-line,#F7F5F1)"',
    'fill="{n}"': 'style="fill:currentColor"',
    'fill="{a}"': 'style="fill:var(--icon-dot,#FF6B4A)"',
    'stroke="{h}"': 'style="stroke:var(--icon-halo,#F7F5F1)"',
    'stroke="{t}"': 'style="stroke:var(--icon-accent,#12A6A0)"',
}


def css_tone(markup):
    for k, v in CSS_PARTS.items():
        markup = markup.replace(k, v)
    # A part with both a fill and a stroke part must carry one style attribute, not two.
    while re.search(r'style="([^"]*)"([^<>]*?) style="([^"]*)"', markup):
        markup = re.sub(r'style="([^"]*)"([^<>]*?) style="([^"]*)"', r'style="\1;\3"\2', markup)
    assert '{' not in markup.replace('{{', ''), markup
    return markup


def svg(markup, size, stroke, duo):
    color = NAVY if duo else 'currentColor'
    w, h = size if isinstance(size, tuple) else (size, size)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'fill="none" stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{tone(markup, duo)}</svg>\n')


def check_all():
    """Stop the build when any icon breaks the pack's rules (see tools/icon_check.py)."""
    problems = []
    for family, icons, size, stroke in (('line', LINE, 24, 2), ('sign', SIGN, 48, 4),
                                        ('spot', SPOT, SPOT_SIZE, SPOT_STROKE)):
        for name, markup in icons.items():
            if family == 'spot':
                allowed, accent = {NAVY, TEAL, OFF} | ({CORAL} if name in CORAL_SPOTS else set()), True
            elif family == 'line':
                allowed, accent = {NAVY, TEAL}, name not in PLAIN_LINE
                if '{t}' not in markup and accent:
                    problems.append(f'line-{name}: no teal part')
                bad = set(re.findall(r'\{(\w)\}', markup)) - {'t'}
                if bad:
                    problems.append(f'line-{name}: sign tokens {sorted(bad)} in a line icon')
            else:
                allowed, accent = {NAVY, TEAL, OFF} | ({CORAL} if name in CORAL_SIGNS else set()), True
            problems += icon_check.check(name, family, size, markup, svg(markup, size, stroke, True),
                                         svg(markup, size, stroke, False), allowed, accent)
    if problems:
        raise SystemExit('Icon check failed:\n  ' + '\n  '.join(problems))
    print(f'icon check: {len(LINE)} line + {len(SIGN)} sign + {len(SPOT)} spot icons pass')


def main():
    check_all()
    sprite = []
    families = (('line', LINE, 24, 2), ('sign', SIGN, 48, 4), ('spot', SPOT, SPOT_SIZE, SPOT_STROKE))
    for family, icons, size, stroke in families:
        for t in ('duo', 'mono'):
            folder = OUT / family / t
            folder.mkdir(parents=True, exist_ok=True)
            for old in folder.glob('*.svg'):
                if old.stem not in icons:
                    old.unlink()
        w, h = size if isinstance(size, tuple) else (size, size)
        for name, markup in icons.items():
            # Fixed-colour files, for places without our CSS (docs, slides, social cards).
            for t, duo in (('duo', True), ('mono', False)):
                (OUT / family / t / f'{name}.svg').write_text(svg(markup, size, stroke, duo))
            # One web symbol per icon; the tone comes from the class on the <svg>.
            sprite.append(f'<symbol id="{family}-{name}" viewBox="0 0 {w} {h}" fill="none" '
                          f'stroke="currentColor" stroke-width="{stroke}" stroke-linecap="round" '
                          f'stroke-linejoin="round">{css_tone(markup)}</symbol>')
    (OUT / 'sprite.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n'
                                    + '\n'.join(sprite) + '\n</svg>\n')
    print(f'{len(LINE)} line + {len(SIGN)} sign + {len(SPOT)} spot icons -> {OUT}')
    build_specimen(sprite)


def token_table(path):
    """Every custom property in tokens.css, with a live sample, so the specimen cannot miss one."""
    import html
    css = path.read_text()
    root = css[css.index(':root'):]
    root = root[:root.index('\n}')]
    rows, group = [], None
    dark = css[css.index(':root[data-theme="dark"]'):]
    dark = dict(re.findall(r'(--[\w-]+):\s*([^;]+);', dark[:dark.index('}')]))
    for m in re.finditer(r'/\* ---- (.+?) ---- \*/|(--[\w-]+):\s*([^;]+);[ \t]*(?:/\*[ \t]*(.*?)[ \t]*\*/)?', root):
        if m.group(1):
            group = m.group(1)[0].upper() + m.group(1)[1:]
            rows.append(f'<tr class="tk-group"><th colspan="3">{html.escape(group)}</th></tr>')
            continue
        name, value, note = m.group(2), m.group(3).strip(), m.group(4) or ''
        v = f'var({name})'
        if name.startswith(('--sc-', '--ground', '--surface', '--ink', '--rule', '--accent', '--wash', '--dark',
                            '--on-dark', '--on-accent', '--signal', '--focus', '--code-')):
            sample = f'<i class="tk-chip" style="background:{v}"></i>'
        elif name.startswith('--font'):
            sample = f'<span style="font-family:{v}">ShopClass 7.1</span>'
        elif name.startswith(('--text', '--head')):
            sample = f'<span style="font:800 {v}/1.1 var(--font-display)">Aa</span>' if name.startswith('--head') \
                else f'<span style="font-size:{v}">Sell it nearby</span>'
        elif name.startswith('--leading'):
            sample = f'<span class="tk-lead" style="line-height:{v}">Two lines<br>of text</span>'
        elif name.startswith('--track'):
            sample = f'<span style="font:800 var(--text-read) var(--font-display);letter-spacing:{v}">Letter space</span>'
        elif name.startswith(('--space', '--section', '--stroke', '--cap')):
            sample = f'<i class="tk-bar" style="width:{v};min-width:1px"></i>'
        elif name.startswith(('--page', '--measure')):
            sample = f'<i class="tk-bar" style="width:min({v},100%)"></i>'
        elif name.startswith(('--radius', '--bubble')):
            sample = f'<i class="tk-box" style="border-radius:{v}"></i>'
        elif name.startswith('--shadow'):
            sample = f'<i class="tk-box" style="background:var(--surface);box-shadow:{v}"></i>'
        elif name.startswith(('--dur', '--ease')):
            sample = f'<i class="tk-move" style="--m:{v}"></i>'
        else:
            sample = ''
        if name in dark:
            value += f'  (dark: {dark[name].strip()})'
        rows.append(f'<tr><th scope="row"><code>{name}</code><small>{html.escape(value)}</small></th>'
                    f'<td>{sample}</td><td>{html.escape(note)}</td></tr>')
    return '<table class="tokens"><tbody>' + ''.join(rows) + '</tbody></table>'


def build_specimen(sprite):
    """Fill tools/specimen.html into index.html, with the sprite inline so it opens from disk."""
    root = OUT.parent
    def grid(family, names):
        cls = 'icon sign' if family == 'sign' else 'icon'
        return ''.join(f'<figure><svg class="{cls}"><use href="#{family}-{n}"/></svg><figcaption>{n}</figcaption></figure>'
                       for n in names)
    page = (root / 'tools' / 'specimen.html').read_text()
    page = page.replace('{{CODE_SAMPLE}}', (root / 'tools' / 'code-sample.html').read_text().strip())
    page = page.replace('{{TOKENS}}', token_table(root / 'tokens.css'))
    page = (page.replace('{{SPRITE}}', '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">' + ''.join(sprite) + '</svg>')
                .replace('{{SIGN_GRID}}', grid('sign', SIGN)).replace('{{LINE_GRID}}', grid('line', LINE))
                .replace('{{SIGN_COUNT}}', str(len(SIGN))).replace('{{LINE_COUNT}}', str(len(LINE))))
    (root / 'index.html').write_text(page)
    print('specimen -> index.html')


if __name__ == '__main__':
    main()
