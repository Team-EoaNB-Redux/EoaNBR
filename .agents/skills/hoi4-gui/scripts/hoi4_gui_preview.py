#!/usr/bin/env python3
"""HOI4 GUI Linter & Pixel-Accurate BMFont + 9-Slice Preview Renderer.

Parses actual HOI4 .gui, .gfx, .fnt, .dds/.tga, scripted_guis, and localisation .yml
files from a mod directory (with automatic vanilla HOI4 fallback) to:
  1. Lint containers for missing sprites/fonts, duplicate widget names, missing
     gridboxtype format="UPPER_LEFT", and exact BMFont truncation/overflow.
  2. Render a pixel-accurate PNG preview using HOI4's real BMFont glyph atlases,
     inline color codes (§G/§R/§Y/§O/§g/§!), inline £texticons (with |frame),
     9-slice tiled frames, multi-frame buttons, progressbartype bars, rotation &
     centerPosition, container & icon scaling (including 100-slice pie charts),
     dynamic gridboxtype lists (auto-resolved from scripted_guis or --list), and
     real HOI4 scrollbars with viewport clipping.

Example:
  python hoi4_gui_preview.py --mod-dir toi --gui toi/interface/economy_window.gui ^
      --window economy_window_container --child budget_container ^
      --hide macro_tab_button_active,budget_tab_button_inactive,states_tab_button_active ^
      --out preview.png
"""

import argparse
import glob
import json
import math
import os
import re
import sys
from PIL import Image, ImageDraw, ImageFont

DEFAULT_GAME_DIRS = [
    r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV",
    r"C:\Program Files\Steam\steamapps\common\Hearts of Iron IV",
    r"D:\SteamLibrary\steamapps\common\Hearts of Iron IV",
    r"E:\SteamLibrary\steamapps\common\Hearts of Iron IV",
]

DEFAULT_TEXTCOLORS = {
    "W": (255, 255, 255),
    "T": (255, 255, 255),
    "G": (86, 172, 91),
    "R": (222, 86, 70),
    "Y": (238, 201, 35),
    "H": (238, 201, 35),
    "O": (238, 123, 35),
    "g": (175, 175, 175),
    "L": (195, 176, 145),
    "C": (35, 206, 255),
    "B": (80, 140, 235),
    "S": (222, 86, 70),
}


def find_game_dir(explicit=None):
    if explicit and os.path.isdir(explicit):
        return os.path.abspath(explicit)
    for cand in DEFAULT_GAME_DIRS:
        if os.path.isdir(cand):
            return cand
    return None


# --- Paradox Clausewitz Script Parser ---
def tokenize(text):
    tokens = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in " \t\r\n":
            i += 1
        elif c == "#":
            while i < n and text[i] != "\n":
                i += 1
        elif c in "{}=<>":
            tokens.append(c)
            i += 1
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                if text[j] == "\\" and j + 1 < n:
                    j += 2
                else:
                    j += 1
            tokens.append(text[i + 1 : j])
            i = j + 1
        else:
            j = i
            while j < n and text[j] not in " \t\r\n{}=<>#\"":
                j += 1
            tokens.append(text[i:j])
            i = j
    return tokens


def parse_block(tokens, idx=0):
    items = []
    n = len(tokens)
    while idx < n:
        tok = tokens[idx]
        if tok == "}":
            return items, idx + 1
        if idx + 1 < n and tokens[idx + 1] == "=":
            key = tok
            idx += 2
            if idx < n and tokens[idx] == "{":
                val, idx = parse_block(tokens, idx + 1)
                items.append((key, val))
            elif idx < n:
                items.append((key, tokens[idx]))
                idx += 1
        else:
            items.append((None, tok))
            idx += 1
    return items, idx


def get_prop(node, key, default=None):
    if not isinstance(node, list):
        return default
    kl = key.lower()
    for k, v in node:
        if k and k.lower() == kl:
            return v
    return default


def parse_color_tuple(block):
    if not isinstance(block, list):
        return None
    nums = []
    for k, v in block:
        if k is None:
            try:
                nums.append(float(v))
            except ValueError:
                pass
    if len(nums) >= 3:
        if max(nums[:3]) <= 1.0:
            a = int(round((nums[3] if len(nums) >= 4 else 1.0) * 255))
            return (int(round(nums[0] * 255)), int(round(nums[1] * 255)), int(round(nums[2] * 255)), a)
        a = int(round(nums[3])) if len(nums) >= 4 else 255
        return (int(nums[0]), int(nums[1]), int(nums[2]), a)
    return None


def resolve_asset(rel_path, roots):
    if not rel_path:
        return None
    norm = rel_path.replace("//", "/").replace("\\", "/").lstrip("/")
    candidates = [norm]
    low = norm.lower()
    if low.endswith(".tga"):
        candidates.append(norm[:-4] + ".dds")
    elif low.endswith(".dds"):
        candidates.append(norm[:-4] + ".tga")
    for root in roots:
        if not root:
            continue
        for c in candidates:
            p = os.path.join(root, c)
            if os.path.isfile(p):
                return p
    return None


# --- Asset & Registry Loaders ---
def load_gfx_registry(roots):
    sprites = {}
    fonts = {}
    texticon_map = {}  # lower name (with & without GFX_) -> sprite name
    ordered_roots = [r for r in reversed(roots) if r]
    for root in ordered_roots:
        iface = os.path.join(root, "interface")
        if not os.path.isdir(iface):
            continue
        for gfx_path in sorted(glob.glob(os.path.join(iface, "**", "*.gfx"), recursive=True)):
            try:
                with open(gfx_path, "r", encoding="utf-8-sig", errors="ignore") as f:
                    tree, _ = parse_block(tokenize(f.read()))
            except OSError:
                continue
            for k, v in tree:
                if not isinstance(v, list):
                    continue
                for sk, sv in v:
                    if not sk or not isinstance(sv, list):
                        continue
                    skl = sk.lower()
                    name = get_prop(sv, "name")
                    if not name:
                        continue
                    if skl in ("spritetype", "corneredtilespritetype", "progressbartype", "textspritetype"):
                        tex = get_prop(sv, "texturefile")
                        tex1 = get_prop(sv, "texturefile1")
                        tex2 = get_prop(sv, "texturefile2")
                        bs = get_prop(sv, "bordersize")
                        bx = int(float(get_prop(bs, "x", 0))) if isinstance(bs, list) else 0
                        by = int(float(get_prop(bs, "y", 0))) if isinstance(bs, list) else 0
                        sz = get_prop(sv, "size")
                        sx = int(float(get_prop(sz, "x", 0))) if isinstance(sz, list) else 0
                        sy = int(float(get_prop(sz, "y", 0))) if isinstance(sz, list) else 0
                        nof = int(float(get_prop(sv, "noofframes", 1)))
                        eff = get_prop(sv, "effectfile")
                        col1 = parse_color_tuple(get_prop(sv, "color"))
                        col2 = parse_color_tuple(get_prop(sv, "colortwo"))
                        sprites[name] = {
                            "type": skl,
                            "texture": tex.replace("//", "/") if tex else None,
                            "texture1": tex1.replace("//", "/") if tex1 else None,
                            "texture2": tex2.replace("//", "/") if tex2 else None,
                            "border": (bx, by),
                            "size": (sx, sy),
                            "frames": max(1, nof),
                            "effect": eff.replace("//", "/") if eff else None,
                            "color": col1,
                            "colortwo": col2,
                        }
                        # Index for £texticon lookups (both with and without GFX_ prefix)
                        lname = name.lower()
                        texticon_map[lname] = name
                        if lname.startswith("gfx_"):
                            texticon_map[lname[4:]] = name
                    elif skl == "bitmapfont":
                        path = get_prop(sv, "path")
                        if not path:
                            ffs = get_prop(sv, "fontfiles")
                            if isinstance(ffs, list):
                                for fk, fv in ffs:
                                    if fk is None and isinstance(fv, str):
                                        path = fv
                                        break
                        tcs = dict(DEFAULT_TEXTCOLORS)
                        tc_node = get_prop(sv, "textcolors")
                        if isinstance(tc_node, list):
                            for ck, cv in tc_node:
                                if ck:
                                    rgb = parse_color_tuple(cv)
                                    if rgb:
                                        tcs[ck] = rgb
                        fonts[name] = {
                            "path": path.replace("//", "/") if path else f"gfx/fonts/{name}",
                            "textcolors": tcs,
                        }
    return sprites, fonts, texticon_map


