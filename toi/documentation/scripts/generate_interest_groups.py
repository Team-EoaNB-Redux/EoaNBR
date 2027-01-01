#!/usr/bin/env python3
"""
Turns the interest group design in internal_politics_docs.md into game data.

    python toi/documentation/scripts/generate_interest_groups.py          # write everything
    python toi/documentation/scripts/generate_interest_groups.py --check  # write nothing, exit 1 if a file is out of date

Source of truth: documentation/Planning/internal_politics_docs.md. It reads
    Appendix A (views of each group), Appendix B (traits), Unlocking groups, Example starting traits, Class appeal,
    Default parties,
    Strength (Distribution of Power's weight and voting rights) and Strength modifiers from laws.

It writes
    common/scripted_effects/_internal_politics_ig_data.txt    everything below ig_data_setup, never edited by hand
and only the text between its markers in
    common/scripted_effects/_eoanbr_history_1857.txt          starting traits
    common/ideas/_internal_politics_tokens.txt                strength modifiers of the laws
    common/synchronized_dynamic_tokens/eoanbr_tokens.txt      trait tokens
    localisation/english/eoanbr/internal_politics_l_english.yml   trait and modifier names, and what each trait does
    common/scripted_localisation/internal_politics_scripted_localisation.txt      which of those texts belongs to which trait

If anything in the document doesn't add up (an unknown law, a law listed twice, a trait nobody defined), it lists every
problem and writes nothing. Names are matched to the game's own localisation, so renaming a law there means renaming it
in the document too (a law's token works as its name as well).

Only the standard library is used.
"""
import argparse
import html
import itertools
import math
import pathlib
import re
import sys

TOI = pathlib.Path(__file__).resolve().parents[2]
DOC = TOI / "documentation/Planning/internal_politics_docs.md"
DATA = TOI / "common/scripted_effects/_internal_politics_ig_data.txt"
HISTORY = TOI / "common/scripted_effects/_eoanbr_history_1857.txt"
IDEAS = TOI / "common/ideas/_internal_politics_tokens.txt"
TOKENS = TOI / "common/synchronized_dynamic_tokens/eoanbr_tokens.txt"
CONSTANTS = TOI / "common/scripted_effects/_global_constants.txt"
MODIFIERS = TOI / "common/modifier_definitions/internal_politics_modifiers.txt"
PARTY_TOKENS = TOI / "common/synchronized_dynamic_tokens/parties_tokens.txt"
LOC = TOI / "localisation/english/eoanbr/internal_politics_l_english.yml"
SCRIPTED_LOC = TOI / "common/scripted_localisation/internal_politics_scripted_localisation.txt"

BEGIN, END = "BEGIN GENERATED INTEREST GROUPS", "END GENERATED INTEREST GROUPS"
SOURCE = "documentation/scripts/generate_interest_groups.py"

# Country names used in the starting traits table.
COUNTRIES = {"United States": "USA", "Confederacy": "CSA", "Britain": "ENG", "France": "FRA", "Prussia": "PRS",
             "Russia": "RUS", "Brazil": "BRA"}
CLASSES = {"Peasants": "peasants", "Working class": "working_class", "Middle class": "middle_class", "Upper class": "upper_class"}
# The document has views on the four budget doctrines too, but the game doesn't have them yet, so they are skipped.
DOCTRINES = {"Fiscal Management", "Economic Development", "Sociopolitical Policy", "Military Readiness"}
# "Main religions" in the document is prose, so each religion is listed here. Anything left out has no religion trait.
RELIGIONS = {
    "Catholic": "catholic cruzoob",
    "Orthodox": "orthodox copt",
    "Protestant": "protestant anglican mormon taiping pai_maire candomble rastafari pentecoastal reformed jehovahs_witness "
                  "evangelical other_christian_sect",
    "Sunni": "sunni ibadi ahmadiyya",
    "Shia": "shiite",
    "Hindu": "hindu bhakti ayyavazhi jain",
    "Buddhist": "mahayana gelugpa theravada hoa_hao vajrayana navayana",
    "Confucian": "confucian taoist shen",
    "Shinto": "shinto",
    "Ancestral": "animist shamanist ukonusko tengri other_pagan",
    "Sikh": "sikh",
    "Jewish": "jewish",
}

