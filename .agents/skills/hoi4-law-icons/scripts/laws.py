"""Read EoaNBR's law catalog, scaffold drawings and export checked PNG/DDS pairs."""

import argparse
import io
import re
import runpy
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[2]
MOD = ROOT / "toi"
ICONS = MOD / "gfx/interface/icons/laws"
OUTPUT = ROOT / "output/law-icons"


def catalog():
    """Use the law's own ID, since several different laws share a picture."""
    source = (MOD / "common/ideas/_internal_politics_tokens.txt").read_text(
        encoding="utf-8-sig"
    )
    loc = (
        MOD / "localisation/english/eoanbr/internal_politics_l_english.yml"
    ).read_text(encoding="utf-8-sig")
    labels = dict(re.findall(r'^\s*(law_\w+):\d*\s*"(.+)"', loc, re.MULTILINE))
    sections = re.split(
        r"^\s*(\w+)_tokens\s*=\s*\{", re.sub(r"#[^\n]*", "", source), flags=re.MULTILINE
    )
    groups = {}
    for group, body in zip(sections[1::2], sections[2::2]):
        blocks = re.split(r"^\s*(law_\w+)\s*=\s*\{", body, flags=re.MULTILINE)
        for key, block in zip(blocks[1::2], blocks[2::2]):
            picture = re.search(r"^\s*picture\s*=\s*(\w+)", block, re.MULTILINE)
            title = labels.get(key, key[4:].replace("_", " ").title())
            groups.setdefault(group, {})[key] = (
                title,
                labels.get(key + "_desc", "[No English description]"),
                picture[1] if picture else "[unset]",
            )
    return groups


def sheet(images):
    """Native and half-size inspection on the same neutral backing."""
    cols = min(4, len(images))
    out = Image.new(
        "RGB", (cols * 200, ((len(images) + cols - 1) // cols) * 260), "#2b2e31"
    )
    font = ImageFont.load_default(size=15)
    draw = ImageDraw.Draw(out)
    for i, (title, im) in enumerate(images):
        x, y = 100 + i % cols * 200, i // cols * 260
        out.paste(im, (x - 64, y + 4), im)
        small = im.resize((64, 64), Image.Resampling.LANCZOS)
        out.paste(small, (x - 32, y + 137), small)
        draw.multiline_text(
            (x, y + 210),
            textwrap.fill(title, 22),
            fill="#ebd9bc",
            font=font,
            anchor="ma",
            align="center",
            spacing=1,
        )
    return out


def encode(im, key):
    alpha = im.getchannel("A")
    bounds = alpha.point(lambda a: 255 if a > 12 else 0).getbbox()
    if (
        not bounds
        or 0 in bounds[:2]
        or 128 in bounds[2:]
        or alpha.getextrema()[1] != 255
    ):
        raise ValueError(f"{key} is empty, too faint or touches the canvas edge")
    # Match the single-level, uncompressed BGRA header used by the existing icons.
    buf = io.BytesIO()
    im.save(buf, "DDS")
    buf.seek(28)
    buf.write((1).to_bytes(4, "little"))
    data = buf.getvalue()
    ref = (ICONS / "chiefdom.dds").read_bytes()
    if len(data) != 65664 or data[:32] != ref[:32] or data[76:128] != ref[76:128]:
        raise ValueError(f"{key} has an unexpected DDS layout")
    png = io.BytesIO()
    im.save(png, "PNG")
    for stream in (buf, png):
        with Image.open(stream) as check:
            if (
                check.size != (128, 128)
                or check.mode != "RGBA"
                or check.tobytes() != im.tobytes()
            ):
                raise ValueError(f"{key} failed pixel verification")
    return png.getvalue(), data


def destination(path, replace=False):
    if path.resolve().is_relative_to(MOD.resolve()):
        raise ValueError("Keep design and review output outside toi/")
    if path.exists() and not replace:
        raise FileExistsError(
            f"{path} already exists. Choose another path or use --replace for review output."
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def main():
    groups = catalog()
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("groups", help="list groups and existing DDS counts by law ID")
    for action in ("show", "new", "render", "refs"):
        cmd = sub.add_parser(action)
        if action != "refs":
            cmd.add_argument("group", choices=groups)
            cmd.add_argument(
                "--only",
                nargs="+",
                metavar="LAW",
                help="restrict to one or more law IDs",
            )
        if action in ("new", "render"):
            cmd.add_argument(
                "--design",
                type=Path,
                help="Python design file, defaults to designs/GROUP.py",
            )
        if action in ("refs", "render"):
            cmd.add_argument("--out", type=Path, help="output directory")
            cmd.add_argument(
                "--replace", action="store_true", help="replace existing review files"
            )
    args = parser.parse_args()
    if args.action == "groups":
        for group, items in groups.items():
            count = sum((ICONS / (key[4:] + ".dds")).is_file() for key in items)
            print(f"{group:<36} {count:2}/{len(items):2} matching DDS")
        return
    if args.action == "refs":
        images = [
            (p.stem.replace("_", " ").title(), Image.open(p).convert("RGBA"))
            for p in sorted(ICONS.glob("*.dds"))
        ]
        path = destination((args.out or OUTPUT) / "references.png", args.replace)
        sheet(images).save(path)
        print(path)
        return

    items = groups[args.group]
    if args.only:
        wanted = {"law_" + key.removeprefix("law_") for key in args.only}
        if wanted - items.keys():
            parser.error(
                "Unknown law for this group: "
                + ", ".join(sorted(wanted - items.keys()))
            )
        items = {k: v for k, v in items.items() if k in wanted}
    if args.action == "show":
        for key, (title, desc, picture) in items.items():
            status = "present" if (ICONS / (key[4:] + ".dds")).is_file() else "missing"
            print(f"{key} ({title})  DDS by ID {status}  picture = {picture}\n  {desc}")
        return
    design = args.design or SKILL / "designs" / (args.group + ".py")
    if args.action == "new":
        if design.exists():
            parser.error(
                f"Edit the existing design at {design} or specify another --design path."
            )
        with destination(design).open("x", encoding="utf-8") as f:
            f.write("from bronze import P, bead, line, mark, oval, place, star\n")
            for key, (title, desc, _) in items.items():
                f.write(
                    f"\n\n# {title} - {desc}\ndef {key}():\n    raise NotImplementedError('{key}')\n"
                )
        print(design)
        return

    import bronze

    if not design.is_file():
        parser.error(f"No design at {design}. Use new and draw the laws first.")
    drawings = runpy.run_path(str(design))
    out = args.out or OUTPUT / args.group
    previews = []
    files = {}
    for key, (title, _, _) in items.items():
        if not callable(drawings.get(key)):
            parser.error(
                f"Missing def {key}() in {design}. Use --only for a partial set."
            )
        im = bronze.render(drawings[key])
        png, dds = encode(im, key)
        files[out / (key[4:] + ".png")] = png
        files[out / (key[4:] + ".dds")] = dds
        previews.append((title, im))
    preview = out / "preview.png"
    for path in [*files, preview]:
        destination(path, args.replace)
    proof = sheet(previews)
    for path, data in files.items():
        path.write_bytes(data)
    proof.save(preview)
    print(f"{len(previews)} verified PNG/DDS pairs. Review {preview}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, NotImplementedError) as exc:
        raise SystemExit(str(exc)) from exc