def load_gui_containers(target_gui, roots):
    """Load containers & scrollbars from target_gui plus core.gui and economy.gui fallbacks."""
    containers = {}
    scrollbars = {}
    files = []
    # Load core.gui first (vanilla then mod) for scrollbars
    for root in reversed(roots):
        if root:
            cg = os.path.join(root, "interface", "core.gui")
            if os.path.isfile(cg):
                files.append(cg)
    # Also load sibling .gui files in mod interface dir for shared entry_containers
    if roots and roots[0]:
        iface = os.path.join(roots[0], "interface")
        for extra in ("economy.gui", "economy_window.gui"):
            ep = os.path.join(iface, extra)
            if os.path.isfile(ep) and os.path.abspath(ep) != os.path.abspath(target_gui):
                files.append(ep)
    files.append(os.path.abspath(target_gui))

    for gp in files:
        try:
            with open(gp, "r", encoding="utf-8-sig", errors="ignore") as f:
                tree, _ = parse_block(tokenize(f.read()))
        except OSError:
            continue
        for k, v in tree:
            if k and k.lower() == "guitypes" and isinstance(v, list):
                for ck, cv in v:
                    if not ck or not isinstance(cv, list):
                        continue
                    ckl = ck.lower()
                    nm = get_prop(cv, "name")
                    if not nm:
                        continue
                    if ckl == "containerwindowtype":
                        containers[nm] = cv
                    elif ckl in ("extendedscrollbartype", "scrollbartype"):
                        scrollbars[nm] = cv
    return containers, scrollbars


def load_scripted_gui_meta(mod_dir):
    """Parse common/scripted_guis/*.txt for gridbox entry_containers and parent_window_name chains."""
    grid_map = {}
    parent_map = {}  # window_name -> (sg_name, parent_window_name)
    sg_dir = os.path.join(mod_dir, "common", "scripted_guis")
    if not os.path.isdir(sg_dir):
        return grid_map, parent_map
    for p in sorted(glob.glob(os.path.join(sg_dir, "*.txt"))):
        try:
            with open(p, "r", encoding="utf-8-sig", errors="ignore") as f:
                tree, _ = parse_block(tokenize(f.read()))
        except OSError:
            continue
        for k, v in tree:
            if k and k.lower() == "scripted_gui" and isinstance(v, list):
                for sg_name, sg_body in v:
                    if not isinstance(sg_body, list):
                        continue
                    wn = get_prop(sg_body, "window_name")
                    pwn = get_prop(sg_body, "parent_window_name")
                    if wn and pwn:
                        parent_map[wn] = (sg_name, pwn)
                    dl = get_prop(sg_body, "dynamic_lists")
                    if isinstance(dl, list):
                        for gname, gbody in dl:
                            if gname and isinstance(gbody, list):
                                ec = get_prop(gbody, "entry_container")
                                if ec:
                                    grid_map[gname] = ec
    return grid_map, parent_map


def load_localisation(roots):
    loc = {}
    ordered_roots = [r for r in reversed(roots) if r]
    for root in ordered_roots:
        loc_dir = os.path.join(root, "localisation", "english")
        if not os.path.isdir(loc_dir):
            continue
        for yml in sorted(glob.glob(os.path.join(loc_dir, "**", "*.yml"), recursive=True)):
            try:
                with open(yml, "r", encoding="utf-8-sig", errors="ignore") as f:
                    for line in f:
                        m = re.match(r'^\s*([A-Za-z0-9_.\-]+):\d*\s*"(.*)"\s*$', line)
                        if m:
                            loc[m.group(1)] = m.group(2)
            except OSError:
                continue
    return loc