# The modifiers every group and every type of group has, and how their names on screen start.
GROUP_MODIFIERS = {"_strength_factor": "Strength", "_strength_modifier": "Strength", "_popularity_factor": "Popularity", "_popularity_modifier": "Popularity"}
PARTY_TYPES = {"Big Tent": "pr_big_tent", "Ideological": "pr_ideological", "Institutional": "pr_institutional",
               "Single Issue": "pr_single_issue", "Establishment": "pr_establishment", "Oppositional": "pr_oppositional"}
GROUP_TYPES = {"ig_institutional": "ig_type_institutional", "ig_ideological": "ig_type_ideological"}

errors = []


def error(text):
    errors.append(text)


# ---------------------------------------------------------------- reading

def read(path):
    """The file's text with plain newlines, and how to write it back unchanged."""
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    crlf = "\r\n" in text
    return text.replace("\r\n", "\n"), bom, crlf


def plain(cell):
    return html.unescape(re.sub(r"<[^>]+>", "", cell)).strip()


def key(name):
    """Compares names without caring about capitals, hyphens, spaces, "the" and "and"."""
    return re.sub(r"[^a-z]", "", re.sub(r"\b(the|and)\b", "", name.lower().replace("_", " ")))


def section(doc, title):
    """The text under a heading, up to the next heading of the same or a higher level."""
    m = re.search(rf"^(#+) {re.escape(title)}$", doc, re.M)
    if not m:
        sys.exit(f"{DOC.name}: heading '{title}' not found")
    end = re.search(rf"^#{{1,{len(m[1])}}} ", doc[m.end():], re.M)
    return doc[m.end():m.end() + end.start()] if end else doc[m.end():]


def tables(text):
    """Every table as (column names, rows). Cells keep their HTML."""
    out = []
    for t in re.findall(r"<table.*?</table>", text, re.S):
        rows = [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S) for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S)]
        out.append(([plain(c) for c in rows[0]], rows[1:]))
        for r in rows[1:]:
            if len(r) != len(rows[0]):
                error(f"Row with {len(r)} cells instead of {len(rows[0])}: {plain(r[0])}")
    return out


def number(text):
    return int(text.replace("−", "-").replace("+", ""))


def names(cell):
    return [x.strip() for x in plain(cell).split(",") if x.strip() not in ("", "–", "-")]


def load_loc():
    """token -> name, for laws, law categories, interest groups, techs, traits and parties. The last file wins, as in the game."""
    loc = {}
    for path in sorted((TOI / "localisation/english").rglob("*.yml")):
        text = re.sub(rf"# {BEGIN}.*?# {END}", "", path.read_text(encoding="utf-8-sig", errors="replace"), flags=re.S)
        for k, v in re.findall(r'^\s*((?:law|tech|ig|it|party)_\w+|\w+_tokens):\d*\s*"(.*)"', text, re.M):
            loc[k] = v
    return loc


class Game:
    """What the game's own files define."""

    def __init__(self):
        text = read(CONSTANTS)[0]
        self.categories = {}  # category token -> its laws, in the game's order
        for c, l in re.findall(r"category_law_levels_array@token:(\w+) value = token:(\w+)", text):
            self.categories.setdefault(c, []).append(l)
        loc = load_loc()
        self.loc = loc
        self.category_by_name = {key(loc[c]): c for c in self.categories}
        # By the name on screen or by the token: the document says "Graduated", the game "Graduated Taxation".
        self.law_by_name = {c: {k: l for l in laws for k in (key(loc[l]), key(l[4:]))} for c, laws in self.categories.items()}
        self.group_by_name = {key(v): k for k, v in loc.items() if k.startswith("ig_") and not k.endswith("_desc")}
        self.group_by_name[key("Independence Supporters")] = "ig_independence"
        techs = set()
        for path in (TOI / "common/technologies").glob("*.txt"):
            techs |= set(re.findall(r"^\t{1,2}(tech_\w+)\s*=\s*\{", path.read_text(encoding="utf-8-sig", errors="replace"), re.M))
        self.tech_by_name = {}
        for t in techs:
            m = re.match(r"(?:\[.*?(\d{4})\] *)?(.*)", loc.get(t, ""))
            self.tech_by_name.setdefault(key(m[2]), []).append((t, m[1]))

    def category(self, name, where):
        c = self.category_by_name.get(key(name))
        if not c:
            error(f"{where}: unknown law category '{name}'")
        return c

    def law(self, category, name, where):
        l = self.law_by_name[category].get(key(name))
        if not l:
            error(f"{where}: '{name}' is not a law of {self.loc[category]}")
        return l

    def group(self, name, where):
        g = self.group_by_name.get(key(name))
        if not g:
            error(f"{where}: unknown interest group '{name}'")
        return g

    def tech(self, name, year, where):
        found = self.tech_by_name.get(key(name), [])
        if len(found) != 1:
            error(f"{where}: {'no' if not found else 'more than one'} tech called '{name}'")
            return None
        if year and found[0][1] and found[0][1] != year:
            error(f"{where}: {name} is from {found[0][1]} in the game, not {year}")
        return found[0][0]


# ---------------------------------------------------------------- the document

def load_views(doc, game):
    """group -> category -> law -> view, for every category the group cares about. The same for the policies, which the game doesn't have yet."""
    views, kinds, policies = {}, {}, {}
    everything = {key(c) for c in (game.loc[c] for c in game.categories)}
    for title in ("Institutional", "Ideological", "Contextual"):
        for name, count, body in re.findall(r"<summary><b>(.*?)</b>.*?\((\d+) of \d+ law categories\)</summary>(.*?)</details>",
                                            section(doc, f"Views: {title} groups"), re.S):
            g = game.group(name, "Appendix A")
            if not g:
                continue
            if g in views:
                error(f"Appendix A: {name} is listed twice")
            kinds[g] = title
            views[g], policies[g] = {}, {}
            (head, rows), = tables(body)
            seen = set()
            for row in rows:
                cat_name = plain(row[0])
                if cat_name.removesuffix(" (policy)") in DOCTRINES:
                    policies[g][cat_name.removesuffix(" (policy)")] = {
                        x: number(column) for column, cell in zip(head[1:], row[1:]) for x in names(cell)}
                    continue
                where = f"{name}, {cat_name}"
                c = game.category(cat_name, name)
                if not c:
                    continue
                if c in views[g]:
                    error(f"{where}: listed twice")
                seen.add(key(cat_name))
                view = views[g][c] = {}
                for column, cell in zip(head[1:], row[1:]):
                    for law_name in names(cell):
                        l = game.law(c, law_name, where)
                        if l in view:
                            error(f"{where}: {law_name} is listed twice")
                        elif l:
                            view[l] = number(column)
                for l in game.categories[c]:
                    if l not in view:
                        error(f"{where}: {game.loc[l]} is missing")
                if not any(view.values()):
                    error(f"{where}: every view is 0, so it belongs in the list of indifferent categories")
            if len(views[g]) != int(count):
                error(f"{name}: the heading says {count} categories, the table has {len(views[g])}")
            m = re.search(r"\*\*Indifferent to everything in:\*\*(.*)", body)
            idle = {key(x) for x in m[1].strip().rstrip(".").split(",") if "(policy)" not in x} if m else set()
            for x in everything - seen - idle:
                error(f"{name}: no row for category '{x}', and it isn't in the list of indifferent ones")
            for x in idle & seen:
                error(f"{name}: '{x}' has a row and is in the list of indifferent ones")
            for x in idle - everything:
                error(f"{name}: unknown category '{x}' in the list of indifferent ones")
    return views, kinds, policies


class Trait:
    def __init__(self, name):
        self.name = name
        self.token = "it_" + re.sub(r"[^a-z]+", "_", name.lower().replace("'", "")).strip("_")
        self.views, self.opposites, self.tech, self.factor = {}, [], None, None