# --- Real HOI4 BMFont + Texticon Renderer ---
class BMFont:
    def __init__(self, fnt_path, pages, line_height, base, chars, kernings, textcolors):
        self.fnt_path = fnt_path
        self.pages = pages
        self.line_height = line_height
        self.base = base
        self.chars = chars
        self.kernings = kernings
        self.textcolors = textcolors
        self._tinted_cache = {}

    @staticmethod
    def load(font_name, font_info, roots):
        rel = font_info["path"]
        fnt_rel = rel if rel.lower().endswith(".fnt") else rel + ".fnt"
        fnt_path = resolve_asset(fnt_rel, roots)
        if not fnt_path:
            return None
        fnt_dir = os.path.dirname(fnt_path)
        stem = os.path.splitext(os.path.basename(fnt_path))[0]

        line_height = 16
        base = 12
        page_files = {}
        chars = {}
        kernings = {}

        with open(fnt_path, "r", encoding="utf-8-sig", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line.startswith("common "):
                    m = re.search(r"lineHeight=(\d+)", line)
                    if m:
                        line_height = int(m.group(1))
                    m = re.search(r"base=(\d+)", line)
                    if m:
                        base = int(m.group(1))
                elif line.startswith("page "):
                    pm = re.search(r"id=(\d+)", line)
                    fm = re.search(r'file="([^"]+)"', line)
                    if pm and fm:
                        page_files[int(pm.group(1))] = fm.group(1)
                elif line.startswith("char "):
                    kv = {k: int(v) for k, v in re.findall(r"(\w+)=(-?\d+)", line)}
                    if "id" in kv:
                        chars[kv["id"]] = kv
                elif line.startswith("kerning "):
                    kv = {k: int(v) for k, v in re.findall(r"(\w+)=(-?\d+)", line)}
                    if "first" in kv and "second" in kv and "amount" in kv:
                        kernings[(kv["first"], kv["second"])] = kv["amount"]

        if not page_files:
            page_files[0] = stem + ".dds"

        pages = {}
        for pid, fname in page_files.items():
            candidates = [
                os.path.join(fnt_dir, fname),
                os.path.join(fnt_dir, stem + ".dds"),
                os.path.join(fnt_dir, stem + ".tga"),
                os.path.join(fnt_dir, stem + ".png"),
            ]
            for r in roots:
                if r:
                    candidates.append(os.path.join(r, "gfx", "fonts", fname))
                    candidates.append(os.path.join(r, "gfx", "fonts", stem + ".dds"))
                    candidates.append(os.path.join(r, "gfx", "fonts", stem + ".tga"))
            img = None
            for cand in candidates:
                if os.path.isfile(cand):
                    try:
                        img = Image.open(cand).convert("RGBA")
                        break
                    except OSError:
                        pass
            if img is not None:
                pages[pid] = img

        if not pages:
            return None
        return BMFont(fnt_path, pages, line_height, base, chars, kernings, font_info["textcolors"])

    def _glyph_tinted(self, cid, rgb):
        key = (cid, rgb)
        if key in self._tinted_cache:
            return self._tinted_cache[key]
        ch = self.chars.get(cid)
        if not ch:
            return None
        page = self.pages.get(ch.get("page", 0))
        if page is None or ch["width"] <= 0 or ch["height"] <= 0:
            return None
        crop = page.crop((ch["x"], ch["y"], ch["x"] + ch["width"], ch["y"] + ch["height"]))
        if rgb != (255, 255, 255):
            r_band, g_band, b_band, a_band = crop.split()
            tr, tg, tb = rgb[:3]
            r_band = r_band.point(lambda p: (p * tr) // 255)
            g_band = g_band.point(lambda p: (p * tg) // 255)
            b_band = b_band.point(lambda p: (p * tb) // 255)
            crop = Image.merge("RGBA", (r_band, g_band, b_band, a_band))
        self._tinted_cache[key] = crop
        return crop

    def tokenize_rich(self, text, default_rgb, texticon_resolver):
        """Parse HOI4 text into tokens: ('char', ch, rgb) or ('icon', PIL.Image)."""
        out = []
        cur_rgb = default_rgb
        i, n = 0, len(text)
        while i < n:
            c = text[i]
            if c == "§" and i + 1 < n:
                code = text[i + 1]
                if code == "!":
                    cur_rgb = default_rgb
                elif code in self.textcolors:
                    cur_rgb = self.textcolors[code]
                i += 2
                continue
            if c == "£":
                # ££ escapes literal £
                if i + 1 < n and text[i + 1] == "£":
                    out.append(("char", "£", cur_rgb))
                    i += 2
                    continue
                # £sprite_name or £sprite_name|frame
                m = re.match(r"£([A-Za-z0-9_]+)(?:\|(\d+))?", text[i:])
                if m and texticon_resolver is not None:
                    ic = texticon_resolver(m.group(1), int(m.group(2)) if m.group(2) else 1)
                    if ic is not None:
                        out.append(("icon", ic))
                        i += len(m.group(0))
                        continue
                # Bare £ with default currency icon fallback
                if texticon_resolver is not None:
                    ic = texticon_resolver("currency_texticons", 2)
                    if ic is not None:
                        out.append(("icon", ic))
                        i += 1
                        continue
            out.append(("char", c, cur_rgb))
            i += 1
        return out

    def measure_tokens(self, tokens):
        w = 0
        prev = None
        for tok in tokens:
            if tok[0] == "icon":
                w += tok[1].size[0] + 1
                prev = None
            else:
                cid = ord(tok[1])
                ch = self.chars.get(cid) or self.chars.get(ord(" "))
                if not ch:
                    continue
                if prev is not None:
                    w += self.kernings.get((prev, cid), 0)
                w += ch["xadvance"]
                prev = cid
        return w

    def measure_rich(self, text, texticon_resolver=None):
        return self.measure_tokens(self.tokenize_rich(text, (255, 255, 255), texticon_resolver))

    def truncate_tokens(self, tokens, max_width):
        if self.measure_tokens(tokens) <= max_width:
            return tokens, False
        ell = [("char", ".", (255, 255, 255))] * 3
        ell_w = self.measure_tokens(ell)
        budget = max(0, max_width - ell_w)
        out = []
        cur_w = 0
        prev = None
        last_rgb = (255, 255, 255)
        for tok in tokens:
            if tok[0] == "icon":
                adv = tok[1].size[0] + 1
                if cur_w + adv > budget:
                    break
                cur_w += adv
                out.append(tok)
                prev = None
            else:
                cid = ord(tok[1])
                last_rgb = tok[2]
                ch = self.chars.get(cid) or self.chars.get(ord(" "))
                kern = self.kernings.get((prev, cid), 0) if prev is not None else 0
                adv = (ch["xadvance"] if ch else 0) + kern
                if cur_w + adv > budget:
                    break
                cur_w += adv
                out.append(tok)
                prev = cid
        out.extend([("char", ".", last_rgb)] * 3)
        return out, True

    def wrap_rich(self, text, max_width, default_rgb, texticon_resolver):
        lines = []
        for para in text.replace("\\n", "\n").split("\n"):
            words = para.split(" ")
            cur = ""
            active_color = ""
            for w in words:
                cand = (cur + " " + w).strip() if cur else w
                if self.measure_rich(cand, texticon_resolver) <= max_width or not cur:
                    cur = cand
                else:
                    lines.append(self.tokenize_rich(cur, default_rgb, texticon_resolver))
                    codes = re.findall(r"§.", cur)
                    if codes:
                        active_color = "" if codes[-1] == "§!" else codes[-1]
                    cur = (active_color + w) if active_color else w
            lines.append(self.tokenize_rich(cur, default_rgb, texticon_resolver))
        return lines

    def draw_tokens(self, target_img, x, y, tokens):
        cx = int(x)
        cy = int(y)
        prev = None
        for tok in tokens:
            if tok[0] == "icon":
                ic = tok[1]
                iw, ih = ic.size
                iy = cy + max(0, (self.line_height - ih) // 2)
                composite_clipped(target_img, ic, (cx, iy))
                cx += iw + 1
                prev = None
            else:
                c, rgb = tok[1], tok[2]
                cid = ord(c)
                ch = self.chars.get(cid)
                if not ch:
                    sp = self.chars.get(ord(" "))
                    cx += sp["xadvance"] if sp else 4
                    prev = None
                    continue
                if prev is not None:
                    cx += self.kernings.get((prev, cid), 0)
                glyph = self._glyph_tinted(cid, rgb)
                if glyph is not None:
                    composite_clipped(target_img, glyph, (cx + ch["xoffset"], cy + ch["yoffset"]))
                cx += ch["xadvance"]
                prev = cid


# --- Image Composition Helpers ---
def composite_clipped(dst, src, pos, clip_rect=None):
    """Alpha-composite src onto dst at pos=(x, y), safely clipping to dst and optional clip_rect."""
    x, y = int(pos[0]), int(pos[1])
    sw, sh = src.size
    dw, dh = dst.size
    cx0, cy0, cx1, cy1 = clip_rect if clip_rect else (0, 0, dw, dh)
    cx0, cy0 = max(0, cx0), max(0, cy0)
    cx1, cy1 = min(dw, cx1), min(dh, cy1)
    x0 = max(x, cx0)
    y0 = max(y, cy0)
    x1 = min(x + sw, cx1)
    y1 = min(y + sh, cy1)
    if x1 <= x0 or y1 <= y0:
        return
    sub = src.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    dst.alpha_composite(sub, (x0, y0))


def render_9slice(im, bx, by, w, h):
    w, h = max(1, int(w)), max(1, int(h))
    sw, sh = im.size
    bx = min(bx, sw // 2, w // 2)
    by = min(by, sh // 2, h // 2)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if bx > 0 and by > 0:
        out.paste(im.crop((0, 0, bx, by)), (0, 0))
        out.paste(im.crop((sw - bx, 0, sw, by)), (w - bx, 0))
        out.paste(im.crop((0, sh - by, bx, sh)), (0, h - by))
        out.paste(im.crop((sw - bx, sh - by, sw, sh)), (w - bx, h - by))
    mw, mh = w - 2 * bx, h - 2 * by
    if mw > 0 and by > 0:
        out.paste(im.crop((bx, 0, sw - bx, by)).resize((mw, by)), (bx, 0))
        out.paste(im.crop((bx, sh - by, sw - bx, sh)).resize((mw, by)), (bx, h - by))
    if mh > 0 and bx > 0:
        out.paste(im.crop((0, by, bx, sh - by)).resize((bx, mh)), (0, by))
        out.paste(im.crop((sw - bx, by, sw, sh - by)).resize((bx, mh)), (w - bx, by))
    if mw > 0 and mh > 0:
        out.paste(im.crop((bx, by, sw - bx, sh - by)).resize((mw, mh)), (bx, by))
    return out


def resolve_dim(val, parent_dim, pos):
    if val is None:
        return 0
    s = str(val)
    if s.endswith("%%"):
        return max(0, int(parent_dim * (float(s[:-2]) / 100.0) - pos))
    if s.endswith("%"):
        return max(0, int(parent_dim * (float(s[:-1]) / 100.0)))
    v = int(float(s))
    if v < 0:
        return max(0, parent_dim - pos + v)
    return v


def apply_origo(ax, ay, cw, ch, origo):
    o = (origo or "upper_left").lower()
    if o == "center":
        return ax - cw // 2, ay - ch // 2
    if o == "upper_right":
        return ax - cw, ay
    if o == "lower_left":
        return ax, ay - ch
    if o == "lower_right":
        return ax - cw, ay - ch
    if o == "center_up":
        return ax - cw // 2, ay
    if o == "center_down":
        return ax - cw // 2, ay - ch
    return ax, ay


def main():
    ap = argparse.ArgumentParser(description="Lint and render pixel-accurate HOI4 GUI previews.")
    ap.add_argument("--mod-dir", default="toi", help="Path to mod root (default: toi)")
    ap.add_argument("--game-dir", default=None, help="Path to vanilla HOI4 install (auto-detected)")
    ap.add_argument("--gui", required=True, help="Path to .gui file to parse")
    ap.add_argument("--window", required=True, help="Root containerWindowType name")
    ap.add_argument("--child", action="append", default=[], help="Attached child containerWindowType name(s)")
    ap.add_argument("--hide", default="", help="Comma-separated widget names to hide in preview")
    ap.add_argument("--list", action="append", default=[], dest="lists",
                    help="Populate dynamic gridboxtype: name=count or name=entry_container:count")
    ap.add_argument("--screen", default="1920x1080", help="Simulated screen size WxH (default: 1920x1080)")
    ap.add_argument("--sample-json", default=None, help="Optional JSON with loc overrides, __lists__, __bars__, __sprites__, __pies__")
    ap.add_argument("--out", default="hoi4_gui_preview.png", help="Output PNG path")
    ap.add_argument("--lint-only", action="store_true", help="Run linter only, skip PNG output")
    ap.add_argument("--debug-boxes", action="store_true", help="Overlay widget bounding boxes")
    args = ap.parse_args()

    mod_dir = os.path.abspath(args.mod_dir)
    game_dir = find_game_dir(args.game_dir)
    roots = [mod_dir] + ([game_dir] if game_dir else [])

    sprites, font_defs, texticon_map = load_gfx_registry(roots)
    containers, scrollbars = load_gui_containers(args.gui, roots)
    sg_grid_map, sg_parent_map = load_scripted_gui_meta(mod_dir)
    loc = load_localisation(roots)

    sample_cfg = {}
    if args.sample_json and os.path.isfile(args.sample_json):
        with open(args.sample_json, "r", encoding="utf-8-sig") as f:
            sample_cfg = json.load(f)

    sample_values = {k: v for k, v in sample_cfg.items() if not k.startswith("__")}
    sample_lists = dict(sample_cfg.get("__lists__", {}))
    sample_bars = dict(sample_cfg.get("__bars__", {}))
    sample_sprites = dict(sample_cfg.get("__sprites__", {}))
    sample_pies = dict(sample_cfg.get("__pies__", {}))

    # Merge --list CLI args
    for lspec in args.lists:
        if "=" not in lspec:
            continue
        gname, val = lspec.split("=", 1)
        if ":" in val:
            ec, cnt = val.rsplit(":", 1)
            sample_lists[gname] = {"entry_container": ec, "count": int(cnt)}
        else:
            sample_lists[gname] = {"count": int(val)}

    for req in [args.window] + args.child:
        if req not in containers:
            print(f"ERROR: containerWindowType '{req}' not found in {args.gui}", file=sys.stderr)
            sys.exit(2)

    bmfont_cache = {}
    def get_bmfont(name):
        if name in bmfont_cache:
            return bmfont_cache[name]
        info = font_defs.get(name)
        bf = BMFont.load(name, info, roots) if info else None
        bmfont_cache[name] = bf
        return bf

    tex_cache = {}
    def load_tex(sp_name):
        if sp_name in tex_cache:
            return tex_cache[sp_name]
        info = sprites.get(sp_name)
        if not info:
            return None
        if info["type"] == "progressbartype":
            im1 = Image.open(resolve_asset(info["texture1"], roots)).convert("RGBA") if resolve_asset(info["texture1"], roots) else None
            im2 = Image.open(resolve_asset(info["texture2"], roots)).convert("RGBA") if resolve_asset(info["texture2"], roots) else None
            tex_cache[sp_name] = ((im1, im2), info)
            return tex_cache[sp_name]
        if not info["texture"]:
            return None
        p = resolve_asset(info["texture"], roots)
        if not p:
            return None
        im = Image.open(p).convert("RGBA")
        tex_cache[sp_name] = (im, info)
        return tex_cache[sp_name]

    texticon_cache = {}
    def resolve_texticon(name, frame=1):
        key = (name.lower(), frame)
        if key in texticon_cache:
            return texticon_cache[key]
        sp_name = texticon_map.get(name.lower())
        if not sp_name:
            texticon_cache[key] = None
            return None
        t = load_tex(sp_name)
        if not t or t[1]["type"] == "progressbartype":
            texticon_cache[key] = None
            return None
        im, info = t
        nof = info["frames"]
        fw = im.size[0] // nof
        fr = max(1, min(nof, frame))
        crop = im.crop(((fr - 1) * fw, 0, fr * fw, im.size[1]))
        texticon_cache[key] = crop
        return crop

    # Expand __pies__ shorthand into sample_sprites for pie0..pie99
    for prefix, slices in sample_pies.items():
        idx = 0
        for sp, count in slices:
            for _ in range(int(count)):
                if idx < 100:
                    sample_sprites[f"{prefix}{idx}"] = sp
                    idx += 1

    # --- Lint ---
    errors = []
    warnings = []
    for req in [args.window] + args.child:
        if req in sg_parent_map:
            sg_nm, pwn = sg_parent_map[req]
            if pwn in sg_parent_map:
                p_sg, gpwn = sg_parent_map[pwn]
                errors.append(
                    f"CHAINED parent_window_name: scripted_gui '{sg_nm}' ({req}) attaches to '{pwn}', "
                    f"which itself attaches to '{gpwn}' via '{p_sg}'. HOI4 cannot chain parent_window_name; "
                    f"attach '{sg_nm}' directly to '{gpwn}'."
                )
    def lint_node(node, seen, root_name):
        for k, v in node:
            if not k or not isinstance(v, list):
                continue
            kl = k.lower()
            if kl in ("containerwindowtype", "buttontype", "icontype", "instanttextboxtype", "gridboxtype", "progressbartype"):
                nm = get_prop(v, "name")
                if nm:
                    if nm in seen:
                        errors.append(f"DUPLICATE NAME in {root_name}: {nm}")
                    seen.add(nm)
                sp = get_prop(v, "quadTextureSprite") or get_prop(v, "spriteType")
                if sp and sp not in sprites:
                    errors.append(f"MISSING SPRITE in {nm}: {sp}")
                fn = get_prop(v, "font") or get_prop(v, "buttonFont")
                if fn and fn not in font_defs:
                    errors.append(f"MISSING FONT in {nm}: {fn}")
                if kl == "gridboxtype" and not get_prop(v, "format"):
                    warnings.append(f"GRIDBOX DEFAULT CENTER in {nm}: no format= specified (defaults to CENTER)")
                if kl == "containerwindowtype":
                    lint_node(v, seen, root_name)
            elif kl == "background":
                sp = get_prop(v, "quadTextureSprite") or get_prop(v, "spriteType")
                if sp and sp not in sprites:
                    errors.append(f"MISSING BG SPRITE in {root_name}: {sp}")

    for cname in [args.window] + args.child:
        lint_node(containers[cname], set(), cname)

    sw_str, sh_str = args.screen.lower().split("x")
    screen_w, screen_h = int(sw_str), int(sh_str)

    root_node = containers[args.window]
    rpos = get_prop(root_node, "show_position") or get_prop(root_node, "position") or []
    rpos_x = int(float(get_prop(rpos, "x", 0)))
    rpos_y = int(float(get_prop(rpos, "y", 0)))
    rsz = get_prop(root_node, "size") or []
    win_w = resolve_dim(get_prop(rsz, "width", 772), screen_w, max(0, rpos_x))
    win_h = resolve_dim(get_prop(rsz, "height", screen_h), screen_h, max(0, rpos_y))

    hidden = {x.strip() for x in args.hide.split(",") if x.strip()}
    canvas = Image.new("RGBA", (win_w, win_h), (16, 20, 18, 255))

    def resolve_text(key, local_overrides=None):
        if local_overrides and key in local_overrides:
            raw = local_overrides[key]
        elif key in sample_values:
            raw = sample_values[key]
        else:
            raw = loc.get(key, key)
        raw = raw.replace("[GetCurrencyTextIcon]", "£currency_texticons|2")
        return raw

    def render_progressbar(sp_name, ratio, target_size=None):
        t = load_tex(sp_name)
        if not t:
            return None
        (im1, im2), info = t
        bw, bh = info["size"]
        if target_size and target_size[0] > 0 and target_size[1] > 0:
            bw, bh = target_size
        if bw <= 0 and im2 is not None:
            bw, bh = im2.size
        if bw <= 0:
            bw, bh = 100, 12
        out = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        ratio = max(0.0, min(1.0, float(ratio)))
        if im2 is not None:
            bg = im2.resize((bw, bh)) if im2.size != (bw, bh) else im2
            out.alpha_composite(bg, (0, 0))
        elif info["colortwo"]:
            c2 = info["colortwo"] if len(info["colortwo"]) == 4 else info["colortwo"] + (255,)
            if c2[3] > 0:
                ImageDraw.Draw(out).rectangle([0, 0, bw - 1, bh - 1], fill=c2)
        fw = int(round(bw * ratio))
        if fw > 0:
            if im1 is not None:
                fg = im1.resize((bw, bh)) if im1.size != (bw, bh) else im1
                out.alpha_composite(fg.crop((0, 0, fw, bh)), (0, 0))
            elif info["color"]:
                c1 = info["color"] if len(info["color"]) == 4 else info["color"] + (255,)
                if c1[3] > 0:
                    ImageDraw.Draw(out).rectangle([0, 0, fw - 1, bh - 1], fill=c1)
        return out

    def draw_scrollbar_widget(dst, sb_name, ax, ay, cw, ch, ml, mt, mr, mb, horizontal, clip_rect):
        sb = scrollbars.get(sb_name)
        if not sb:
            return
        sz = get_prop(sb, "size") or []
        sb_w = int(float(get_prop(sz, "width", 18)))
        sb_h = int(float(get_prop(sz, "height", 18)))
        sb_pos = get_prop(sb, "position") or []
        sb_px = int(float(get_prop(sb_pos, "x", 0)))
        sb_py = int(float(get_prop(sb_pos, "y", 0)))
        bg_node = get_prop(sb, "background")
        tr_node = get_prop(sb, "track")
        sl_node = get_prop(sb, "slider")
        dec_node = get_prop(sb, "decreaseButton")
        inc_node = get_prop(sb, "increaseButton")

        def blit_sp(node, x, y, w=None, h=None):
            if not isinstance(node, list):
                return None
            sp = get_prop(node, "quadTextureSprite") or get_prop(node, "spriteType")
            t = load_tex(sp)
            if not t or t[1]["type"] == "progressbartype":
                return None
            im, info = t
            nof = info["frames"]
            fw = im.size[0] // nof
            crop = im.crop((0, 0, fw, im.size[1]))
            if w and h:
                if info["type"] == "corneredtilespritetype":
                    bx, by = info["border"]
                    crop = render_9slice(crop, bx, by, w, h)
                else:
                    crop = crop.resize((max(1, int(w)), max(1, int(h))))
            composite_clipped(dst, crop, (x, y), clip_rect)
            return crop.size

        if horizontal:
            sx = ax + ml
            vw = max(16, cw - ml - mr)
            sy = ay + ch - sb_h + sb_py
            blit_sp(bg_node, sx, sy, vw, sb_h)
            blit_sp(tr_node, sx + 16, sy + 3, max(8, vw - 32), max(6, sb_h - 6))
            blit_sp(dec_node, sx + 2, sy + 1)
            blit_sp(inc_node, sx + vw - 18, sy + 1)
            blit_sp(sl_node, sx + 22, sy)
        else:
            sx = ax + cw - sb_w + sb_px
            sy = ay + mt
            vh = max(16, ch - mt - mb)
            blit_sp(bg_node, sx, sy, sb_w, vh)
            blit_sp(tr_node, sx + 3, sy + 16, max(6, sb_w - 6), max(8, vh - 32))
            blit_sp(dec_node, sx + 1, sy + 2)
            blit_sp(inc_node, sx + 1, sy + vh - 18)
            blit_sp(sl_node, sx, sy + 22)

    def draw_text_widget(dst, ax, ay, v, clip_rect, local_overrides=None, default_rgb=(255, 255, 255)):
        cnm = get_prop(v, "name", "")
        p2 = get_prop(v, "position") or []
        tx = ax + int(float(get_prop(p2, "x", 0)))
        ty = ay + int(float(get_prop(p2, "y", 0)))
        mw = int(float(get_prop(v, "maxWidth", 200)))
        mh = int(float(get_prop(v, "maxHeight", 24)))
        fmt = (get_prop(v, "format") or "left").lower()
        valign = (get_prop(v, "vertical_alignment") or "top").lower()
        fixed = (get_prop(v, "fixedsize") or "no").lower() == "yes"
        tkey = get_prop(v, "text", "")
        txt = resolve_text(tkey, local_overrides)
        if local_overrides and cnm in local_overrides and isinstance(local_overrides[cnm], str):
            txt = local_overrides[cnm]
        fname = get_prop(v, "font", "hoi_16mbs")
        bf = get_bmfont(fname)

        if bf:
            if fixed:
                toks = bf.tokenize_rich(txt, default_rgb, resolve_texticon)
                disp, was_trunc = bf.truncate_tokens(toks, mw)
                if was_trunc:
                    plain = re.sub(r"§.", "", txt)
                    warnings.append(f"TRUNCATED (fixedsize=yes) in {cnm}: '{plain}' > maxWidth={mw}px")
                lines = [disp]
            else:
                lines = bf.wrap_rich(txt, mw, default_rgb, resolve_texticon)
                if len(lines) * bf.line_height > mh + 4:
                    warnings.append(f"OVERFLOW HEIGHT in {cnm}: {len(lines)} lines ({len(lines)*bf.line_height}px) > maxHeight={mh}px")
            total_h = len(lines) * bf.line_height
            y_start = ty + max(0, (mh - total_h) // 2) if valign == "center" else ty
            if clip_rect:
                x0, y0, x1, y1 = clip_rect
                if x1 > x0 and y1 > y0:
                    tmp = Image.new("RGBA", dst.size, (0, 0, 0, 0))
                    for li, ln_toks in enumerate(lines):
                        tw = bf.measure_tokens(ln_toks)
                        if fmt == "right":
                            dx = tx + mw - tw
                        elif fmt in ("center", "centre"):
                            dx = tx + (mw - tw) // 2
                        else:
                            dx = tx
                        bf.draw_tokens(tmp, dx, y_start + li * bf.line_height, ln_toks)
                    cropped = tmp.crop((x0, y0, x1, y1))
                    dst.alpha_composite(cropped, (x0, y0))
            else:
                for li, ln_toks in enumerate(lines):
                    tw = bf.measure_tokens(ln_toks)
                    if fmt == "right":
                        dx = tx + mw - tw
                    elif fmt in ("center", "centre"):
                        dx = tx + (mw - tw) // 2
                    else:
                        dx = tx
                    bf.draw_tokens(dst, dx, y_start + li * bf.line_height, ln_toks)
        else:
            ImageDraw.Draw(dst).text((tx, ty), re.sub(r"§.", "", txt), font=ImageFont.load_default(), fill=default_rgb)

        if args.debug_boxes:
            ImageDraw.Draw(dst).rectangle([tx, ty, tx + mw, ty + mh], outline=(0, 200, 255, 160))

    def draw_node(dst, node, px, py, pw, ph, clip_rect=None, is_root=False, scale_acc=1.0, local_overrides=None):
        nm = get_prop(node, "name", "")
        if nm in hidden:
            return 0, 0
        node_scale = float(get_prop(node, "scale", 1.0))
        eff_scale = scale_acc * node_scale

        if is_root:
            rx, ry = 0, 0
            cw, ch = pw, ph
            ax, ay = px, py
        else:
            pos = get_prop(node, "position") or []
            rx = int(float(get_prop(pos, "x", 0)) * scale_acc)
            ry = int(float(get_prop(pos, "y", 0)) * scale_acc)
            ori = (get_prop(node, "Orientation") or "upper_left").lower()
            origo = get_prop(node, "origo")
            sz = get_prop(node, "size") or []
            if ori == "lower_left":
                ax, ay = px + rx, py + ph + ry
                cw = resolve_dim(get_prop(sz, "width", pw), pw, rx)
                ch = resolve_dim(get_prop(sz, "height", ph), ph, ph + ry)
            elif ori == "upper_right":
                ax, ay = px + pw + rx, py + ry
                cw = resolve_dim(get_prop(sz, "width", 0), pw, 0)
                ch = resolve_dim(get_prop(sz, "height", 0), ph, ry)
            elif ori == "lower_right":
                ax, ay = px + pw + rx, py + ph + ry
                cw = resolve_dim(get_prop(sz, "width", 0), pw, 0)
                ch = resolve_dim(get_prop(sz, "height", 0), ph, ph + ry)
            elif ori == "center":
                ax, ay = px + pw // 2 + rx, py + ph // 2 + ry
                cw = resolve_dim(get_prop(sz, "width", 0), pw, 0)
                ch = resolve_dim(get_prop(sz, "height", 0), ph, 0)
            else:
                ax, ay = px + rx, py + ry
                cw = resolve_dim(get_prop(sz, "width", 0), pw, rx)
                ch = resolve_dim(get_prop(sz, "height", 0), ph, ry)
            ax, ay = apply_origo(ax, ay, cw, ch, origo)

        margin = get_prop(node, "margin") or []
        ml = int(float(get_prop(margin, "left", 0)))
        mt = int(float(get_prop(margin, "top", 0)))
        mr = int(float(get_prop(margin, "right", 0)))
        mb = int(float(get_prop(margin, "bottom", 0)))

        vsb = get_prop(node, "verticalScrollbar")
        hsb = get_prop(node, "horizontalScrollbar")
        clip_flag = (get_prop(node, "clipping") or "").lower()
        has_scroll = bool(vsb or hsb)

        # Background fills full outer size (unclipped by margin)
        for k, v in node:
            if k and k.lower() == "background" and isinstance(v, list):
                sp = get_prop(v, "quadTextureSprite") or get_prop(v, "spriteType")
                t = load_tex(sp)
                if t and t[1]["type"] != "progressbartype":
                    im, info = t
                    if info["type"] == "corneredtilespritetype":
                        bx, by = info["border"]
                        if (cw < 2 * bx or ch < 2 * by) and "gold_line" not in (sp or "").lower() and "transparent" not in (sp or "").lower():
                            warnings.append(f"9-SLICE TOO SMALL in {nm} ({sp}): size={cw}x{ch} < 2*borderSize={2*bx}x{2*by}")
                        rendered = render_9slice(im, bx, by, cw, ch)
                    else:
                        rendered = im
                    composite_clipped(dst, rendered, (ax, ay), clip_rect)

        if args.debug_boxes and cw > 0 and ch > 0:
            ImageDraw.Draw(dst).rectangle([ax, ay, ax + cw - 1, ay + ch - 1], outline=(255, 80, 80, 140))

        # Child clip rect: scrollable containers or explicit clipping=yes clip to inner margin rect
        child_clip = clip_rect
        if (has_scroll or clip_flag == "yes") and cw > 0 and ch > 0:
            inner = (ax + ml, ay + mt, ax + cw - mr, ay + ch - mb)
            if child_clip:
                child_clip = (
                    max(child_clip[0], inner[0]),
                    max(child_clip[1], inner[1]),
                    min(child_clip[2], inner[2]),
                    min(child_clip[3], inner[3]),
                )
            else:
                child_clip = inner

        cx, cy = ax + ml, ay + mt
        max_content_x = cx
        max_content_y = cy
        for k, v in node:
            if not k or not isinstance(v, list):
                continue
            kl = k.lower()
            if kl == "containerwindowtype":
                c_bx, c_by = draw_node(dst, v, cx, cy, cw, ch, clip_rect=child_clip, scale_acc=eff_scale, local_overrides=local_overrides)
                max_content_x = max(max_content_x, c_bx)
                max_content_y = max(max_content_y, c_by)
            elif kl in ("icontype", "progressbartype"):
                cnm = get_prop(v, "name", "")
                if cnm in hidden:
                    continue
                sp = get_prop(v, "quadTextureSprite") or get_prop(v, "spriteType")
                if local_overrides and cnm in local_overrides and isinstance(local_overrides[cnm], dict):
                    sp = local_overrides[cnm].get("sprite", sp)
                elif cnm in sample_sprites:
                    sp = sample_sprites[cnm]
                p2 = get_prop(v, "position") or []
                ix = cx + int(float(get_prop(p2, "x", 0)) * eff_scale)
                iy = cy + int(float(get_prop(p2, "y", 0)) * eff_scale)
                sc = float(get_prop(v, "scale", 1.0)) * eff_scale
                rot = float(get_prop(v, "rotation", 0.0))
                centered = (get_prop(v, "centerPosition") or "no").lower() == "yes"
                fr = int(float(get_prop(v, "frame", 1)))
                t = load_tex(sp)
                if t:
                    raw_im, info = t
                    if info["type"] == "progressbartype":
                        ratio = sample_bars.get(cnm, 0.65)
                        if local_overrides and cnm in local_overrides and isinstance(local_overrides[cnm], (int, float)):
                            ratio = local_overrides[cnm]
                        crop = render_progressbar(sp, ratio)
                    else:
                        nof = info["frames"]
                        fw = raw_im.size[0] // nof
                        fr = max(1, min(nof, fr))
                        crop = raw_im.crop(((fr - 1) * fw, 0, fr * fw, raw_im.size[1]))
                    if crop is not None:
                        if abs(sc - 1.0) > 1e-4:
                            nw = max(1, int(round(crop.size[0] * sc)))
                            nh = max(1, int(round(crop.size[1] * sc)))
                            crop = crop.resize((nw, nh), Image.LANCZOS)
                        if abs(rot) > 1e-5:
                            # HOI4 rotation is in radians (clockwise in screen space = negative PIL angle)
                            deg = -math.degrees(rot)
                            crop = crop.rotate(deg, resample=Image.BICUBIC, expand=True)
                        if centered:
                            ix -= crop.size[0] // 2
                            iy -= crop.size[1] // 2
                        composite_clipped(dst, crop, (ix, iy), child_clip)
            elif kl == "buttontype":
                cnm = get_prop(v, "name", "")
                if cnm in hidden:
                    continue
                if local_overrides and cnm in local_overrides and isinstance(local_overrides[cnm], dict):
                    if local_overrides[cnm].get("visible") is False:
                        continue
                sp = get_prop(v, "quadTextureSprite") or get_prop(v, "spriteType")
                if local_overrides and cnm in local_overrides and isinstance(local_overrides[cnm], dict):
                    sp = local_overrides[cnm].get("sprite", sp)
                elif cnm in sample_sprites:
                    sp = sample_sprites[cnm]
                p2 = get_prop(v, "position") or []
                bx = cx + int(float(get_prop(p2, "x", 0)) * eff_scale)
                by = cy + int(float(get_prop(p2, "y", 0)) * eff_scale)
                raw_sc = float(get_prop(v, "scale", 1.0))
                if abs(raw_sc - 1.0) > 1e-4:
                    warnings.append(f"BUTTONTYPE SCALE IGNORED BY HOI4 in {cnm}: scale={raw_sc} (buttonType renders at native sprite size in-game)")
                sc = eff_scale
                fr = int(float(get_prop(v, "frame", 1)))
                bsz = get_prop(v, "size") or []
                t = load_tex(sp)
                bw, bh = 0, 0
                if t and t[1]["type"] != "progressbartype":
                    im, info = t
                    nof = info["frames"]
                    fw = im.size[0] // nof
                    fr = max(1, min(nof, fr))
                    crop = im.crop(((fr - 1) * fw, 0, fr * fw, im.size[1]))
                    if info["type"] == "corneredtilespritetype" and bsz:
                        tw_b = int(float(get_prop(bsz, "x", get_prop(bsz, "width", crop.size[0]))) * eff_scale)
                        th_b = int(float(get_prop(bsz, "y", get_prop(bsz, "height", crop.size[1]))) * eff_scale)
                        if tw_b > 0 and th_b > 0:
                            b_x, b_y = info["border"]
                            if (tw_b < 2 * b_x or th_b < 2 * b_y) and "transparent" not in (sp or "").lower():
                                warnings.append(f"9-SLICE TOO SMALL in button {cnm} ({sp}): size={tw_b}x{th_b} < 2*borderSize={2*b_x}x{2*b_y}")
                            crop = render_9slice(crop, b_x, b_y, tw_b, th_b)
                    elif abs(sc - 1.0) > 1e-4:
                        crop = crop.resize((max(1, int(crop.size[0] * sc)), max(1, int(crop.size[1] * sc))), Image.LANCZOS)
                    composite_clipped(dst, crop, (bx, by), child_clip)
                    bw, bh = crop.size
                bt = get_prop(v, "buttonText") or get_prop(v, "text")
                if bt:
                    txt = resolve_text(bt, local_overrides)
                    fname = get_prop(v, "buttonFont") or get_prop(v, "font") or "hoi_16mbs"
                    bf = get_bmfont(fname)
                    if bf:
                        toks = bf.tokenize_rich(txt, (255, 255, 255), resolve_texticon)
                        tw = bf.measure_tokens(toks)
                        bf.draw_tokens(dst, bx + (bw - tw) // 2, by + (bh - bf.line_height) // 2, toks)
            elif kl == "gridboxtype":
                gnm = get_prop(v, "name", "")
                p2 = get_prop(v, "position") or []
                gx = cx + int(float(get_prop(p2, "x", 0)) * eff_scale)
                gy = cy + int(float(get_prop(p2, "y", 0)) * eff_scale)
                ss = get_prop(v, "slotsize") or []
                slot_w = int(float(get_prop(ss, "width", 10)))
                slot_h = int(float(get_prop(ss, "height", 30)))
                sz = get_prop(v, "size") or []
                gw = resolve_dim(get_prop(sz, "width", 0), cw, int(float(get_prop(p2, "x", 0))))
                add_horiz = (get_prop(v, "add_horizontal") or "yes").lower() == "yes"
                max_h = int(float(get_prop(v, "max_slots_horizontal", 0)))
                fmt = (get_prop(v, "format") or "CENTER").upper()

                # Special case: TNO line graph gridboxes
                if "graph" in gnm.lower() and gnm not in sample_lists:
                    x0 = gx - (slot_w // 2 if fmt == "CENTER" and gw == 0 else 0)
                    segs = max(10, (gw // slot_w) if (gw > 0 and slot_w > 0) else 40)
                    pts = []
                    for s in range(segs + 1):
                        y_frac = 0.78 - 0.54 * (s / float(segs)) + 0.05 * math.sin(s * 0.65)
                        pts.append((x0 + s * slot_w, gy + int(y_frac * slot_h)))
                    line_col = (133, 235, 143, 255) if "macro" in gnm.lower() else (180, 180, 165, 255)
                    if "debt" in gnm.lower():
                        line_col = (224, 130, 130, 255)
                    elif "budget" in gnm.lower():
                        line_col = (133, 235, 143, 255)
                    ImageDraw.Draw(dst).line(pts, fill=line_col, width=3)
                    continue

                # Populate dynamic list entries if configured or auto-discovered
                lcfg = sample_lists.get(gnm)
                ec_name = None
                items = []
                if isinstance(lcfg, dict):
                    ec_name = lcfg.get("entry_container") or sg_grid_map.get(gnm)
                    if "items" in lcfg and isinstance(lcfg["items"], list):
                        items = lcfg["items"]
                    else:
                        items = [{} for _ in range(int(lcfg.get("count", 0)))]
                elif isinstance(lcfg, list):
                    ec_name = sg_grid_map.get(gnm)
                    items = lcfg
                elif gnm in sg_grid_map:
                    ec_name = sg_grid_map[gnm]
                    items = [{} for _ in range(4)]  # default 4 preview rows for known lists

                if ec_name and ec_name in containers and items:
                    entry_node = containers[ec_name]
                    # Center offset when format=CENTER (HOI4 default)
                    cols = max_h if (add_horiz and max_h > 0) else (len(items) if add_horiz else 1)
                    if fmt == "CENTER":
                        row_px = cols * slot_w
                        if gw > 0:
                            x_base = gx + (gw - row_px) // 2
                        else:
                            x_base = gx if add_horiz else gx - slot_w // 2
                    else:
                        x_base = gx
                    for idx, item_ov in enumerate(items):
                        if add_horiz:
                            if max_h > 0:
                                col, row = idx % max_h, idx // max_h
                            else:
                                col, row = idx, 0
                        else:
                            col, row = 0, idx
                        ex = x_base + col * slot_w
                        ey = gy + row * slot_h
                        ov = item_ov if isinstance(item_ov, dict) else {}
                        draw_node(dst, entry_node, ex, ey, slot_w, slot_h, clip_rect=child_clip, scale_acc=eff_scale, local_overrides=ov)
                        max_content_x = max(max_content_x, ex + slot_w)
                        max_content_y = max(max_content_y, ey + slot_h)
            elif kl == "instanttextboxtype":
                cnm = get_prop(v, "name", "")
                if cnm in hidden:
                    continue
                draw_text_widget(dst, cx, cy, v, child_clip, local_overrides=local_overrides)

        # Draw scrollbars only when content overflows the viewport (matching HOI4)
        if vsb and cw > 0 and ch > 0 and max_content_y > ay + ch - mb + 1:
            draw_scrollbar_widget(dst, vsb, ax, ay, cw, ch, ml, mt, mr, mb, horizontal=False, clip_rect=clip_rect)
        if hsb and cw > 0 and ch > 0 and max_content_x > ax + cw - mr + 1:
            draw_scrollbar_widget(dst, hsb, ax, ay, cw, ch, ml, mt, mr, mb, horizontal=True, clip_rect=clip_rect)

        return (max(ax + cw, max_content_x), max(ay + ch, max_content_y))

    draw_node(canvas, root_node, 0, 0, win_w, win_h, is_root=True)
    for cname in args.child:
        draw_node(canvas, containers[cname], 0, 0, win_w, win_h, is_root=False)

    print(f"Mod dir:  {mod_dir}")
    print(f"Game dir: {game_dir or '(not found; vanilla fallback disabled)'}")
    print(f"Canvas:   {win_w}x{win_h} (screen {screen_w}x{screen_h})")
    print(f"Errors:   {len(errors)}")
    for e in errors:
        print(f"  [ERR]  {e}")
    print(f"Warnings: {len(warnings)}")
    for w in warnings:
        print(f"  [WARN] {w}")

    if not args.lint_only:
        out_dir = os.path.dirname(os.path.abspath(args.out))
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        canvas.save(args.out)
        print(f"Saved:    {os.path.abspath(args.out)}")

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