def load_traits(doc, game):
    traits = {}
    for head, rows in tables(section(doc, "Appendix B: Trait list")):
        for row in rows:
            cells = dict(zip(head, row))
            t = Trait(plain(cells["Trait"]))
            if t.name in traits:
                error(f"Trait {t.name} is listed twice")
            traits[t.name] = t
            if "Effect" in cells:
                t.factor = {"Moderate": 0.5, "Radical": 1.5}.get(t.name)
                if t.factor is None:
                    error(f"Trait {t.name}: this script doesn't know its effect")
            else:
                for part in re.split(r"<br\s*/?>", re.sub(r"</?p>", "", cells["Views it adds"])):
                    m = re.fullmatch(r"<b>(.*?):</b>\s*(.*)", part.strip())
                    if not m:
                        error(f"Trait {t.name}: can't read '{plain(part)}'")
                        continue
                    if m[1].removesuffix(" (policy)") in DOCTRINES:
                        continue
                    where = f"Trait {t.name}, {m[1]}"
                    c = game.category(m[1], f"Trait {t.name}")
                    if not c:
                        continue
                    view = t.views.setdefault(c, {})
                    for piece in m[2].split(";"):
                        value, laws = piece.strip().split(" ", 1)
                        for law_name in names(laws):
                            l = game.law(c, law_name, where)
                            if l in view:
                                error(f"{where}: {law_name} is listed twice")
                            elif l:
                                view[l] = number(value)
            t.opposites = names(cells.get("Opposite", ""))
            source = plain(cells.get("From", "Start"))
            if source != "Start":
                m = re.match(r"(.*?) \((\d{4})\)", source)
                if m:
                    t.tech = game.tech(m[1], m[2], f"Trait {t.name}")
                else:
                    error(f"Trait {t.name}: can't read 'From: {source}'")
    for t in traits.values():
        for o in t.opposites:
            if o not in traits:
                error(f"Trait {t.name}: unknown opposite '{o}'")
            elif t.name not in traits[o].opposites:
                error(f"Trait {t.name} has {o} as its opposite, but not the other way round")
    return traits


def load_unlocks(doc, game):
    unlocks = {}
    for head, rows in tables(section(doc, "Unlocking groups")):
        if head[:2] != ["Group", "Tech"]:
            continue
        for row in rows:
            g = game.group(plain(row[0]), "Unlocking groups")
            if g:
                unlocks[g] = game.tech(plain(row[1]), plain(row[2]), f"Unlocking groups, {plain(row[0])}")
    return unlocks


def load_appeal(doc, game):
    (head, rows), = tables(section(doc, "Class appeal"))
    appeal = {}
    for row in rows:
        g = game.group(plain(row[0]), "Class appeal")
        for column, cell in zip(head[1:], row[1:]):
            if plain(cell):
                appeal[CLASSES[column], g] = float(plain(cell).replace("½", ".5"))
    # Supernationalists and Independence Supporters: "an appeal of 3 in every class"
    m = re.search(r"\*\*(.*?)\*\* have an appeal of (\d+) in every class", section(doc, "Class appeal"))
    for name in m[1].split(" and "):
        for c in CLASSES.values():
            appeal[c, game.group(name, "Class appeal")] = float(m[2])
    return appeal


def load_power(doc, game):
    """Distribution of Power: law -> (institutional weight, {class: right to vote})"""
    c = "distribution_of_power_tokens"
    power = {}
    for head, rows in tables(section(doc, "Strength")):
        if head[:2] != ["Law", "Weight"]:
            continue
        for row in rows:
            l = game.law(c, plain(row[0]), "Strength")
            power[l] = int(plain(row[1]).rstrip("%")) / 100, {CLASSES[h]: float(plain(x)) for h, x in zip(head[2:], row[2:])}
    for l in game.categories[c]:
        if l not in power:
            error(f"Strength: {game.loc[l]} has no weight")
    return power


def load_law_strength(doc, game):
    """law -> group -> change in strength (0.5 = +50%)"""
    out = {}
    found = tables(section(doc, "Strength modifiers from laws"))
    for (head, rows), c in zip(found, ("governance_principles_tokens", "distribution_of_power_tokens")):
        for row in rows:
            l = game.law(c, plain(row[0]), "Strength modifiers")
            if not l:
                continue
            out[l] = {}
            for piece in names(row[1]) + names(row[2]):
                m = re.fullmatch(r"(.*) ([+−-]\d+)", piece)
                g = game.group(m[1], f"Strength modifiers, {plain(row[0])}") if m else error(f"Strength modifiers: can't read '{piece}'")
                if g in out[l]:
                    error(f"Strength modifiers, {plain(row[0])}: {m[1]} is listed twice")
                if g:
                    out[l][g] = number(m[2]) / 100
        for l in game.categories[c]:
            if l not in out:
                error(f"Strength modifiers: {game.loc[l]} is missing")
    return out


def load_starting_traits(doc, game, traits):
    """tag -> group -> trait names"""
    out = {}
    (_, rows), = tables(section(doc, "Example starting traits"))
    for row in rows:
        country, groups, given = plain(row[0]), names(row[1]), names(row[2])
        if country not in COUNTRIES:
            error(f"Starting traits: add {country}'s tag to COUNTRIES in {pathlib.Path(__file__).name}")
            continue
        for name in groups:
            where = f"Starting traits, {country}, {name}"
            g = game.group(name, where)
            have = out.setdefault(COUNTRIES[country], {}).setdefault(g, [])
            for t in given:
                if t not in traits:
                    error(f"{where}: unknown trait '{t}'")
                elif t in have:
                    error(f"{where}: {t} is listed twice")
                else:
                    have.append(t)
            for t in have:
                for o in traits[t].opposites:
                    if o in have and t < o:
                        error(f"{where}: {t} and {o} are opposites")
    return out


# ---------------------------------------------------------------- writing

def load_parties(doc, game):
    """(token, type, color, root groups) of every default party."""
    known = set()
    for path in TOKENS.parent.glob("*.txt"):
        known |= set(re.findall(r"\b(?:party|color)_\w+", read(path)[0]))
    out, founder = [], {}
    (head, rows), = tables(section(doc, "Default parties"))
    for name, token, kind, color, roots, _ in rows:
        name, token = plain(name), plain(token)
        color = "color_" + plain(color).lower().replace(" ", "_").replace("gray", "grey")
        if plain(kind) not in PARTY_TYPES:
            error(f"Default parties, {name}: unknown type '{plain(kind)}'")
        for x in (token, color):
            if x not in known:
                error(f"Default parties, {name}: {x} isn't a token")
        groups = [game.group(x, f"Default parties, {name}") for x in names(roots) if x != "Leader"]  # "Leader" isn't a group
        for g in groups:
            if g in founder:
                error(f"Default parties: {g} is a root of {founder[g]} and {name}")
            founder[g] = name
        out.append((token, PARTY_TYPES.get(plain(kind)), color, groups))
    return out


def fit(a, b):
    """How well two groups get along, 0 to 100, without traits. a and b are their views by category (see "Fit")."""
    both = set(a) & set(b)
    dot = sum(v * b[c].get(l, 0) for c in both for l, v in a[c].items())
    size = math.sqrt(sum(v * v for c in both for v in a[c].values()) * sum(v * v for c in both for v in b[c].values()))
    return 50 + 50 * (dot / size if size else 0) * min(1, len(both) / 6)


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def emit_data(game, order, kinds, views, traits, unlocks, appeal, power, policies, parties):
    out = [f"# GENERATED by {SOURCE} from documentation/Planning/internal_politics_docs.md",
           "# Do not edit by hand: change the document and run the script again.",
           "#",
           "# Called by government_constants_setup. A \"slot\" is a group's or trait's place in its array, counted from 0.",
           "#   global.ig_array                        every interest group",
           "#   global.ig_slot@token:<group>           its slot",
           "#   global.ig_type@token:<group>           token:ig_type_institutional or token:ig_type_ideological",
           "#   global.ig_tech_unlock@token:<group>    the tech it needs, 0 = none",
           "#   global.ig_categories@token:<group>     the law categories it cares about (array)",
           "#   global.ig_cares@token:<category>^slot  1 if the group cares about that category",
           "#   global.ig_view@token:<law>^slot        its view of the law, -4 to 4",
           "#   global.ig_classes                      the four classes with votes; their order is used by ig_votes",
           "#   global.ig_appeal@token:<class>^slot    how strongly the group attracts the class",
           "#   global.ig_position_weight@token:<law>  Distribution of Power: the weight of institutional position, 0 to 1",
           "#   global.ig_votes@token:<law>^class      Distribution of Power: that class's right to vote, 0 to 1",
           "#   global.trait_array                     every trait",
           "#   global.trait_slot@token:<trait>        its slot",
           "#   global.trait_tech_unlock@token:<trait> the tech it needs, 0 = none",
           "#   global.trait_opposites@token:<trait>   traits it can't be combined with (array)",
           "#   global.trait_categories@token:<trait>  the law categories it adds views on (array)",
           "#   global.trait_view@token:<law>^slot     what the trait adds to its group's view. Only for laws in a category some",
           "#                                          trait covers, so go through trait_categories first",
           "#   global.trait_factor@token:<trait>      what it multiplies the group's own views by, 1 for most",
           "#   global.religion_trait_clergy@token:<religion>, global.religion_trait_moralists@token:<religion>",
           "#   global.ig_fit@token:<group>^slot       how well it gets along with another group, 0 to 100, before traits",
           "#   global.ig_fit_categories@token:<group> what it is compared on: its law categories, and 1 to 4 for the four policies",
           "#   global.ig_dot@<1 to 4>^k               how alike two groups see a policy: their views multiplied and added up, with",
           "#                                          k = slot * 35 + slot. party_constants_setup adds the same for the law categories",
           "#   global.party_array                     the default parties",
           "#   global.party_type@token:<party>, global.party_color@token:<party>, global.party_roots@token:<party> (array)",
           "#   global.ig_root_party@token:<group>     the default party it is a root group of, 0 = none",
           "ig_data_setup = {"]

    def add(depth, text):
        out.append("\t" * depth + text)

    def array(name, items):
        add(1, f"clear_array = {name}")
        for x in items:
            add(1, f"add_to_array = {{ {name} = token:{x} }}")

    def filled(name, size, values):
        add(1, f"resize_array = {{ array = {name} value = 0 size = {size} }}")
        for i, v in values:
            if v:
                add(1, f"set_variable = {{ {name}^{i} = {fmt(v)} }}")

    slot = {g: i for i, g in enumerate(order)}
    add(1, "# Groups")
    array("global.ig_array", order)
    for g in order:
        kind = "institutional" if kinds[g] == "Institutional" or g == "ig_foreign_interests" else "ideological"
        tech = unlocks.get(g)
        add(1, f"set_variable = {{ global.ig_slot@token:{g} = {slot[g]} }}")
        add(1, f"set_variable = {{ global.ig_type@token:{g} = token:ig_type_{kind} }}")
        add(1, f"set_variable = {{ global.ig_tech_unlock@token:{g} = {'token:' + tech if tech else 0} }}")
        array(f"global.ig_categories@token:{g}", [c for c in game.categories if c in views[g]])
    add(1, "# Views")
    for c, laws in game.categories.items():
        filled(f"global.ig_cares@token:{c}", len(order), [(slot[g], 1) for g in order if c in views[g]])
        for l in laws:
            filled(f"global.ig_view@token:{l}", len(order), [(slot[g], views[g][c][l]) for g in order if c in views[g]])
    add(1, "# Class appeal")
    array("global.ig_classes", CLASSES.values())
    for c in CLASSES.values():
        filled(f"global.ig_appeal@token:{c}", len(order), [(slot[g], appeal.get((c, g), 0)) for g in order])
    add(1, "# Distribution of Power")
    for l, (weight, votes) in power.items():
        add(1, f"set_variable = {{ global.ig_position_weight@token:{l} = {fmt(weight)} }}")
        filled(f"global.ig_votes@token:{l}", len(CLASSES), [(i, votes[c]) for i, c in enumerate(CLASSES.values())])
    add(1, "# Traits")
    every = list(traits.values())
    array("global.trait_array", [t.token for t in every])
    for i, t in enumerate(every):
        add(1, f"set_variable = {{ global.trait_slot@token:{t.token} = {i} }}")
        add(1, f"set_variable = {{ global.trait_tech_unlock@token:{t.token} = {'token:' + t.tech if t.tech else 0} }}")
        add(1, f"set_variable = {{ global.trait_factor@token:{t.token} = {fmt(t.factor or 1)} }}")
        array(f"global.trait_opposites@token:{t.token}", [traits[o].token for o in t.opposites])
        array(f"global.trait_categories@token:{t.token}", [c for c in game.categories if c in t.views])
    for c, laws in game.categories.items():
        if any(c in t.views for t in every):
            for l in laws:
                filled(f"global.trait_view@token:{l}", len(every), [(i, t.views.get(c, {}).get(l, 0)) for i, t in enumerate(every)])
    add(1, "# Fit")
    everything = {g: {**views[g], **policies[g]} for g in order}
    doctrines = sorted(DOCTRINES)
    for g in order:
        filled(f"global.ig_fit@token:{g}", len(order), [(slot[h], round(fit(everything[g], everything[h]), 2)) for h in order])
        add(1, f"clear_array = global.ig_fit_categories@token:{g}")
        for i, d in enumerate(doctrines, 1):
            if d in policies[g]:
                add(1, f"add_to_array = {{ global.ig_fit_categories@token:{g} = {i} }}")
    for i, d in enumerate(doctrines, 1):
        have = [g for g in order if d in policies[g]]
        filled(f"global.ig_dot@{i}", len(order) ** 2, [
            (slot[a] * len(order) + slot[b], sum(v * policies[b][d].get(x, 0) for x, v in policies[a][d].items()))
            for a, b in itertools.product(have, have)])
    add(1, "# Default parties")
    array("global.party_array", [p[0] for p in parties])
    for token, kind, color, roots in parties:
        add(1, f"set_variable = {{ global.party_type@token:{token} = token:{kind} }}")
        add(1, f"set_variable = {{ global.party_color@token:{token} = token:{color} }}")
        array(f"global.party_roots@token:{token}", roots)
    for g in order:
        add(1, f"set_variable = {{ global.ig_root_party@token:{g} = {next(('token:' + p[0] for p in parties if g in p[3]), 0)} }}")
    add(1, "# The Overview screen: each party color's place in ig_colors_bar.dds and ig_colors_chip.dds, after the groups, and how many slots of")
    add(1, "# the bar the English name of each party needs")
    for i, path in enumerate(sorted((TOI / "gfx/interface/country_interface/internal_politics/strength_bar").glob("strength_bar_color_*.dds")), 1):
        add(1, f"set_variable = {{ global.party_color_slot@token:{path.stem.removeprefix('strength_bar_')} = {i} }}")
    for token in dict.fromkeys(re.findall(r"(?m)^\s*(party_\w+)", PARTY_TOKENS.read_text(encoding="utf-8-sig"))):
        if token in game.loc:
            add(1, f"set_variable = {{ global.party_label_slots@token:{token} = {math.ceil(len(game.loc[token]) * 1.4) + 2} }}")
    add(1, "# Religion traits")
    for faith, religions in RELIGIONS.items():
        for r in religions.split():
            for role in ("Clergy", "Moralists"):
                t = traits.get(f"{faith} ({role})") or traits[faith]
                add(1, f"set_variable = {{ global.religion_trait_{role.lower()}@token:religion_{r} = token:{t.token} }}")
    out.append("}")
    return "\n".join(out) + "\n"


def trait_text(game, trait):
    """What the trait does, for its tooltip on the Overview screen. Laws and categories keep the game's own names ($...$)."""
    if trait.factor:
        return f"The group's own views on laws count {'half as much' if trait.factor < 1 else 'one and a half times as much'}"
    out = "It adds this to what the group thinks of laws:"
    for c in (c for c in game.categories if any(trait.views.get(c, {}).values())):
        out += f"\\n\\n§Y${c}$§!"
        for l, v in sorted(trait.views[c].items(), key=lambda x: -x[1]):
            if v:
                out += f"\\n   ${l}$: §{'G+' if v > 0 else 'R'}{v}§!"
    return out + "\\n\\nWith the laws in force now: [?ig_ui_trait_now@var:v|+=0]"


def marked(text, body, indent, path):
    """Replaces what's between the markers."""
    begin, end = f"{indent}# {BEGIN}", f"{indent}# {END}"
    new, n = re.subn(rf"^{re.escape(begin)}\b.*?^{re.escape(end)}$", lambda _: f"{begin} (from internal_politics_docs.md)\n{body}{end}",
                     text, flags=re.S | re.M)
    if n != 1:
        error(f"{path.name}: expected one block between '# {BEGIN}' and '# {END}', found {n}")
    return new


def emit_ideas(text, law_strength, order):
    """A marked block at the top of each law's modifier. Added if the law doesn't have one yet."""
    pad = "\t" * 4
    for l, groups in law_strength.items():
        m = re.search(rf"^\t\t{l} = \{{.*?^\t\t\}}", text, re.S | re.M)
        if not m:
            error(f"{IDEAS.name}: {l} not found")
            continue
        block = re.sub(rf"^{pad}# {BEGIN}.*?^{pad}# {END}\n", "", m[0], flags=re.S | re.M)
        body = "".join(f"{pad}{g}_strength_factor = {fmt(groups[g])}\n" for g in order if groups.get(g))
        block, n = re.subn(r"^\t\t\tmodifier = \{\n", lambda x: f"{x[0]}{pad}# {BEGIN} (from internal_politics_docs.md)\n{body}{pad}# {END}\n",
                           block, count=1, flags=re.M)
        if n != 1:
            error(f"{IDEAS.name}: {l} has no modifier block")
        text = text[:m.start()] + block + text[m.end():]
    return text


def main():
    ap = argparse.ArgumentParser(description="Turns the interest group design in internal_politics_docs.md into game data.")
    ap.add_argument("--check", action="store_true", help="write nothing, exit 1 if a file is out of date")
    check = ap.parse_args().check

    doc, game = read(DOC)[0], Game()
    views, kinds, policies = load_views(doc, game)
    parties = load_parties(doc, game)
    traits = load_traits(doc, game)
    unlocks = load_unlocks(doc, game)
    appeal = load_appeal(doc, game)
    power = load_power(doc, game)
    law_strength = load_law_strength(doc, game)
    starting = load_starting_traits(doc, game, traits)

    order = list(views)
    tokens = read(TOKENS)[0]
    known = set(re.findall(r"^\s*(\w+)", re.sub(rf"# {BEGIN}.*?# {END}", "", tokens, flags=re.S), re.M))
    defined = set(re.findall(r"^(\w+) = \{", read(MODIFIERS)[0], re.M))
    for g in order:
        if g not in unlocks and g not in ("ig_tribalists", "ig_supernationalists"):
            error(f"Unlocking groups: {g} has no tech")
        if g not in known:
            error(f"{TOKENS.name}: {g} isn't listed")
    for name in [*order, *GROUP_TYPES]:
        for m in GROUP_MODIFIERS:
            if name + m not in known or name + m not in defined:
                error(f"{name}{m} isn't listed in {TOKENS.name} or not defined in {MODIFIERS.name}")
    for faith, religions in RELIGIONS.items():
        if faith not in traits and f"{faith} (Clergy)" not in traits:
            error(f"RELIGIONS: no trait called {faith}")
        for r in religions.split():
            if f"religion_{r}" not in known:
                error(f"RELIGIONS: the game has no religion_{r}")
    if len({t.token for t in traits.values()}) != len(traits):
        error("Two traits have the same token")

    files = {}  # path -> new text
    if not errors:
        files[DATA] = emit_data(game, order, kinds, views, traits, unlocks, appeal, power, policies, parties)
        body = ""
        for tag, groups in starting.items():
            body += f"\t{tag} = {{\n"
            for g, given in groups.items():
                body += f"\t\tclear_array = ig_traits@token:{g}\n"
                body += "".join(f"\t\tadd_to_array = {{ ig_traits@token:{g} = token:{traits[t].token} }}\n" for t in given)
            body += "\t}\n"
        files[HISTORY] = marked(read(HISTORY)[0], body, "\t", HISTORY)
        files[IDEAS] = emit_ideas(read(IDEAS)[0], law_strength, order)
        files[TOKENS] = marked(tokens, "".join(f"{t.token}\n" for t in traits.values() if t.token not in known), "", TOKENS)
        body = "".join(f' {t.token}: "{t.name}"\n' for t in traits.values() if t.token not in game.loc)
        for m, name in GROUP_MODIFIERS.items():
            body += "".join(f' {g}{m}: "{name} of ${g}$"\n' for g in order)
            body += "".join(f' {t}{m}: "{name} of each ${token}$ group"\n' for t, token in GROUP_TYPES.items())
        body += "".join(f' {t.token}_views: "{trait_text(game, t)}"\n' for t in traits.values())
        files[LOC] = marked(read(LOC)[0], body, "", LOC)
        body = "\tdefined_text = { # v is the trait\n\t\tname = GetIgOvTraitViews\n"
        body += "".join(f"\t\ttext = {{ trigger = {{ check_variable = {{ v = token:{t.token} }} }} localization_key = {t.token}_views }}\n"
                        for t in traits.values())
        files[SCRIPTED_LOC] = marked(read(SCRIPTED_LOC)[0], body + "\t}\n", "\t", SCRIPTED_LOC)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(f"{len(errors)} problems, nothing written")

    stale = 0
    for path, text in files.items():
        old, bom, crlf = read(path) if path.exists() else ("", False, True)
        if text == old:
            state = "up to date"
        else:
            stale += 1
            state = "OUT OF DATE" if check else "written"
            if not check:
                path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8-sig" if bom else "utf-8"))
        print(f"  {state:12}{path.relative_to(TOI).as_posix()}")
    print(f"{len(order)} groups, {sum(len(v) for v in views.values())} categories with views, {len(traits)} traits, "
          f"starting traits for {len(starting)} countries. The four budget doctrines are skipped until the game has them.")
    sys.exit(1 if check and stale else 0)


if __name__ == "__main__":
    main()
