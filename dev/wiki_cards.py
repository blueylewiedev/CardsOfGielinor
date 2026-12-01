#!/usr/bin/env python3
"""Makes card candidates from the RuneScape Wiki, for review in the plugin's Wiki Review window
(dev/wikireview.lua), which loads each one into the Card Builder to check, frame and copy. The
Wiki Fetch window (dev/wikifetch.lua) puts the command together for you.

Usage:  python dev/wiki_cards.py [--category NAME ...] [--page TITLE ...] [options]
  e.g.  python dev/wiki_cards.py --category Lumbridge --category Logs

  --category NAME   the pages in a wiki category (without "Category:"): places for NPCs, such as
                    Lumbridge, or kinds of item, such as Logs or Scimitars
  --page TITLE      one page, e.g. "Duke Horacio" (both can be given, and more than once)
  --region NAME     the NPCs and monsters of a league region, e.g. Global (found all over the
                    world: rats) or Misthalin: every NPC or monster page whose infobox gives it,
                    from the wiki's structured data (two requests). Big regions have hundreds of
                    pages, fetched over several runs. "Multiple" is every NPC or monster found
                    in two or more regions (Imp, Chicken): general cards, like Global's. "None"
                    is every one the wiki gives no region (Lucien): each takes its places'
                    regions where it can, and is filed under them
  --weapons STYLE   the weapons of a combat style: melee, ranged, magic, necromancy or hybrid, from
                    the wiki's structured data (Bucket:Infobox_bonuses: every page whose combat
                    class is the style and whose slot is a weapon: main hand, two-handed or
                    off-hand). Cosmetic recolours and the upgrades (Adamant scimitar + 1, + 2) are
                    left out: the plain weapon has the card. Fetched over several runs, like a
                    region; --count says how many pages. e.g.  --weapons melee --count
  --armour SLOT     the armour of one slot: head, body, legs, hands, feet, shield or cape, from the wiki's
                    structured data (Bucket:Infobox_bonuses, read once for every slot). With --style (melee,
                    ranged, magic, necromancy, hybrid, or other for any class that is none of those) only that
                    combat style; without it every style. Cosmetic recolours, upgrades (+ 1), augmented and
                    broken versions are left out. Trimmed, gold, heraldic and god-themed pieces stay in: they
                    are treasure trail rewards. e.g.  --armour head --style melee --count
  --links-from TITLE
                    every page a list page links to, as if each was given with --page (and remembered
                    the same way): for a kind of item the wiki has no category for, such as the metal
                    bars on "Bars". Like --drops-from, a page of tables takes each row's name (its
                    second cell) and any other page takes every link; --until HEADING stops at a
                    heading. One request for the list page. Preview what it takes with --list first
  --list            with --weapons (or other sources): print the pages each would fetch, one per line
                    (weapons with their tier and damage type, lowest tier first), and stop: no pages
                    are fetched and nothing is remembered. For deciding what to leave out. The tier
                    and damage type are kept when a weapon style is listed; --refresh lists it again
                    to get them if it was listed before they were
  --race NAME       only NPCs of this race (as the wiki's infobox names it, e.g. Dog, Dwarf, Demon)
                    from this run's categories and regions; more than once for several
  --members f2p|p2p only the free to play (f2p) or members (p2p) pages of this run's categories
                    and regions
  --npcs            only the NPCs of this run's categories and regions, no items (the wiki files
                    a place's items under it too: Varrock armour in Varrock)
  --within REGION   only the NPCs of this run's categories whose own league region is this one
                    (Varrock within Misthalin: not Chancy, filed under Varrock for a quest but
                    living in Rimmington, Asgarnia)
                    --race and --members narrow what is fetched: the wiki is asked which pages of the
                    category or region match (a search, or for a region's membership its
                    structured data), and only those are fetched. They belong to the categories and
                    regions they are given with, which are remembered with them ("Lumbridge
                    (dog)"); other sources are not narrowed.
  --contact TEXT    how the wiki's admins can reach you; added to the User-Agent (recommended).
                    Without it, the first line of dev/wiki_contact.txt is used (a file on your
                    own computer, not committed), e.g.  @yourname on Discord
  --max-requests N  the most requests this run may make (default 30). Anything not fetched yet
                    is fetched next run; what was fetched is kept.
  --refresh         fetch again even what is in the cache (only for pages changed on the wiki)
  --count           a preview: how many pages this run's categories, regions and pages would
                    fetch, and how many requests that takes. Only lists them (a request or two
                    each, cached, so the real run doesn't ask again); fetches no pages, writes no
                    candidates and remembers nothing
  --only            candidates from this run's categories and pages only (see below)
  --forget          forget the categories and pages asked for before (see below)
  --drops TITLE     a page with a drop table, e.g. "Kree'arra" (more than once is fine): the drop
                    rates in it are kept (dev/wiki_cache/drops.json), and an item that drops there
                    gets a rarity from its rarest drop rate. Only items from the pages asked for
                    are known, so give it the bosses and monsters whose drops you are carding
  --drops-from TITLE
                    the same for every page linked from a list page, e.g. "Bosses" (see --until)
  --until HEADING   with --drops-from: stop at this heading, leaving out it and everything after
  --all-bosses      short for --drops-from Bosses --until "Quest bosses": the drop rates of every
                    boss on the wiki's Bosses page before its Quest bosses section
  --subcategories NAME
                    list the subcategories of a wiki category with how many pages each has, to find
                    category names to use with --category (one request, cached). Makes no candidates
                    and does not change the remembered categories. e.g.
                    python dev/wiki_cards.py --subcategories "Equipment Slots"
  --bucket NAME     what one of the wiki's buckets (its structured data, e.g. "Dropsline" or
                    "Infobox seed") holds: its schema (the field names and types, all the buckets
                    asked for in one request) and two sample rows (one request each), printed and
                    cached in dev/wiki_cache/buckets/ (a bucket is only asked for once). Makes no
                    candidates and does not change the remembered categories. e.g.
                    python dev/wiki_cards.py --bucket Dropsline --bucket "Infobox seed"
  --item-drops      where each item card drops and how often, from the wiki's dropsline bucket (the table
                    a page's "Drop sources" shows, which is not in its text): for each item the most
                    common and the rarest rate and how many lines. 40 items to a request (resumes if the
                    request limit stops it), kept in dev/wiki_cache/buckets/dropsline_rows.json and
                    written reduced to dev/drop_items.json, which is committed. Asked for once;
                    --refresh asks again. The item names come from docs/cards.json. Makes no candidates.
  --shops           what the wiki's shops sell, from its storeline bucket: for each item the cheapest
                    price in coins, how many shops sell it, whether any never runs out and whether
                    they are all members only. Read 5,000 rows to a request (resumes if the request
                    limit stops it), kept in dev/wiki_cache/buckets/storeline.json and written
                    reduced to dev/shop_items.json, which is committed (an item a shop sells is not
                    rare). Asked for once; --refresh asks again. Makes no candidates.

The categories, regions and pages asked for are remembered (dev/wiki_cache/sources.json), and the
candidates are made from all of them each run, from the cache, so asking for more adds to the
list. It writes dev/wiki_candidates.lua: for each NPC page, the NPC's config name (the wiki gives
the NPC ids; dev/npc.txt turns them into names), and for each item page, the item's ids (the
plugin turns them into config names); with each, the card name, the examine text as the
description, tags, a suggested rarity, and notes on anything to check. Cards already in the
deck are left out by the review window, not here.

Being a good guest of the wiki (https://runescape.wiki/w/Help:APIs, and MediaWiki's
https://www.mediawiki.org/wiki/API:Etiquette):
  * only the API (api.php) is used, never the pages themselves
  * one request at a time, at least MIN_GAP seconds apart, gzip-compressed, with maxlag so the
    wiki can ask us to wait while it is busy; a request to wait (maxlag, 429, 503) is honoured
  * a descriptive User-Agent (the wiki blocks the default ones of HTTP libraries)
  * pages are asked for in batches, and every answer is cached in dev/wiki_cache/ (not committed),
    so running it again asks the wiki for nothing it has already given; --refresh is the only
    way to ask again
  * a hard limit on requests per run

The wiki's own writing is CC BY-NC-SA; nothing from it is copied onto cards except facts (names,
ids, places) and the examine text, which is the game's own text.
"""
import argparse
import gzip
import json
import math
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
import collections
from functools import lru_cache
from itertools import zip_longest
from pathlib import Path

import lookalikes
import wiki_pages
from npc_looks import Looks, npc_ids

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "dev" / "wiki_cache"
OUTPUT = ROOT / "dev" / "wiki_candidates.lua"
CONTACT_FILE = ROOT / "dev" / "wiki_contact.txt"
CARDS = ROOT / "core" / "cards.lua"              # the limits (MAX_DESC and so on)
TAGWORDS = ROOT / "core" / "tagwords.lua"        # the words cards may use as tags

API = "https://runescape.wiki/api.php"
USER_AGENT = "CardsOfGielinor-card-candidates/1.0 (dev tool for a RuneScape plugin; https://github.com/blueylewiedev/CardsOfGielinor)"
MIN_GAP = 2.0           # seconds between requests
MAXLAG = 5              # seconds of database lag at which the wiki asks us to wait
BATCH = 25              # pages per request (their categories fit in one answer at this size)
RETRIES = 3             # times to wait and try again when the wiki asks us to wait

# ---------------------------------------------------------------------------------------------
# The wiki, politely
# ---------------------------------------------------------------------------------------------


class Wiki:
    def __init__(self, contact, max_requests):
        self.agent = USER_AGENT if not contact else USER_AGENT[:-1] + "; contact: " + contact + ")"
        self.left = max_requests
        self.last = 0.0

    def get(self, params):
        """One API request (a dict of parameters). Returns the decoded JSON, or None once this
        run's request limit is used up."""
        params = dict(params, format="json", formatversion="2", maxlag=str(MAXLAG))
        url = API + "?" + urllib.parse.urlencode(params)
        for attempt in range(RETRIES + 1):
            if self.left <= 0:
                return None
            wait = self.last + MIN_GAP - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self.left -= 1
            self.last = time.monotonic()
            request = urllib.request.Request(url, headers={"User-Agent": self.agent, "Accept-Encoding": "gzip"})
            try:
                with urllib.request.urlopen(request, timeout=60) as response:
                    body = response.read()
                    if response.headers.get("Content-Encoding") == "gzip":
                        body = gzip.decompress(body)
                data = json.loads(body)
            except urllib.error.HTTPError as error:
                if error.code in (429, 503) and attempt < RETRIES:
                    delay = int(error.headers.get("Retry-After") or 30)
                    print(f"  the wiki asked us to wait ({error.code}); waiting {delay}s")
                    time.sleep(delay)
                    continue
                raise
            problem = data.get("error", {})     # (the bucket action gives its errors as plain text)
            if isinstance(problem, dict) and problem.get("code") == "maxlag" and attempt < RETRIES:
                delay = int(problem.get("lag", 5)) + 5
                print(f"  the wiki is busy (maxlag); waiting {delay}s")
                time.sleep(delay)
                continue
            if "error" in data:
                raise RuntimeError(f"wiki error: {data['error']}")
            return data
        return None

    def get_all(self, params):
        """A request and its continuations (the API's "continue"), as a list of answers. Stops
        early (returning None) if the request limit runs out part way."""
        answers, extra = [], {}
        while True:
            data = self.get(dict(params, **extra))
            if data is None:
                return None
            answers.append(data)
            if "continue" not in data:
                return answers
            extra = data["continue"]


def cache_path(kind, name):
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)
    return CACHE / kind / (safe + ".json")


def slayer_races(wiki, refresh):
    """{ Slayer category: race } from the wiki's Module:NPC races/Slayer (one request; cached).
    Its infoboxes show this race when a page gives none of its own."""
    cached = None if refresh else read_cache("buckets", "slayer races")
    if cached is not None:
        return cached
    answer = wiki.get({"action": "query", "titles": "Module:NPC races/Slayer", "prop": "revisions",
                       "rvprop": "content", "rvslots": "main"})
    if answer is None:
        return {}
    text = answer["query"]["pages"][0]["revisions"][0]["slots"]["main"]["content"]
    found = dict(re.findall(r"^\s*\['([^']+)'\]\s*=\s*'([^']+)'", text, re.M))
    write_cache("buckets", "slayer races", found)
    return found


def read_cache(kind, name):
    path = cache_path(kind, name)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def write_cache(kind, name, value):
    path = cache_path(kind, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1), encoding="utf-8")


def category_pages(wiki, category, refresh):
    """The article titles in a category (cached)."""
    cached = None if refresh else read_cache("categories", category)
    if cached is not None:
        return cached
    answers = wiki.get_all({"action": "query", "list": "categorymembers", "cmtitle": "Category:" + category,
                            "cmnamespace": "0", "cmtype": "page", "cmlimit": "500"})
    if answers is None:
        print(f"  request limit reached before the category {category} was listed")
        return []
    titles = [m["title"] for a in answers for m in a["query"]["categorymembers"]]
    write_cache("categories", category, titles)
    return titles


# The wiki's structured data (Bucket:Infobox npc and Bucket:Infobox monster) holds each NPC
# page's league region, so a region's NPCs can be asked for directly.
NPC_BUCKETS = ("infobox_npc", "infobox_monster")
BUCKET_LIMIT = 5000     # rows per request
MULTIPLE = "Multiple"   # the --region for pages found in several regions ("Karamja,Misthalin,...")
NO_REGION = "None"      # the --region for pages that give no league region (Lucien)


def league_regions(value):
    """The places a league region value lists, as slugs ("Misthalin, Asgarnia" -> misthalin,
    asgarnia). One that needs both ("Kandarin&Desert") is a single place, in the first; values that
    are not places (league relics and perks, "Golden touch") are left out, and so is one named twice."""
    places = (slug(part.split("&")[0]) for part in (value or "").split(","))
    return list(dict.fromkeys(r for r in places if r in LEAGUE_REGIONS))


def version_regions(fields, n):
    """The regions an NPC infobox's version n gives (0: the plain fields), as region words. The
    field also takes league relics and perks ("Golden touch"), which are not places, and
    "Kandarin&Desert" for somewhere that needs both: one place, in the one its location is in
    (PLACE_REGIONS: the rogue in Varrock, "Wilderness & Misthalin", is in Misthalin), else the first."""
    suffix = str(n) if n else ""
    value = plain(fields.get("leagueregion" + suffix) or fields.get("leagueregion", ""))
    places = links(fields.get("location" + suffix) or fields.get("location", ""))
    homes = {PLACE_REGIONS.get(place.lower()) for place in places}
    regions = []
    for part in value.split(","):
        options = [REGION_ALIASES.get(slug(o), slug(o)) for o in part.split("&")]
        options = [o for o in options if o in LEAGUE_REGIONS or o in REGION_ALIASES.values()]
        region = next((o for o in options if o in homes), options[0] if options else None)
        if region and region not in regions:
            regions.append(region)
    return regions


def several_regions(value):
    """True if a league region value lists two or more places ("Asgarnia,Misthalin")."""
    return len(league_regions(value)) > 1


def region_pages(wiki, region, refresh, members=None):
    """The NPC and monster pages whose infobox gives this league region (cached), only the free
    to play or members ones if `members` is f2p or p2p: one query of the wiki's buckets for each
    kind of infobox (more for a very big region). The region MULTIPLE has no value of its own to
    ask for, so every infobox's region is read and the pages kept whose every version that gives
    one lists several (Imp; not Wise Old Man, in Misthalin but for one quest's version);
    NO_REGION's are the pages none of whose versions gives one.
    Returns None if the request limit ran out before the region was listed (it is asked for again
    next run: a part of it would be wrong for MULTIPLE, which needs every row)."""
    key = region + ("|" + members if members else "")
    cached = None if refresh else read_cache("regions", key)
    if cached is not None:
        return cached
    where = "" if region in (MULTIPLE, NO_REGION) else f".where('league_region', {json.dumps(region)})"
    if members:
        where += f".where('is_members_only', {'true' if members == 'p2p' else 'false'})"
    titles, values = [], {}
    for bucket in NPC_BUCKETS:
        offset = 0
        while True:
            query = (f"bucket('{bucket}').select('page_name', 'league_region'){where}"
                     f".limit({BUCKET_LIMIT}).offset({offset}).run()")
            answer = wiki.get({"action": "bucket", "query": query})
            if answer is None:
                print(f"  request limit reached before the region {region} was listed")
                return None
            rows = answer.get("bucket", [])
            for row in rows:
                if row.get("page_name"):
                    titles.append(row["page_name"])
                    if row.get("league_region") not in (None, "", "No"):
                        values.setdefault(row["page_name"], []).append(row["league_region"])
            if len(rows) < BUCKET_LIMIT:
                break
            offset += BUCKET_LIMIT
    titles = list(dict.fromkeys(titles))      # (a row for each version of a page)
    if region == MULTIPLE:
        titles = [t for t in titles if values.get(t) and all(several_regions(v) for v in values[t])]
    if region == NO_REGION:
        titles = [t for t in titles if not values.get(t)]
    write_cache("regions", key, titles)
    return titles


WEAPON_STYLES = ("melee", "ranged", "magic", "necromancy", "hybrid")
# A weapon's upgrade ("Adamant scimitar + 1"): the same weapon, so it has no card of its own.
UPGRADE_TITLE = re.compile(r"\s\+\s*\d+$")
# Weapon pages that get no card: skilling tools (pickaxes, hatchets, mattocks), pages with a
# bracketed suffix ("Scimitar (class 3)", "Zamorak godsword (passive)", "Silverlight (dyed)": variants
# of another page), augmented, golden and lucky versions of a weapon, off-hand thrown weapons
# (an off-hand dart or knife is the same item), Abyssal crossbows (copies of the plain crossbow
# tiers) and "Mk. 5" upgrades of a weapon.
WEAPON_SKIP = re.compile(r"pickaxe|hatchet|mattock|\((?!tier \d+\))[^)]*\)\s*$|^(augmented|golden|lucky)\s"
                         r"|^off-hand .*(dart|knife|throwing axe|javelin|chakram|glaive|stake)$"
                         r"|^(off-hand )?abyssal .* crossbow$|\sMk\.? ?\d+$", re.I)


def weapon_pages(wiki, style, refresh):
    """The weapon pages of a combat style (cached), from the wiki's Infobox bonuses: those whose
    slot has "weapon" in it ("main hand weapon"; two-handed and off-hand weapons too, not shields),
    without cosmetic recolours or upgrades (UPGRADE_TITLE) and the pages WEAPON_SKIP names. Returns None if the request limit ran
    out before they were listed."""
    cached = None if refresh else read_cache("weapons", style)
    if cached is not None:
        return [t for t in cached if not WEAPON_SKIP.search(t)]
    titles, offset, info = [], 0, {}
    while True:
        query = (f"bucket('infobox_bonuses').select('page_name', 'equipment_slot', 'is_cosmetic_recolour',"
                 f" 'equipment_tier', 'attack_style')"
                 f".where('combat_class', {json.dumps(style)}).limit({BUCKET_LIMIT}).offset({offset}).run()")
        answer = wiki.get({"action": "bucket", "query": query})
        if answer is None:
            print(f"  request limit reached before the {style} weapons were listed")
            return None
        rows = answer.get("bucket", [])
        for row in rows:
            name = row.get("page_name") or ""
            recolour = str(row.get("is_cosmetic_recolour") or "").lower() in ("true", "yes", "1")
            if name and "weapon" in str(row.get("equipment_slot") or "").lower() and not recolour \
                    and not UPGRADE_TITLE.search(name):
                titles.append(name)
                info.setdefault(name, [row.get("equipment_tier"), str(row.get("attack_style") or "")])
        if len(rows) < BUCKET_LIMIT:
            break
        offset += BUCKET_LIMIT
    titles = list(dict.fromkeys(titles))
    write_cache("weapons", style, titles)
    write_cache("weapon_info", style, info)
    return [t for t in titles if not WEAPON_SKIP.search(t)]


# Armour: the wiki's Infobox bonuses has a row for every worn item, with its slot and combat class. They are read once
# (every slot but the weapons) and kept; --armour SLOT [--style STYLE] then picks from them. Cosmetic recolours, upgrades
# (+ 1), augmented and broken versions, and the minigame copies are left out: the plain item has the card. The trimmed,
# gold, heraldic and god-themed versions are treasure trail rewards: they stay in, and are tagged treasure_trail.
ARMOUR_SLOTS = ("head", "body", "legs", "hands", "feet", "shield", "cape")
ARMOUR_STYLES = WEAPON_STYLES + ("other",)       # (other: a class that is none of the first four, or none at all)
ARMOUR_SLOT_OF = {"head": "head", "body": "body", "torso": "body", "legs": "legs", "hands": "hands", "gloves": "hands",
                  "feet": "feet", "boots": "feet", "shield": "shield", "off-hand": "shield", "off hand": "shield",
                  "cape": "cape", "back": "cape"}
# (custom-fit masterwork pieces: the owner keeps only the plain and the trimmed masterwork piece)
ARMOUR_SKIP = re.compile(r"^(augmented|golden|lucky)\s|^custom-fit .*masterwork|\((?:charged|e|bugged|broken|degraded|passive|dyed)\)\s*$"
                         r"|\((?:class \d|Stealing Creation|Dominion Tower)[^)]*\)\s*$", re.I)


def armour_rows(wiki, refresh):
    """{ page: [slot, combat class, tier, equipment type] } for every worn item that is not a weapon (cached), from the
    wiki's Infobox bonuses, or None if the request limit ran out before they were all read."""
    cached = None if refresh else read_cache("armour", "rows")
    if cached is not None:
        return cached
    rows, offset, slots, classes = {}, 0, collections.Counter(), collections.Counter()
    while True:
        query = ("bucket('infobox_bonuses').select('page_name', 'equipment_slot', 'combat_class', 'equipment_tier',"
                 " 'equipment_type', 'is_cosmetic_recolour').orderBy('page_name', 'asc')"
                 f".limit({BUCKET_LIMIT}).offset({offset}).run()")
        answer = wiki.get({"action": "bucket", "query": query})
        if answer is None:
            print("  request limit reached before the armour was listed")
            return None
        batch = answer.get("bucket", [])
        for row in batch:
            name = row.get("page_name") or ""
            slot = str(row.get("equipment_slot") or "").lower().strip()
            recolour = str(row.get("is_cosmetic_recolour") or "").lower() in ("true", "yes", "1")
            if not name or "weapon" in slot or recolour or UPGRADE_TITLE.search(name):
                continue
            slots[slot] += 1
            classes[str(row.get("combat_class") or "").lower()] += 1
            rows.setdefault(name, [slot, str(row.get("combat_class") or "").lower(), row.get("equipment_tier"),
                                   str(row.get("equipment_type") or "")])
        if len(batch) < BUCKET_LIMIT:
            break
        offset += BUCKET_LIMIT
    write_cache("armour", "rows", rows)
    print("  slots:", ", ".join(f"{k or '(none)'} {v}" for k, v in slots.most_common()))
    print("  combat classes:", ", ".join(f"{k or '(none)'} {v}" for k, v in classes.most_common()))
    return rows


def armour_pages(wiki, slot, style, refresh):
    """The pages of one armour slot (head, body, legs, hands, feet, shield or cape), of one combat style (melee, ranged,
    magic, necromancy, hybrid; `other` is any other class; "" is all of them), without the pages ARMOUR_SKIP names.
    None if the request limit ran out before the armour was listed."""
    rows = armour_rows(wiki, refresh)
    if rows is None:
        return None
    found = []
    for title, (row_slot, row_class, tier, kind) in rows.items():
        if ARMOUR_SLOT_OF.get(row_slot) != slot or ARMOUR_SKIP.search(title):
            continue
        first = re.split(r"\W+", row_class)[0]
        if style == "other" and first in WEAPON_STYLES:
            continue
        if style and style != "other" and first != style:
            continue
        found.append(title)
    return found


def print_titles(titles, sources):
    """The --list output: the pages of each source (a weapon style's with tier and damage type,
    lowest tier first, as far as they are known)."""
    for label in dict.fromkeys(label for title in titles for label in sources[title]):
        mine = [t for t in titles if label in sources[t]]
        weapons = label.startswith("Weapons: ")
        info = read_cache("weapon_info", label[len("Weapons: "):].split(" (")[0]) if weapons else None
        print(f"{label}: {len(mine)} pages")
        if label.startswith("Armour: "):
            rows = read_cache("armour", "rows") or {}
            for title in sorted(mine, key=lambda t: ((rows.get(t) or [0, 0, 0])[2] if isinstance((rows.get(t) or [0, 0, 0])[2], (int, float)) else -1, t.lower())):
                slot, klass, tier, kind = rows.get(title) or ["", "", "", ""]
                print(f"  {str(tier) if tier not in (None, '') else '-':>3}  {klass or '-':<10} {kind or '-':<14} {title}")
        elif info:
            def tier(title):
                value = (info.get(title) or [None])[0]
                return value if isinstance(value, (int, float)) else -1
            for title in sorted(mine, key=lambda t: (tier(t), t.lower())):
                found = info.get(title) or ["", ""]
                number = found[0] if found[0] not in (None, "") else "-"
                print(f"  {str(number):>3}  {found[1] or '-':<7} {title}")
        else:
            if weapons:
                print("  (no tier or damage type kept for these: run with --refresh to list them again)")
            for title in sorted(mine, key=str.lower):
                print(f"  {title}")


def search_titles(wiki, query, refresh):
    """The article titles a wiki search finds (cached), or None if the request limit ran out."""
    cached = None if refresh else read_cache("searches", query)
    if cached is not None:
        return cached
    answers = wiki.get_all({"action": "query", "list": "search", "srnamespace": "0", "srlimit": "500",
                            "srprop": "", "srsearch": query})
    if answers is None:
        return None
    titles = [r["title"] for a in answers for r in a["query"]["search"]]
    write_cache("searches", query, titles)
    return titles


def narrowed(wiki, titles, scope, races, members, refresh):
    """The titles of a category or region that the wiki's search says have one of the races and
    the membership asked for, so only those are fetched. `scope` keeps the search to the category
    or region (incategory:"Lumbridge", insource:"leagueRegion = Misthalin"); each search is cached.
    A field can be the page's only one (race = Dog) or its first version's (race1 = Dog), so both
    are asked for. `members` here is only for a category (a region's is asked of its buckets).
    Returns None if the request limit ran out before it was known."""
    keep = set(titles)
    wanted = []
    if races:
        wanted.append([f'insource:"{field} = {r.replace("_", " ")}"' for r in races for field in ("race", "race1")])
    if members:
        answer = "No" if members == "f2p" else "Yes"
        wanted.append([f'insource:"{field} = {answer}"' for field in ("members", "members1")])
    for terms in wanted:
        found = set()
        for term in terms:
            result = search_titles(wiki, f"{scope} {term}", refresh)
            if result is None:
                return None
            found |= set(result)
        keep &= found
    return [t for t in titles if t in keep]


def list_subcategories(wiki, category, refresh):
    """The subcategories of a category with their page counts, as [(name, pages, subcategories)]
    (cached). One request: a generator over the category's members with their category info."""
    cached = None if refresh else read_cache("subcategories", category)
    if cached is not None:
        return [tuple(row) for row in cached]
    answers = wiki.get_all({"action": "query", "generator": "categorymembers", "gcmtitle": "Category:" + category,
                            "gcmtype": "subcat", "gcmlimit": "500", "prop": "categoryinfo"})
    if answers is None:
        print("  request limit reached before the subcategories were listed")
        return []
    rows = []
    for answer in answers:
        for page in answer.get("query", {}).get("pages", []):
            info = page.get("categoryinfo", {})
            rows.append((page["title"].removeprefix("Category:"), info.get("pages", 0), info.get("subcats", 0)))
    rows.sort()
    write_cache("subcategories", category, rows)
    return rows


def fetch_pages(wiki, titles, refresh):
    """Each title's wikitext and categories, from the cache or the wiki in batches. Returns
    { title: page } for the pages it has (some may be left for the next run)."""
    pages, wanted = {}, []
    for title in titles:
        cached = None if refresh else read_cache("pages", title)
        if cached is not None:
            pages[title] = cached
        else:
            wanted.append(title)
    for start in range(0, len(wanted), BATCH):
        batch = wanted[start:start + BATCH]
        answers = wiki.get_all({"action": "query", "titles": "|".join(batch), "redirects": "1",
                                "prop": "revisions|categories", "rvprop": "content|ids", "rvslots": "main",
                                "cllimit": "max", "clshow": "!hidden"})
        if answers is None:
            print(f"  request limit reached; {len(wanted) - start} pages left for next time")
            break
        found, asked = {}, {}
        for answer in answers:
            query = answer.get("query", {})
            # A title asked for may come back under its normalised or redirected name.
            for hop in query.get("normalized", []) + query.get("redirects", []):
                asked[hop["to"]] = hop["from"]
            for page in query.get("pages", []):
                entry = found.setdefault(page["title"], {"title": page["title"], "categories": []})
                if page.get("missing"):
                    entry["missing"] = True
                for revision in page.get("revisions", []):
                    entry["revid"] = revision["revid"]
                    entry["text"] = revision["slots"]["main"]["content"]
                entry["categories"] += [c["title"].removeprefix("Category:") for c in page.get("categories", [])]
        for title, entry in found.items():
            entry["fetched"] = time.strftime("%Y-%m-%d")
            original = title
            while original in asked:
                original = asked[original]
            write_cache("pages", original, entry)
            pages[original] = entry
    return pages


# ---------------------------------------------------------------------------------------------
# Reading the infobox
# ---------------------------------------------------------------------------------------------


def find_template(text, names):
    """The first {{...}} template with one of these names, as its inside text, or None."""
    match = re.search(r"\{\{\s*(" + "|".join(re.escape(n) for n in names) + r")\s*\|", text)
    if not match:
        return None, None
    depth, i = 0, match.start()
    while i < len(text):
        if text.startswith("{{", i):
            depth, i = depth + 1, i + 2
        elif text.startswith("}}", i):
            depth, i = depth - 1, i + 2
            if depth == 0:
                return match.group(1), text[match.end():i - 2]
        else:
            i += 1
    return None, None


def box_names(fields):
    """Every name an infobox gives, in lower case: its name and each version's (name1, name2...).
    A box is named for the page if any of them is its title: Tarshak's NPC box names its main
    version "Tarshak?" (defver 3), and its first "Tarshak"."""
    return {plain(v).strip().lower() for k, v in fields.items() if re.fullmatch(r"name\d*", k) and plain(v).strip()}


def npc_infobox(page):
    """A page's NPC or monster infobox, as (kind, fields), or (None, None). A page with several
    whose first is named for something else uses the one named as the page, with the first one's
    fields for what it leaves out: Leon d'Cour sits watching as a "Mystery figure", then is fought
    (his location is the first's); the Cat page starts with the Kitten. (A boss talked to, then
    fought, keeps its first: both have its name, or the first has none.)"""
    title = page.get("title", "").lower()
    named = lambda fields: not box_names(fields) or title in box_names(fields)
    found = [(kind, template_fields(inside))
             for kind, inside in find_templates(page.get("text", ""), ["Infobox NPC", "Infobox Monster"], kinds=True)]
    if not found:
        return None, None
    kind, fields = found[0]
    for other_kind, other in found[1:]:
        if not named(fields) and title in box_names(other):
            return other_kind, {**fields, **other}
    return kind, fields


def npc_race(page, fields):
    """An NPC's race as a slug, or "": its infobox's, or as the wiki's own infobox does for a page
    that gives none, the race of its Slayer category (Cow: "Cows"). A page's other infoboxes can
    give either."""
    boxes = [fields] + other_infoboxes(page, fields)
    for box in boxes:
        if plain(first_version(box, "race")).strip():
            return slug(plain(first_version(box, "race")))
    for box in boxes:
        for category in first_version(box, "slayercat").split(","):
            if category.strip() in SLAYER_RACES:
                return slug(SLAYER_RACES[category.strip()])
    return ""


def distinct_looks(configs):
    """(the configs that look different from those before them, the ones that don't). A config
    whose look isn't known counts as different, so without the cache every one is kept."""
    kept, same, seen = [], [], set()
    for config in configs:
        look = LOOKS.look(NPC_IDS[config]) if config in NPC_IDS else None
        if look is None or look not in seen:
            kept.append(config)
        else:
            same.append(config)
        seen.add(look)
    return kept, same


@lru_cache(maxsize=1)
def infoboxes(text):
    """The fields of each NPC and monster infobox in a page's text. (Kept for the page in hand, which
    asks several times: they are only to be read.)"""
    return [template_fields(inside) for inside in find_templates(text, ["Infobox NPC", "Infobox Monster"])]


def other_infoboxes(page, fields, any_name=False):
    """The page's other NPC and monster infoboxes than `fields` (from npc_infobox), leaving out any
    named for something else (the Kitten on the Cat page) unless `any_name`. (`fields` can be the
    box with some fields left out, see without_removed_places: it is still that box.)"""
    title = strip_bracket(page.get("title", "")).lower()
    return [box for box in infoboxes(page.get("text", ""))
            if not (box.items() <= fields.items() or fields.items() <= box.items())
            and (any_name or not box_names(box) or title in box_names(box))]


def find_templates(text, names, kinds=False):
    """Every {{...}} template with one of these names, as a list of inside texts (with kinds, of
    (name, inside text) pairs)."""
    found, start = [], 0
    while True:
        kind, inside = find_template(text[start:], names)
        if inside is None:
            return found
        found.append((kind, inside) if kinds else inside)
        start += text[start:].find(inside) + len(inside)


BRACKET_DEPTH = {"{{": 1, "[[": 1, "}}": -1, "]]": -1}


def template_fields(inside):
    """The named fields of a template's inside text: { name: value }."""
    fields, depth, part = {}, 0, []
    # (by pairs of letters, so "}}}}" closes two, not three)
    for token in re.split(r"(\{\{|\[\[|\}\}|\]\]|\|)", inside + "|"):
        depth += BRACKET_DEPTH.get(token, 0)
        if token == "|" and depth == 0:
            piece = "".join(part)
            if "=" in piece:
                key, value = piece.split("=", 1)
                fields[key.strip().lower()] = value.strip()
            part = []
        else:
            part.append(token)
    return fields


def plain(value):
    """Wikitext as plain text: links to their words, templates and markup dropped."""
    value = re.sub(r"<!--.*?-->|<ref.*?(/>|</ref>)", "", value or "", flags=re.S)
    value = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", value)
    value = re.sub(r"\{\{[^{}]*\}\}", "", value)
    value = re.sub(r"<[^>]+>|'{2,}", "", value)
    return re.sub(r"\s+", " ", value).strip()


def links(value):
    """The pages a wikitext value links to."""
    return [m.strip() for m in re.findall(r"\[\[([^|\]#]+)", value or "")]


# A stand-in the game fills with the player's name: "[Name] Claus", the snow imp follower.
PLACEHOLDER = re.compile(r"\[(player )?name\]", re.I)


def version_keys(fields, key):
    """The keys of a field to read for the infobox's main version, in order: its defver's (Gee'ka's
    defver = 2 is her Archaeology version, not version 1's Armadylean golem master from a world
    event), then key1, then the plain key."""
    default = plain(fields.get("defver", "")).strip()
    return ([key + default] if default.isdigit() else []) + [key + "1", key]


def first_version(fields, key):
    """A field of the infobox's main version (see version_keys), passing over a value with a
    stand-in for the player's name (see PLACEHOLDER)."""
    for name in version_keys(fields, key):
        value = fields.get(name, "")
        if value.strip() not in ("", "No", "no") and not PLACEHOLDER.search(value):
            return value
    return ""


def numbered_fields(fields, key):
    """The values of a field and its numbered versions (location, location1, location2...)."""
    return [v for k, v in fields.items() if re.fullmatch(key + r"\d*", k)]


def cape_skills(fields, words):
    """The skills whose capes this NPC sells: "[[Defence cape]]" -> defence."""
    shop = " ".join(numbered_fields(fields, "shop")).lower()
    return [s for s in words["skills"] if re.search(r"\b" + s + r" (?:master )?cape\b", shop)]


def all_ids(fields):
    """Every NPC id the infobox lists, first version first. One with no id fields gives them in its
    maps instead (Dr Harlow: "|map1 = {{NPC map|...|npcid = 756|...}}"; or "npcid:756,x:...")."""
    def in_order(field):
        keys = [k for k in fields if re.fullmatch(field + r"\d*", k)]
        return [fields[k] for k in sorted(keys, key=lambda k: int(k[len(field):] or 0))]

    ids = [int(part) for value in in_order("id") for part in re.split(r"[,\s]+", plain(value)) if part.isdigit()]
    if not ids:
        ids = [int(found) for value in in_order("map") for found in re.findall(r"\bnpcid\s*[=:]\s*(\d+)", value)]
    return list(dict.fromkeys(ids))


# ---------------------------------------------------------------------------------------------
# The plugin's own lists
# ---------------------------------------------------------------------------------------------


def npc_names():
    """{ npc id: config name } from dev/npc.txt."""
    return {npc_id: name for name, npc_id in NPC_IDS.items()}


def allowed_words():
    """The words cards may use, from core/tagwords.lua: regions, location, skills, the NPC category
    words (category), the item category words (item_category) and, for the item words that need
    another, a list of the words one of which it needs (item_requires: scimitar -> [weapon])."""
    text = TAGWORDS.read_text(encoding="utf-8")

    def quoted(block):
        return re.findall(r'"([a-z0-9_]+)"', block)

    words = {}
    for kind in ("regions", "location", "skills"):
        match = re.search(r"TagWords\.words\s*=\s*\{.*?" + kind + r"\s*=\s*\{([^}]*)\}", text, re.S)
        words[kind] = quoted(match.group(1)) if match else []
    groups = re.search(r"TagWords\.groups\s*=\s*\{(.*?)\n\}", text, re.S)
    words["category"] = quoted(groups.group(1)) if groups else []
    words["item_category"], words["item_requires"] = [], {}
    item_groups = re.search(r"TagWords\.itemGroups\s*=\s*\{(.*?)\n\}", text, re.S)
    # (`requires` is one word, or a list of words of which any one will do)
    for single, several, block in re.findall(
            r'\{\s*title\s*=\s*"[^"]*",\s*(?:requires\s*=\s*(?:"(\w+)"|\{([^}]*)\}),\s*)?'
            r'words\s*=\s*\{([^}]*)\}', item_groups.group(1) if item_groups else ""):
        requires = [single] if single else quoted(several)
        for word in quoted(block):
            words["item_category"].append(word)
            if requires:
                words["item_requires"][word] = requires
    return words


# The places among the league region field's values (Module:LeagueRegion), as slugs.
LEAGUE_REGIONS = {"global", "anachronia", "asgarnia", "desert", "fremennik", "havenhythe", "kandarin", "karamja",
                  "misthalin", "morytania", "tirannwn", "wilderness"}
# The wiki's region names that differ from the plugin's region words.
REGION_ALIASES = {"desert": "kharidian_desert", "kharidian_desert": "kharidian_desert",
                  "fremennik": "fremennik_province", "fremennik_provinces": "fremennik_province"}

# Places that don't count among an NPC's when it has another (as its location tags, its versions'
# regions, or a region its league regions name for them), and the region each is in:
# - minigames that bring back monsters from elsewhere: the Dominion Tower in the desert (the Evil
#   Chicken, "Misthalin&Kandarin,Desert"; its fighters are filed under it) and Rush of Blood in
#   Prifddinas (the Dagannoth guardian, "Fremennik,Tirannwn"; its fighters are RUSH_OF_BLOOD), and
#   the Dominion Tower's Rumble Mode (a version of its fighters, Damis's);
# - New Varrock, met in another time (Sigmund lives in Lumbridge; the Stone face, only in the
#   Dominion Tower, keeps it);
# - Manor Farm, which the Artisans' Workshop dwarves only visit with farming requests.
SECONDARY_PLACES = {"Dominion Tower": "kharidian_desert", "Rumble Mode": "kharidian_desert", "Rush of Blood": "tirannwn",
                    "New Varrock": None, "New Varrock Museum": None, "Manor Farm": None}
# The monsters of Rush of Blood's waves (the monster pages its wiki page links, October 2026).
RUSH_OF_BLOOD = {
    "Aviansie", "Tormented demon", "Ice strykewyrm", "Airut", "Steel titan", "Kal'gerion demon", "Automaton Guardian",
    "Dagannoth", "Vyrewatch", "Abyssal demon", "Baby black dragon", "Dagannoth (Lighthouse)", "Exiled kalphite paragon",
    "Exiled kalphite soldier", "Exiled kalphite worker", "Greater demon", "Grotworm", "Ket-Zek", "Rorarius", "Tok-Xil",
    "TzHaar-Hur", "TzHaar-Ket", "TzHaar-Mej", "TzHaar-Xil", "Yt-MejKot", "Aquanite", "Black demon", "Capsarius",
    "Gladius", "Dagannoth sentinel", "Death spawn", "Nechryael", "Exiled kalphite guardian", "Exiled kalphite marauder",
    "Iron dragon", "Mutated jadinko baby", "Vyrelady", "Vyrelord", "Black dragon", "Dagannoth guardian", "Dark beast",
    "Desert strykewyrm", "Mature grotworm", "Mithril dragon", "Mutated jadinko guard", "Steel dragon", "TokHaar-Hur",
    "TokHaar-Ket", "TokHaar-Mej", "TokHaar-Xil", "TokHaar-Ket Champion", "TokHaar-Ket-Zek", "TokHaar-Tok-Xil",
    "TokHaar-Yt-MejKot", "Waterfiend", "Adamant dragon", "Bladed muspah", "Force muspah", "Throwing muspah",
    "Celestial dragon", "Ganodermic beast", "Ganodermic runt", "Mutated jadinko male", "Glacor",
}

# The longest description that fits on a card, and the most regions an NPC card is in (its deck
# file's and one more: one found in more is a general card), as core/cards.lua sets them.
MAX_DESC = int(re.search(r"Cards\.MAX_DESC\s*=\s*(\d+)", CARDS.read_text(encoding="utf-8")).group(1))
MAX_NPC_REGIONS = int(re.search(r"Cards\.MAX_NPC_REGIONS\s*=\s*(\d+)", CARDS.read_text(encoding="utf-8")).group(1))

# The most models a candidate lists to choose from.
MAX_MODELS = 22
LOOKS = Looks()             # how NPC configs look, from the client's cache (see npc_looks.py)
NPC_IDS = {}                # NPC config name -> id, read in main

# NPC configs that show nothing: stand-ins a cutscene or quest uses.
BLANK_CONFIG = re.compile(r"BLANK|INVISIBLE|DUMMY")

# The most places an NPC's versions may name together for them all to become its location tags.
VERSION_PLACES = 4
# A link that is a date or a year ("21 May", "2017"), not a place.
DATE_LINK = re.compile(r"^\d+( (January|February|March|April|May|June|July|August|September|October|November|December))?$"
                       r"|^(January|February|March|April|May|June|July|August|September|October|November|December) \d+$")

# The most places a monster's location table may name for them to become its location tags.
LOCATION_TABLE_PLACES = 3

# Places whose NPCs belong to one region, although the wiki lists more (the regions the place's
# portals reach): a page filed under the place gets that region only. The player-owned port is in
# Port Sarim, though its NPCs are "Desert,Asgarnia,Tirannwn". A page's title works the same way:
# Chaeldar lives in Zanaris, though her Monster infobox says Kandarin.
HOME_REGIONS = {"Player-owned port": "asgarnia", "Chaeldar": "misthalin"}
# Pages whose league region the wiki gives wrong, and the regions they are really in: the Abyssal
# Knights guard Senntisten's cathedral (Misthalin, as Kenton Decarte's Senntisten version says),
# though their version there says Asgarnia.
REGION_FIXES = {"Abyssal Knight": ["misthalin"]}

# Category words suggested by the infobox's race.
RACE_WORDS = {
    "human": "humanoid", "dwarf": "humanoid", "elf": "humanoid", "gnome": "humanoid", "halfling": "humanoid",
    "werewolf": "humanoid", "vampyre": "undead", "goblin": "goblin", "hobgoblin": "goblin", "dragon": "dragon",
    "demon": "demon", "giant": "giant", "ogre": "giant", "troll": "troll", "undead": "undead", "skeleton": "undead",
    "zombie": "undead", "ghost": "undead", "spirit": "spirit", "elemental": "elemental", "spider": "insect",
    "insect": "insect", "golem": "construct", "construct": "construct", "cow": "animal", "chicken": "animal",
    "dog": "animal", "cat": "animal", "rat": "animal", "bird": "animal", "bear": "animal", "wolf": "animal",
    "sheep": "animal", "goat": "animal", "horse": "animal", "unicorn": "animal",
    "penguin": "animal", "frog": "animal", "bat": "animal", "duck": "animal", "owl": "animal", "rabbit": "animal",
    "squirrel": "animal", "raccoon": "animal", "deer": "animal", "snake": "animal", "tortoise": "animal",
    "beaver": "animal", "mole": "animal", "polar_bear": "animal", "chinchompa": "animal", "meerkats": "animal",
    "crab": "animal", "rock_crab": "animal", "lobster": "animal", "leech": "animal", "monkey": "animal", "fish": "animal",
    "ant": "insect", "butterfly": "insect", "soporith_moth": "insect", "firefly": "insect",
    "automaton": "construct", "dorgeshuun": "goblin", "mummy": "undead",
    "axolotl": "animal", "badger": "animal", "cave_crawler": "animal", "horned_graahk": "animal", "kangaroo": "animal",
    "mammoth": "animal", "newt": "animal", "pig": "animal", "rocktail": "animal", "sabre_toothed_kyatt": "animal",
    "snail": "animal", "spined_larupia": "animal", "terrorbird": "animal", "trice": "animal",
    "cave_bug": "insect", "locust": "insect", "mosquito": "insect", "scorpion": "insect",
    "elemental_warrior": "elemental", "fiend": "elemental", "glacor": "elemental", "ankou": "undead", "wisp": "spirit",
    "gargoyle": "construct", "scarecrow": "construct", "clockwork_firefly": "clockwork",
    "compost": "plant", "ent": "plant", "strange_plant": "plant", "turnip": "plant",
}
# Races that say nothing worth a category word of their own. (Creatures of their own kind are here
# too: one fought is tagged monster from its infobox anyway, and a pet of the kind has no need of it.)
RACE_NOT_WORDS = {"unknown", "other", "none", "n_a",
                  "airut", "aquanites", "ascension_members", "basilisks", "bunyip", "centaur", "dark_beast",
                  "dust_devil", "grotworm", "karamthulhu", "kurask", "stalker", "turoth", "wyrm", "wyvern"}

# Skills from the page's wiki categories (a whole category name).
CATEGORY_SKILLS = {
    "Thievable entities": "thieving", "Thievable quest entities": "thieving", "Slayer monsters": "slayer",
    "Familiars": "summoning", "Guthixian Cache": "divination", "Hunter creatures": "hunter",
}

# Category words suggested by the page's wiki categories (a category name containing the key).
CATEGORY_WORDS = {
    "merchants": "shopkeeper", "shopkeepers": "shopkeeper", "stall": "stallholder", "monarchs": "royalty",
    "royalty": "royalty", "bankers": "banker", "bank npcs": "banker", "guards": "guard", "knights": "knight", "wizards": "wizard",
    "priests": "priest", "monks": "priest", "pirates": "pirate", "farmers": "farmer", "thieves": "thief",
    "bosses": "boss", "dominion tower": "boss", "adventurers": "adventurer",
    "pets": "pet",                      # (every pet category: skilling, boss, companion pets...)
}
# Category words from a wiki category's whole name, where part of a name would catch others ("Cooks' Guild").
# Each gives (word, unless): the word is not given to a page already tagged `unless` (the wiki's God Emissaries holds
# the gods they speak for as well).
CATEGORY_EXACT_WORDS = {"cooks": ("cook", None), "archaeological collectors": ("archaeology_collector", None),
                        "god emissaries": ("emissary", "god"), "witches": ("witch", None)}
# The Archaeology dig sites' managers (Gee'ka, Zanik, Dr Nabanik...), tagged site_manager: the pages the
# wiki's "Site manager" page lists, read in main (see site_managers).
SITE_MANAGER_PAGE = "Site manager"
SITE_MANAGERS = set()


def site_managers(page):
    """The pages a disambiguation page's list items link to first ("* [[Gee'ka]] at the ...")."""
    return {title.strip() for title in re.findall(r"^\*\s*\[\[([^|\]#]+)", page.get("text", ""), re.M)}


# Item category words suggested by the equipment slot (Infobox Bonuses' slot).
SLOT_WORDS = {
    "weapon": ["weapon"], "2h": ["weapon"], "main-hand": ["weapon"], "main": ["weapon"], "mainhand": ["weapon"],
    "main hand": ["weapon"], "main hand weapon": ["weapon"], "two handed weapon": ["weapon"],
    "two-handed weapon": ["weapon"], "2h weapon": ["weapon"],
    "off-hand weapon": ["weapon"], "off hand weapon": ["weapon"], "ohw": ["weapon"],
    "off-hand": ["armour", "off_hand"],
    "shield": ["armour", "off_hand"], "head": ["armour", "helmet"], "torso": ["armour", "body"],
    "body": ["armour", "body"], "legs": ["armour", "legs"], "hands": ["armour", "gloves"],
    "feet": ["armour", "boots"], "cape": ["armour", "back"], "back": ["armour", "back"],
    "neck": ["jewellery", "neck"], "ring": ["jewellery", "ring"], "ammo": ["ammunition"], "pocket": ["pocket"],
}

# Item category words suggested by the page's wiki categories: a whole word of a category's name
# (the "Disassemble category/..." ones name the kind of item well). Words that need another
# (scimitar needs weapon) get it added.
ITEM_CATEGORY_WORDS = {
    "logs": ["raw_material", "log"], "ores": ["raw_material", "ore"], "ore": ["raw_material", "ore"],
    "hides": ["raw_material", "hide"], "bones": ["raw_material", "bone"],
    "bars": ["processed_material", "bar"], "bar": ["processed_material", "bar"],
    "planks": ["processed_material", "plank"],
    "runes": ["rune"], "food": ["food"], "fish": ["food", "fish"], "meat": ["food", "meat"], "drinks": ["drink"], "potions": ["potion"],
    "potion": ["potion"], "seeds": ["seed"], "jewellery": ["jewellery"], "quest items": ["quest_item"],
    "arrows": ["ammunition", "arrow"], "bolts": ["ammunition", "bolt"], "dagger": ["dagger"], "daggers": ["dagger"],
    "scimitar": ["scimitar"], "scimitars": ["scimitar"], "longsword": ["sword"], "sword": ["sword"],
    "ceremonial swords": ["sword"], "darts": ["thrown"], "javelins": ["thrown"],
    "defenders": ["defender"], "defender": ["defender"], "urns": ["consumable"],
    "2h sword": ["two_handed_sword"], "two-handed swords": ["two_handed_sword"], "battleaxe": ["axe"],
    "battleaxes": ["axe"], "mace": ["mace"], "maces": ["mace"], "maul": ["maul"], "mauls": ["maul"], "spear": ["spear"], "spears": ["spear"],
    "halberd": ["halberd"], "halberds": ["halberd"], "whip": ["whip"], "claws": ["claw"], "shortbow": ["shortbow"],
    "longbow": ["longbow"], "longbows": ["longbow"], "crossbow": ["crossbow"], "crossbows": ["crossbow"],
    "thrown": ["thrown"], "staff": ["staff"], "staves": ["staff"], "wand": ["wand"], "wands": ["wand"],
    "lantern": ["lantern"], "siphon": ["siphon"],
    # Herbs, gems and tools.
    "herbs": ["raw_material", "herb"], "herb": ["raw_material", "herb"],
    "gems": ["raw_material", "gem"], "gem": ["raw_material", "gem"],
    "tools": ["tool"], "pickaxes": ["tool"], "hatchets": ["tool"], "containers": ["container"],
    # Equipment categories by slot (the names are a best guess: check them with --subcategories).
    # The slot in the page's Infobox Bonuses gives the same words; these help when it is missing.
    "head slot items": ["armour", "helmet"], "body slot items": ["armour", "body"],
    "legs slot items": ["armour", "legs"], "hands slot items": ["armour", "gloves"],
    "feet slot items": ["armour", "boots"], "cape slot items": ["armour", "back"],
    "shield slot items": ["armour", "off_hand"], "neck slot items": ["jewellery", "neck"],
    "ring slot items": ["jewellery", "ring"], "ammunition slot items": ["ammunition"],
    "pocket slot items": ["pocket"],
}

# Item category words suggested by a wiki category's whole name, not a word of it ("Fruit" but not "Fruit tree
# seeds"): the kind of food. A pie is baked goods; soups, pizzas and the gnome and Dorgeshuun dishes are meals.
ITEM_EXACT_CATEGORY_WORDS = {
    "pie": ["food", "baked_goods"], "pizza": ["food", "meal"], "soups": ["food", "meal"],
    "gnome cooking": ["food", "meal"], "dorgeshuun cuisine": ["food", "meal"],
    "fruit": ["food", "fruit_veg"], "cabbages": ["food", "fruit_veg"], "dungeoneering potatoes": ["food", "fruit_veg"],
    "useless items": ["junk"], "burnt food": ["junk"],
    "potion flasks": ["potion", "flask"],
}

# The kinds of raw or processed material (the words that follow raw_material or processed_material).
MATERIAL_KINDS = {"log", "ore", "bone", "hide", "bar", "plank", "clay"}

# Items named "... bar" or "... plank" are those kinds of processed material, when filed under what makes them.
MATERIAL_NAMES = (
    (r"\bbars?$", "bar", {"Metals", "Smithing", "Recipes using Smithing"}),
    (r"\bplanks?$", "plank", {"Recipes using Construction", "Construction", "Fort Forinthry"}),
)

# An item with no use in the game: what a failed recipe leaves (a jug of bad wine, burnt food) and what the wiki calls
# useless. Junk is all it is.
JUNK_NAME = re.compile(r"^burnt\b|\bbad wine\b|\(bad\)")

# The kind of a food whose wiki categories do not say it, from its name (checked in order; the note says to
# check it): meals (a sandwich, wrap, stew or soup, whatever is in it), then pies (baked goods, whatever is in them),
# then cheesecakes (baked goods, bacon or not), then meat, then baked goods, then fruit and vegetables.
FOOD_NAME_KINDS = (
    (re.compile(r"\b(sandwich(es)?|wraps?|stews?|soups?)\b"), "meal"),
    (re.compile(r"\bpies?\b(?! (dish|shell))"), "baked_goods"),
    (re.compile(r"\bcheesecakes?\b"), "baked_goods"),
    (re.compile(r"^(?!.*\b(?:potato|dough|oil|sauce)\b).*"
                r"\b(meat|bacon|steak|sausages?|kebabs?|ham|chicken|beef|turkey|sirloin|drumstick|jerky|carne|chompy|"
                r"rabbit|pekin|eeligator|snail|spider|snake)\b"), "meat"),
    (re.compile(r"\b(cakes?|cheesecake|bread|biscuits?|cookies?|muffins?|tarts?|buns?|rolls?|scones?|doughnuts?|pastry|"
                r"baguette|croissant|waffles?|flatbread)\b"), "baked_goods"),
    (re.compile(r"\b(potato|potatoes|fruit|berry|berries|apples?|bananas?|oranges?|lemons?|limes?|pineapples?|"
                r"cabbages?|onions?|tomato(es)?|carrots?|pumpkins?|salad|vegetables?|mushrooms?|corn|pears?|grapes?|"
                r"peach(es)?|melons?)\b"), "fruit_veg"),
)

# A raw meat or fish: named raw or uncooked, or in the wiki's Uncooked food. It is a raw material
# (raw_materials/meat.lua, raw_materials/fish.lua), not food, as the cooked one is. A raw pie or cake (or one
# only part made) is raw_food, in food/raw_food.lua, not baked goods.
RAW_NAME = re.compile(r"\b(raw|uncooked)\b")
PART_NAME = re.compile(r"^part\b")
DOUGH_NAME = re.compile(r"\bdough\b")
# (an item named raw or uncooked that is an ingredient, not a dish: raw dough is decided elsewhere, and raw meat and
# fish are raw materials)
RAW_INGREDIENT_NAME = re.compile(r"\b(raw|uncooked) (meat|fish|chicken|beef|bacon|rabbit|shrimps?|anchovies|sardine|herring|"
                                 r"dough)\b")

# An ingredient is an item the wiki files under the category Cooking itself (Ale yeast, Pat of butter, Pot of
# flour). A cooked dish is under "Recipes using Cooking", which is why this is the whole name, not a word of it.
# The category is wide, though: lobster, pies, ales and bananas are in it as well. So an item whose other
# categories already make it a food, a drink or a fish, or that is worn, is not an ingredient.
INGREDIENT_CATEGORY = "Cooking"
NOT_AN_INGREDIENT = {"food", "meal", "baked_goods", "fruit_veg", "fish", "meat", "drink"}

# A wiki category that says an item is a cosmetic (an override, only worn for its looks): it is
# tagged fashion, and nothing else, as the Contributing guide says.
COSMETIC_CATEGORY = re.compile(r"\bcosmetic|\boverride")
# ...but not a category for items that merely can have cosmetics applied: the abyssal whip is in
# "Equipment capable of making cosmetic changes", and is a weapon.
CAN_HAVE_COSMETICS = re.compile(r"\bcapable of\b|\bcan (?:be )?(?:use|apply|have|wear)")

# Novelty items: joke and prop items that are wielded but never used to fight (a rubber chicken, a
# frying pan). They are tagged novelty, and not weapon or a weapon kind, so a pack of weapons never
# contains them; one that is also a cosmetic override keeps fashion too. The wiki puts many in
# these categories (a Cleaver is in "Kitchen weaponry" too, so the note says to check)...
NOVELTY_CATEGORY = re.compile(r"^(?:fun weapons|kitchen weaponry)$")
# ...and the rest, which the wiki does not group, by page title (lower case).
NOVELTY_PAGES = {"tambourine", "mega-phonus", "rubber turkey", "off-hand rubber turkey", "rubber blackjack",
                 "pogo stick", "gavel", "walking stick"}


WEAPON_KIND_WORDS = {"dagger", "sword", "scimitar", "two_handed_sword", "axe", "mace", "maul", "spear", "halberd", "whip",
                     "claw", "shortbow", "longbow", "crossbow", "thrown", "staff", "wand", "lantern", "siphon", "orb", "book",
                     "defender"}
# The kind of a weapon from its name (the last word), for a weapon whose wiki categories name no
# kind: "Adamant claws" is a claw. In order, as "2h sword" must come before "sword".
WEAPON_NAME_KINDS = [
    (r"\b2h swords?$", "two_handed_sword"), (r"\bclaws?$", "claw"), (r"\bdaggers?$", "dagger"),
    (r"\bdefenders?$", "defender"),
    (r"\bscimitars?$", "scimitar"), (r"\b(?:long)?swords?(?: [ivx]+)?$|\brapiers?$", "sword"),
    (r"\b(?:darts?|javelins?|knife|knives|throwing (?:axes?|knives))$", "thrown"),
    (r"\b(?:battle|great)?axes?$", "axe"), (r"\b(?:maces?|warhammers?|flails?)$", "mace"), (r"\bmauls?$", "maul"),
    (r"\b(?:spears?|hastas?|warspears?|lances?)$", "spear"), (r"\bhalberds?$", "halberd"),
    (r"\bwhips?$", "whip"), (r"\bshortbows?$", "shortbow"), (r"\blongbows?$", "longbow"),
    (r"\bcrossbows?$", "crossbow"), (r"\b(?:battle)?(?:staff|staves)$", "staff"), (r"\bwands?$", "wand"),
    (r"\borbs?$|^orb of\b", "orb"), (r"\b(?:spell)?books?$|\bbook of magic$|\btome\b", "book"),
    # (a necromancer's off hand: the lantern is a conduit to the Underworld, the guard (an armguard) a siphon)
    (r"\blanterns?$", "lantern"), (r"\bguards?$", "siphon"),
]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


# ---------------------------------------------------------------------------------------------
# Candidates
# ---------------------------------------------------------------------------------------------


# Categories whose pages never become cards, and why (the Sinkholes D&D's own versions of monsters
# and familiars, "Giant rat (Sinkholes)"; the familiars roaming the spirit plane in Familiarisation,
# "Spirit wolf (Familiarisation)", whose card is the summoned familiar's own page).
SKIPPED_CATEGORIES = {"Removed content": "removed from the game", "Historical article": "removed from the game",
                      "Sinkholes": "only in the Sinkholes",
                      "Familiarisation": "a familiar in Familiarisation (its own familiar page is its card)"}

# Pages that never become cards, by title without its bracket, and why.
SKIPPED_PAGES = {"Mystery figure": "the disguised champions: Leon d'Cour and Glophren have their own pages"}

# The minigames and Distractions and Diversions whose NPCs get no cards (November 2026): one filed
# under one of them, or whose every location is one of them, is skipped (Shattered Worlds' bosses and
# copies of other monsters, Soul Wars' avatars, Stealing Creation's clay familiars, Conquest's pieces;
# God Statues' Guthixian spirit, Champion's Challenge's champions, Treasure Trails' clue fighters,
# Guthixian Cache's automatons, Big Chinchompa's soporith moths). Not one that is also met elsewhere,
# and not a pet bought there (Shattered Worlds' anima creatures: see ANIMA_PET_TIERS). The TzHaar
# minigames (the Fight Cave, Fight Kiln and Fight Pit) and the Shooting Star's star sprite are kept.
CUT_MINIGAMES = {"Shattered Worlds", "Stealing Creation", "Soul Wars", "Conquest", "Fist of Guthix",
                 "God Statues", "Champion's Challenge", "Troll Invasion", "Goblin Raids", "Big Chinchompa",
                 "Guthixian Cache", "Treasure Trails", "Court Cases", "Balthazar Beauregard's Big Top Bonanza"}
SKIPPED_MINIGAME = "only in a minigame or Distraction and Diversion whose NPCs get no cards"
# (a location only near a minigame, "East of the [[Mage Training Arena]]", is not in it)
NEAR = re.compile(r"\b(north|south|east|west|near|outside|next to|beside)\b", re.I)


def box_locations(boxes):
    """Every location some NPC infoboxes give (all versions)."""
    return [v.strip() for box in boxes for v in numbered_fields(box, "location") if v.strip()]


def link_targets(text):
    """The pages a field links, without a section ("Fist of Guthix#Lobby" is Fist of Guthix)."""
    return [target.split("#")[0] for target in links(text)]


def cut_minigame(page, fields):
    """True for an NPC only in one of CUT_MINIGAMES."""
    categories = set(page.get("categories", []))
    if PET_CATEGORIES & categories:
        return False
    locations = box_locations([fields] + other_infoboxes(page, fields))
    if not locations:
        return bool(CUT_MINIGAMES & categories)

    def in_one(location):
        targets = link_targets(location)
        return bool(targets) and all(t in CUT_MINIGAMES for t in targets) and not NEAR.search(plain(location))
    return all(in_one(location) for location in locations)


# NPCs that can only be examined (Ned's wife, a Black Knight guard): every option their infoboxes
# give is Examine, or with none given, the wiki files them as non-interactive and not as
# interactive. A monster with no options can be attacked; a Hunter creature, pet or familiar is
# trapped, owned or summoned, though its infobox may only say Examine.
SKIPPED_EXAMINE_ONLY = "can only be examined (no other interaction)"


def examine_only(page, kind, fields):
    """True for an NPC that can only be examined (see SKIPPED_EXAMINE_ONLY)."""
    categories = page.get("categories", [])
    if ({"Hunter creatures", "Hunter", "Familiars"} | PET_CATEGORIES) & set(categories) or "{{Hunter info" in page.get("text", ""):
        return False
    options = [value for box in [fields] + other_infoboxes(page, fields)
               for value in numbered_fields(box, "options") + numbered_fields(box, "actions")]
    if options:
        words = {o.strip().lower() for value in options for o in re.split(r"[,/]|<br\s*/?>", plain(value))}
        return not words - {"examine", "none", "no", "n/a", ""}
    return (kind != "Infobox Monster" and "Non-interactive characters" in categories
            and "Interactive characters" not in categories)


# NPCs only met in a quest: a page named for its quest ("Wight (Missing, Presumed Death)", "Monk
# (Lost City)"), a version made for it, or one in a quest whose every location is the quest's own
# (a link to the quest, or "during the quest", an instance, a memory or a dream). The wiki's Quest
# NPCs category is no help: it holds everyone a quest has a word with (Lumbridge's cook, Banker
# (fairy)). A god is kept ("Azzanadra (Children of Mah)").
SKIPPED_QUEST_ONLY = "only in a quest, or its own version for a quest"
QUEST_PLACE = re.compile(r"\b(quest|instance|instanced|during|memory|memories|flashback|dream|cutscene|vision)\b", re.I)


def quest_only(page, fields):
    """True for an NPC only met in a quest (see SKIPPED_QUEST_ONLY)."""
    if strip_bracket(page["title"]) in GODS or "Gods" in page.get("categories", []):
        return False
    quests = {q.lower() for q in QUEST_DIFFICULTY}
    bracket = re.search(r"\(([^)]+)\)$", page["title"])
    if bracket and bracket.group(1).lower() in quests:
        return True
    boxes = [fields] + other_infoboxes(page, fields)
    in_quests = {q.lower() for q in link_targets(" ".join(v for box in boxes for v in numbered_fields(box, "quest")))}
    in_quests |= {c[len("Characters in "):].lower() for c in page.get("categories", []) if c.startswith("Characters in ")}
    locations = box_locations(boxes)
    if not in_quests or not locations:
        return False

    def quests_own(location):
        targets = [t.lower() for t in link_targets(location)]
        return (bool(targets) and all(t in quests for t in targets)) or QUEST_PLACE.search(plain(location)) is not None
    return all(quests_own(location) for location in locations)

# The Uncharted Isles' copies of other monsters, the islands' slayer-style kill targets ("Zombie
# (Uncharted Isles)", "Crassian scout (Uncharted Isles)"): the bracket names the isles. Their own
# creatures (the crablets, the kami, Cocoa Macaw) have plain titles and are kept, the orokami too:
# the isles' versions of the bakami, but with names and Hunter levels of their own.
SKIPPED_UNCHARTED_ISLES = "an Uncharted Isles copy of another monster"

# The farms' young animals: the eggs, babies, chicks, lambs, calves, bunnies, spiderlings and
# sporelings that grow into the grown animals, which have the cards. Only pages filed under a farm
# (the player-owned farm or the Anachronia ranch), and not its pets or Baby Shakes, a troll buyer.
SKIPPED_FARM_YOUNG = "a farm animal's young (the grown animal has the card)"
FARM_YOUNG = re.compile(r"^Baby (?!Shakes\b)|\b(egg|calf|lamb|chick|bunny|spiderling|sporeling)\b", re.I)


def farm_young(page):
    """True for a farm animal's young (see FARM_YOUNG)."""
    categories = set(page.get("categories", []))
    return (bool(categories.intersection(FARM_PAGES)) and not PET_CATEGORIES & categories
            and FARM_YOUNG.search(strip_bracket(page.get("title", ""))) is not None)


# Heist's disguises, the NPCs the robbers can "Take form" of ("Kharidian guard", "Ahrim the Blighted
# (Heist)"): copies of NPCs from elsewhere. Not Heist's own NPCs (Sir Vyvin, filed under it too).
SKIPPED_HEIST = "a Heist disguise (a copy of an NPC from elsewhere)"


def heist_disguise(page, fields):
    """True for a page filed under Heist whose infobox lets a robber Take form of it."""
    actions = " ".join(numbered_fields(fields, "actions") + numbered_fields(fields, "options"))
    return "Heist" in page.get("categories", []) and "take form" in actions.lower()

# Treasure Hunter items are bought with real money (microtransactions), so they never become cards.
# The wiki marks them three ways: the {{TH Item}} template on the page, the item infobox's
# restriction field being "th" (the restriction field also says "limited", "quest", "minigame" and
# so on, which are not skipped), and the page being in the Treasure Hunter or Treasure Hunter
# rewards category.
TREASURE_HUNTER_TEMPLATE = re.compile(r"\{\{\s*TH[ _]Item\s*[|}]", re.I)
TREASURE_HUNTER_CATEGORY = re.compile(r"^Treasure Hunter\b", re.I)
SKIPPED_TREASURE_HUNTER = "a Treasure Hunter item (real-money only)"
# Treasure Hunter has been removed from the game, and these were given other ways of being earned
# (the wiki still files them under Treasure Hunter), so they are carded after all. Add a page's
# title here when the owner says a Treasure Hunter item can now be obtained in game.
TREASURE_HUNTER_NOW_IN_GAME = {"Farmer's hat", "Shaman's headdress", "Farmer's jacket", "Shaman's poncho"}


def treasure_hunter_item(text, fields, categories=()):
    """True if an item page is marked as a Treasure Hunter item: it has the {{TH Item}} template,
    is in a Treasure Hunter category, or its infobox's restriction (restriction, restriction1, ...)
    is th."""
    if TREASURE_HUNTER_TEMPLATE.search(text):
        return True
    if any(TREASURE_HUNTER_CATEGORY.match(category) for category in categories):
        return True
    return any(re.fullmatch(r"restriction\d*", key) and plain(value).strip().lower() == "th"
               for key, value in fields.items())


def secondary_places(page, fields):
    """The SECONDARY_PLACES an NPC is in: filed under, named as a location, or (Rush of Blood) one
    of the monsters of its waves."""
    locations = links(" ".join(numbered_fields(fields, "location")))
    found = {place for place in SECONDARY_PLACES if place in page.get("categories", []) or place in locations}
    if page["title"] in RUSH_OF_BLOOD:
        found.add("Rush of Blood")
    return found


def removed_versions(fields):
    """The numbers of an infobox's versions the wiki says were removed (removal2 = a date), or none
    if every version was (such an NPC is kept whole, and noted)."""
    numbers = [k[len("version"):] for k in fields if re.fullmatch(r"version\d+", k)]
    removed = [n for n in numbers if fields.get("removal" + n, "").strip() not in ("", "No", "no")]
    return [] if len(removed) == len(numbers) else removed


def without_removed_places(fields):
    """An infobox without the locations of its removed versions, so they give it no location tags:
    the Abyssal Knights' Shattered Worlds lobby is gone, their Senntisten version is not. Their
    other fields are kept (the models, quests and spawns that rate it)."""
    removed = {"location" + n for n in removed_versions(fields)}
    return {k: v for k, v in fields.items() if k not in removed} if removed else fields


def removed_places(fields):
    """The places (as slugs) only an infobox's removed versions are in: a wiki category naming one
    (the Abyssal Knights are still filed under Shattered Worlds) gives it no location tag either."""
    removed = removed_versions(fields)
    gone = {slug(p) for n in removed for p in links(fields.get("location" + n, ""))}
    kept = {slug(p) for k, v in fields.items() if re.fullmatch(r"location\d*", k) and k[len("location"):] not in removed
            for p in links(v)}
    return gone - kept


def configs_named(name, names):
    """The NPC configs with a name (without its bracket) as a whole word, ending with it first:
    "Eek" is HW09_EEK, then POH_HW09_EEK_THE_SPIDER."""
    word = slug(strip_bracket(name)).upper()
    found = [n for n in names.values() if f"_{word}_" in f"_{n}_"]
    return sorted(found, key=lambda n: not (n == word or n.endswith("_" + word)))


def only_in_cutscenes(page, fields):
    """True if the NPC is only seen in cutscenes (the guards Billy and Bob, in Falador's cutscene):
    the wiki files it under cutscene characters, and every location it gives says "(cutscene)".
    One filed there that can also be met in the world (a location without it) is kept."""
    if "Cutscene characters" not in page.get("categories", []):
        return False
    locations = [v for v in numbered_fields(fields, "location") if v.strip()]
    return all("cutscene" in v.lower() for v in locations)


# A potion has a version for each dose, "(1)" to "(4)" (a flask "(1)" to "(6)"), and the card is the full one: 4 doses, or
# 6 for a flask, or the most there are if it has no such version. A 2-dose mix and an unfinished potion have no card.
DOSE_VERSION = re.compile(r"\((\d+)\)")
DOSE_CATEGORIES = {"Potions", "Potion flasks"}
SKIPPED_POTIONS = (
    ({"Barbarian mixes"}, "a 2-dose mix: no card"),
)
UNFINISHED_POTION = re.compile(r"\(unf\)$|\bunfinished\b", re.I)


# A potion's examine text counts its doses ("4 doses of super attack potion.", "A 6 dose flask of overload potion.", "Restores
# stats. 4 doses."), which a card should not: the rest is the description ("Super attack potion.", "A flask of overload
# potion.", "Restores stats.").
DOSE_WORDS = r"(?:\d+|one|two|three|four|five|six|several|fewer|more|many)"
DOSE_TRAILING = re.compile(r"\s+\d+\s+doses?\.?$", re.I)
DOSE_LEADING = re.compile(r"^\s*" + DOSE_WORDS + r"\s+doses?\s+(?:of\s+)?(?:the\s+)?", re.I)
DOSE_INLINE = re.compile(r"\b\d+[- ]doses?\s+", re.I)


def without_doses(desc):
    """A potion's examine text without the number of doses, as a sentence; unchanged if it has no such count."""
    rest = DOSE_INLINE.sub("", DOSE_LEADING.sub("", DOSE_TRAILING.sub("", desc.strip()), count=1))
    if rest == desc.strip() or not rest.strip():
        return desc
    rest = rest.strip()
    return rest[0].upper() + rest[1:]


FLASK_HOLDS = re.compile(r"\bdoses? of (?:the )?\[\[([^\]|#{}]+)", re.I)


def flask_potion_titles(page):
    """The titles of the potion a flask holds, most likely first: the page the flask's text links to ("six doses of
    [[Juju cooking potion]]"), then the flask's name without "flask", with and without "potion"."""
    titles = []
    found = FLASK_HOLDS.search(page.get("text", ""))
    if found:
        titles.append(found.group(1).strip())
    base = re.sub(r"\s+flask$", "", page.get("title", ""), flags=re.I)
    titles += [base, base + " potion"]
    return [t[0].upper() + t[1:] for t in dict.fromkeys(t for t in titles if t)]


def flask_potion(page):
    """The cached page of the potion a flask holds, or None. A flask has no recipe of its own: the potion's recipe is
    what it takes to make."""
    for title in flask_potion_titles(page):
        held = read_cache("pages", title)
        categories = held.get("categories", []) if held else []
        # (a potion's page: in Potions or one of its kinds (Juju potions), not the skill page "Cooking")
        if held and not held.get("missing") and "Potion flasks" not in categories and any("otions" in c for c in categories):
            return held
    return None


def dose_fields(page, fields):
    """(the item infobox's fields with the card's dose as version 1, that dose), for a potion with a version for each
    dose; (the fields, None) for anything else."""
    if not DOSE_CATEGORIES & set(page.get("categories", [])):
        return fields, None
    doses = {}
    for key, value in fields.items():
        number = re.fullmatch(r"version(\d+)", key)
        found = DOSE_VERSION.fullmatch(plain(value).strip()) if number else None
        if found:
            doses[number.group(1)] = int(found.group(1))
    if len(doses) < 2:
        return fields, None
    wanted = 6 if "Potion flasks" in page.get("categories", []) else 4
    dose = wanted if wanted in doses.values() else max(doses.values())
    index = next(i for i, d in doses.items() if d == dose)
    chosen = dict(fields)
    for key in ("version", "name", "id", "examine", "value"):
        if key + index in fields:
            chosen[key + "1"] = fields[key + index]
    return chosen, dose


# Tools and containers. The wiki files a pickaxe under Melee weapons, a watering can under Containers and a Stealing
# Creation tool under Tools, so the categories alone tag them wrongly. A tool is a reusable implement you work with; a
# container holds or stores things (a vessel you get back empty, or storage). An item is one or the other.
TRAIL_REWARD = re.compile(r"^treasure trails? rewards$", re.I)
TOOL_CATEGORIES = {"tools", "pickaxes", "hatchets", "mattocks", "tool belt"}
MINIGAME_TOOL_CATEGORIES = {"stealing creation", "tools for games"}
MINIGAME_TOOL_TITLE = re.compile(r"\((class \d|Stealing Creation)\)$", re.I)
# What a filled container is named for: the contents decide the card (a cup of tea is a drink, a bucket of water an
# ingredient), unless the name says it is the empty vessel.
CONTENT_WORDS = {"food", "meal", "baked_goods", "fruit_veg", "drink", "potion", "ingredient", "raw_material",
                 "processed_material", "meat", "fish"}
EMPTY_VESSEL = re.compile(r"^empty\b|\(empty\)$|\b(vial|flask|jug|bucket|bowl|cup|pot|keg|barrel|kettle|teapot|glass|jar)$")
_skilling_main_hands = None


def skilling_main_hands():
    """The names (lower case) of the pages the wiki's Skilling main hands list links to, from its cached page
    (python dev/wiki_cards.py --links-from "Skilling main hands" saves it); empty if it was never fetched."""
    global _skilling_main_hands
    if _skilling_main_hands is None:
        page = read_cache("pages", "Skilling main hands")
        try:
            _skilling_main_hands = {t.lower() for t in linked_pages(page["text"])} if page else set()
        except (KeyError, ValueError):
            _skilling_main_hands = set()
    return _skilling_main_hands


def minigame_tool(page):
    """Whether a page is a Stealing Creation (or other minigame) tool: Pickaxe (class 3), Marker seeds, Proto-tool."""
    categories = {c.lower() for c in page.get("categories", [])}
    # (only a tool: the Stealing Creation category is on its runes too, and they are ordinary rune cards)
    return bool(MINIGAME_TOOL_TITLE.search(page.get("title", ""))
                or (MINIGAME_TOOL_CATEGORIES & categories and (TOOL_CATEGORIES | {"tools for games"}) & categories))


# A tool that is a version of another: augmented, gilded (cosmetic) or golden, or with a bracketed suffix ((e),
# (override), (Archaeology tutorial)). The plain tool has the card, as with weapons (WEAPON_SKIP).
TOOL_VARIANT = re.compile(r"^(augmented|gilded|golden)\s|\(.*\)$", re.I)


def tool_variant(page):
    """Whether a tool page is a version of another: an upgrade (Rune pickaxe + 2), or see TOOL_VARIANT."""
    title = page.get("title", "")
    if not TOOL_CATEGORIES & {c.lower() for c in page.get("categories", [])}:
        return False
    return bool(UPGRADE_TITLE.search(title) or TOOL_VARIANT.search(title))


def settle_tool_or_container(found, page, name, notes):
    """`found` (the category words so far) corrected for a tool or a container, and the notes added to."""
    lowered = strip_bracket(name).lower()
    categories = {c.lower() for c in page.get("categories", [])}
    is_tool = bool(TOOL_CATEGORIES & categories) or lowered in skilling_main_hands() or page.get("title", "").lower() in skilling_main_hands()
    if is_tool and not {"food", "drink", "potion"} & set(found):
        # (a pickaxe is in Melee weapons and has bonuses, but it is a tool: no weapon words)
        keep = [w for w in found if w in ("minigame", "discontinued")]
        if "quest_item" in found:
            notes.append("the wiki also files it under Quest items: tagged tool only, check it is not a quest-only version")
        if "container" in found:
            notes.append("in the wiki's Containers too: tagged tool, not container (it is worked with)")
        if "weapon" in found:
            notes.append("a skilling tool the wiki files as a weapon: tagged tool only")
        return ["tool"] + keep
    if "container" in found:
        content = [w for w in found if w in CONTENT_WORDS]
        if content and not EMPTY_VESSEL.search(lowered):
            notes.append("a filled container: tagged by what it holds, not container: check it")
            return [w for w in found if w not in ("container", "flask")]
        if EMPTY_VESSEL.search(lowered):
            # (a plain vessel is no quest item whatever the wiki says: the quest ones have a bracket, Bucket (Meiyerditch))
            quest = ["quest_item"] if "quest_item" in found and strip_bracket(name) != name else []
            if "quest_item" in found and not quest:
                notes.append("the wiki also files it under Quest items: tagged container only, the quest versions are other pages")
            return ["container"] + quest + [w for w in found if w in ("minigame", "discontinued")]
        return [w for w in found if w != "flask"]
    return found


def candidate(page, names, words, price=None, drop=None):
    """A card candidate from a page (an NPC or an item), or (None, reason) if it isn't one.
    `price` is the item's Grand Exchange price, if it was fetched."""
    for category in page.get("categories", []):
        if category in SKIPPED_CATEGORIES:
            return None, SKIPPED_CATEGORIES[category]
    skipped = SKIPPED_PAGES.get(strip_bracket(page.get("title", "")))
    if skipped:
        return None, skipped
    if "Uncharted Isles" in page.get("categories", []) and page.get("title", "").endswith(" (Uncharted Isles)"):
        return None, SKIPPED_UNCHARTED_ISLES
    if farm_young(page):
        return None, SKIPPED_FARM_YOUNG
    text = page.get("text", "")
    # An NPC's infobox; a pet with only a pet infobox (the terrier, the Golden gnome) has that one;
    # an object pet whose page only has an item infobox (Eek) is the NPC named like it, with that
    # one (one with none, a pet rock, has no card).
    kind, fields = npc_infobox(page)
    pet_kind, pet = find_template(text, ["Infobox Pet"])
    _, inside = find_template(text, ["Infobox Item"])
    if fields is None and pet is not None:
        kind, fields = pet_kind, template_fields(pet)
    if fields is None and "Object pets" in page.get("categories", []):
        ids = [i for config in configs_named(page["title"], names) for i, n in names.items() if n == config]
        if not ids or inside is None:
            return None, "an object pet with no NPC model"
        kind, fields = "Infobox Pet", dict(template_fields(inside), id=", ".join(str(i) for i in ids))
    if fields is not None:
        if PET_CATEGORIES & set(page.get("categories", [])):
            fields = grown_up(page, fields)
        # (a pet's NPC infobox can be empty, with the ids in its pet infobox: Baby Troll)
        if pet is not None and not all_ids(fields):
            fields["id"] = template_fields(pet).get("npcid", "")
        if only_in_cutscenes(page, fields):
            return None, "only seen in cutscenes"
        if heist_disguise(page, fields):
            return None, SKIPPED_HEIST
        if paid_pet(page):
            return None, SKIPPED_PAID_PET
        if cut_minigame(page, fields):
            return None, SKIPPED_MINIGAME
        if quest_only(page, fields):
            return None, SKIPPED_QUEST_ONLY
        if examine_only(page, kind, fields):
            return None, SKIPPED_EXAMINE_ONLY
        fields = without_removed_places(fields)
        return npc_candidate(page, kind, fields, names, words)
    if inside is not None:
        item_fields = template_fields(inside)
        if (page["title"] not in TREASURE_HUNTER_NOW_IN_GAME
                and treasure_hunter_item(text, item_fields, page.get("categories", []))):
            return None, SKIPPED_TREASURE_HUNTER
        if minigame_tool(page):
            return None, "a Stealing Creation tool (a minigame variant): no card"
        if tool_variant(page):
            return None, "an upgraded, augmented, gilded or bracketed version of a tool: the plain tool has the card"
        _, bonuses = find_template(text, ["Infobox Bonuses"])
        for skipped_categories, reason in SKIPPED_POTIONS:
            if skipped_categories & set(page.get("categories", [])):
                return None, reason
        if DOSE_CATEGORIES & set(page.get("categories", [])) and UNFINISHED_POTION.search(page.get("title", "")):
            return None, "an unfinished potion: no card unless it has a use of its own (add it by hand)"
        item_fields, dose = dose_fields(page, item_fields)
        made, reason = item_candidate(page, item_fields, template_fields(bonuses or ""), words, price, drop)
        if made is not None and DOSE_CATEGORIES & set(page.get("categories", [])):
            made["desc"] = without_doses(made["desc"])
            if re.search(r"\bdoses?\b", made["desc"], re.I):
                made["notes"].append("the description still mentions doses: reword it")
        if made is not None and dose:
            made["name"] = re.sub(r"\s*\(\d+\)$", "", made["name"])
            made["notes"].append(f"the {dose}-dose version is the card's (its id and price)")
        return made, reason
    return None, "no NPC or item infobox"


def grown_up(page, fields):
    """A pet's infobox with its first adult version first (the card shows the grown pet, with its
    examine text): a version named "Adult..." ("Baby, Adolescent, Adult"; "Puppy (black), Adult
    (black)"; "Kitten, Adult, Overgrown"). A pet without one is left as it is. A legendary pet
    keeps the pet's own name from its pet infobox ("Blazehound", not "Blazehound adult")."""
    versions = {int(k[len("version"):]): plain(v) for k, v in fields.items() if re.fullmatch(r"version\d+", k)}
    adult = min((n for n, name in versions.items() if name.lower().startswith("adult")), default=None)
    if adult is None or adult == 1:
        return fields
    swapped = {}
    for key, value in fields.items():
        found = re.fullmatch(r"(.+?)(\d+)", key)
        if found and int(found.group(2)) in (1, adult):
            key = found.group(1) + str(adult if int(found.group(2)) == 1 else 1)
        swapped[key] = value
    _, details = find_template(page.get("text", ""), ["Infobox Pet details"])
    pet_name = plain(template_fields(details or "").get("name", "")).strip()
    if pet_name and "Legendary pets" in page.get("categories", []):
        swapped = {k: v for k, v in swapped.items() if not re.fullmatch(r"name\d*", k)}
        swapped["name"] = pet_name
    return swapped


# Versions of an NPC a player can't meet any more, though the wiki doesn't mark them removed: a
# one-off event dated by its year ("2011 Christmas event", "2026 April Fools"; not a yearly one
# "since 2021", like the Spring Festival), a "historical" look, or a world event that is over (The
# Bird and the Beast, the Battle of Lumbridge and its crater camp, Zamorak's demon invasion).
# Yearly events that come back (Harvest Hollow, the Spring Festival) still count.
PAST_VERSION = re.compile(r"historical|april fools|(?<!since )\b(19|20)\d\d\b|the bird and the beast"
                          r"|battle of lumbridge|lumbridge crater|demon invasion", re.I)
# The same world events, in the update a version came with (its name may not say: Armadyl's
# "Giant (Armadyl's Tower)" came with "The Bird and the Beast - World Event 2"). Not the year: an
# update's name is often dated.
PAST_UPDATE = re.compile(r"world event|the bird and the beast|battle of lumbridge|demon invasion", re.I)


def membership_tag(fields, notes):
    """The membership tag word: whether a free-to-play player can meet this NPC (or use this item).
    ["f2p"] if any version still in the game says members = No, else ["p2p"] if one says Yes, and
    [] (with a note) when the wiki does not say. A version still in the game is one not removed
    (removal2 = a date), not a past event (PAST_VERSION), and that has a location or a map:
    Gee'ka's version from The Bird and the Beast, a world event long over, doesn't make her f2p;
    Leela, still in Draynor Village in one version, is f2p. A page none of whose versions shows that (an
    item, which has no location) goes by its main version's answer (its defver's, else the first's)."""
    # (not first_version: that skips "No", which is an answer here)
    def answer(key):
        return plain(fields.get(key, "")).strip().lower()

    numbers = sorted({k[len("members"):] for k in fields if re.fullmatch(r"members\d+", k)}
                     | {k[len("version"):] for k in fields if re.fullmatch(r"version\d+", k)}, key=int)
    gone = set(removed_versions(fields)) | {n for n in numbers
                                             if PAST_VERSION.search(plain(fields.get("version" + n, "")))
                                             or PAST_UPDATE.search(plain(fields.get("update" + n, "")))}
    current = [n for n in numbers if n not in gone
               and (answer("location" + n) or answer("location")
                    or (answer("map" + n) or answer("map")) not in ("", "no"))]
    values = [answer("members" + n) or answer("members") for n in current]
    if any(v.startswith("no") for v in values):
        return ["f2p"]
    if any(v.startswith("yes") for v in values):
        return ["p2p"]
    value = next((answer(k) for k in version_keys(fields, "members") if answer(k)), "")
    if value.startswith("yes"):
        return ["p2p"]
    if value.startswith("no"):
        return ["f2p"]
    notes.append("members only or free to play is not on the page: choose F2P or P2P")
    return []


def title_bracket(title):
    """The text in brackets at the end of a title or name ("Cook (Lumbridge)" -> Lumbridge), or None."""
    bracket = re.search(r"\(([^)]+)\)$", title)
    return bracket.group(1) if bracket else None


def strip_bracket(name):
    """A title or name without its bracket ("Guard (Catherby)" -> Guard)."""
    return re.sub(r"\s*\(.*\)$", "", name)


def place_in_brackets(page, fields):
    """The place in a page title's brackets ("Cook (Lumbridge)" -> Lumbridge), if the page is
    filed under it and its locations name it (the infobox's, or a monster's spawn table: |loc=);
    None for other brackets, which only say which version it is ("(attackable)") or what it is
    part of ("(Treasure Trails)", a quest)."""
    bracket = title_bracket(page["title"])
    if bracket is None:
        return None
    spawn_rows = re.findall(r"\|\s*loc\s*=\s*([^\n|]*)", page.get("text", ""))
    locations = " ".join(numbered_fields(fields, "location") + spawn_rows)
    # (a place with no category of its own, an inn, counts when the location links to it by name:
    # "Bartender (Dancing Donkey Inn)" at [[Dancing Donkey Inn]]; so does the NPC's shop:
    # "Shopkeeper (Varrock Sword Shop)" runs [[Varrock Sword Shop]])
    shops = " ".join(numbered_fields(fields, "shop"))
    if bracket.lower() in (place.lower() for place in links(locations) + links(shops)):
        return bracket
    if bracket not in page.get("categories", []):
        return None
    return bracket if bracket.lower() in locations.lower() else None


# NPCs the game draws as scenery, not with their NPC config's model: page -> the scenery's raw model
# and animation, read from its config in the cache (see art.model in core/cards.lua); or, with no
# model, only the animation for the NPC's own model.
SCENERY_ART = {
    "Babe": {"model": 42737, "anim": 10549},        # scenery 39239, SWEPT_OXEN_COW
    "Norman": {"model": 42735, "anim": 10548},      # scenery 39238, SWEPT_OXEN_BULL
    "Bartender (Blue Moon Inn)": {"model": 51096, "anim": 1567},    # scenery 12964/95961, his NPC's model is a stub
    "Farli": {"model": 96427, "anim": 12212},      # scenery 45091, at his spit roast (SPITROAST_DWARF_NEW)
    # (at their drums, scenery 127150, DRUM_PLAYING_IDLE; 127151 plays DRUM_PLAYING_SOMBRE_IDLE, 35442)
    "The Spirit of Rhythm": {"model": 128796, "anim": 35441},
    # (HUMAN_ZOMBIE_PLAYING_PIANO, as his pianist NPC plays it; the piano is other scenery, left out)
    "Zommy 'Brains' Walker": {"anim": 35406},
}


# Pages with the same name in brackets that aren't versions of one NPC, kept out of merge_versions.
DIFFERENT_NPC = {
    "Assassin (Murder on the Border)",      # not the Assassin of Devious Minds
    "Benny (City of Um)",                   # a skeleton, not Varrock's newspaper seller
    "Benny (Snow imp)",
    "Banker (fairy)",                       # these are of another race than their namesakes
    "Guard (cave goblin)",
    "Sheep (penguins)",
    "Sheldon (pet)",                        # an Easter imp, not Sheldon the Penguin
}


def name_and_desc(page, fields, notes, versions_merge=False, places=()):
    """The card name and description (the examine text), with a note if the description needs
    work. The name is the page title when it has brackets, as the wiki uses those to tell NPCs of
    the same name apart ("Cook (Lumbridge)", "Cook (Blue Moon Inn)"), and the deck names cards
    the same way; otherwise the infobox's name, or the title. With versions_merge (NPCs, whose
    version pages become one card: see merge_versions), only a place is kept in brackets (one the
    page names, or one of `places`, the deck's location words: "Musician (Cooks' Guild)", at
    [[Varrock]]), a job's (each musician, shopkeeper or bartender is someone else: "Musician
    (Saradomin statue)"; the job is the name's last word, in ROLE_WORDS), or a title in DIFFERENT_NPC."""
    infobox_name = plain(first_version(fields, "name"))
    bracket = title_bracket(page["title"])
    if bracket and (not versions_merge or page["title"] in DIFFERENT_NPC or slug(bracket) in places
                    or ends_in_job(page["title"])
                    or place_in_brackets(page, fields)):
        name = page["title"]
    else:
        name = infobox_name or strip_bracket(page["title"])
    desc = plain(first_version(fields, "examine"))
    if not desc:
        notes.append("no examine text: write a description")
    elif len(desc) > MAX_DESC:
        notes.append(f"description is {len(desc)} letters; cards show about {MAX_DESC}")
    return name, desc


# ---------------------------------------------------------------------------------------------
# Item rarity (CONTRIBUTING, "Guidelines for items"). Each signal gives a rarity and the highest wins.
# The thresholds are all here so they are easy to tune.
# ---------------------------------------------------------------------------------------------

RARITIES = ["common", "uncommon", "rare", "epic", "legendary"]
# (the level needed gives at most epic: how hard an item is to use says little about how rare it is,
# so legendary comes from the price, the drop rate, pets and discontinued items)
LEVEL_BANDS = [(90, "epic"), (70, "rare"), (40, "uncommon")]    # level needed
# (the combat level of the monster an item drops from, for an item with no other way to gauge it: a level
# that asks for a skill, Slayer to kill it for one, uses LEVEL_BANDS; both give epic at most)
COMBAT_BANDS = [(150, "epic"), (100, "rare"), (70, "uncommon")]
PRICE_BANDS = [(50_000_000, "legendary"), (10_000_000, "epic"), (1_000_000, "rare"), (50_000, "uncommon")]
DROP_BANDS = [(2500, "legendary"), (1000, "epic"), (100, "rare"), (25, "uncommon")]  # 1 in N or rarer
ARMOUR_PRICE_FREE = 50_000_000      # (from this price an armour piece gets its price's rarity in full: see item_rarity)
PET_CATEGORY = re.compile(r"\bpets?$")
DISCONTINUED_CATEGORY = re.compile(r"discontinued|unobtainable")


def band(value, bands):
    """The rarity for a value: that of the first (highest) threshold it reaches, else common."""
    for threshold, rarity in bands:
        if value >= threshold:
            return rarity
    return "common"


def item_rarity(level=None, price=None, drop=None, discontinued=False, pet=False, shop=False, source=None,
                armour=False):
    """The suggested rarity of an item and why, as (rarity, reasons). `level` is the level needed
    (skill, or combat for gear), `price` the Grand Exchange price, `drop` N for its most common drop
    rate of 1 in N, `shop` whether a shop sells it, `source` the easiest monster or other source it drops
    from, as {"combat": its combat level, "req": the level it asks for} (for an item with no `level`
    and no shop, which is only got from what drops it); any can be None when not known. Pets and
    discontinued items are legendary. Otherwise the highest rarity any known signal gives wins (a
    level gives epic at most), with two limits on the drop rate: an item a shop sells ignores it
    (anyone can buy a mind rune, whatever monsters drop it), and one with a price is held to the
    rarity of that price, plus one step once the price is 50k or more (the corrupt dragon weapons
    drop at 1 in 28,672 and sell for a few thousand coins). For armour (`armour`) the price counts for less, so that a
    price drifting across a band's edge does not keep changing cards: it raises the rarity by one step at most above
    what the other signals give, except from 50 million up (a third age helm, a legendary by price)."""
    given = []
    if pet:
        given.append(("legendary", "a pet"))
    if discontinued:
        given.append(("legendary", "discontinued or unobtainable"))
    if level is not None:
        given.append((band(level, LEVEL_BANDS), f"level {level}"))
    if price is not None:
        given.append((band(price, PRICE_BANDS), f"GE price {price:,}"))
    if drop is not None and shop:
        given.append(("common", f"sold in a shop, so drop rate 1/{drop:,} is ignored"))
    elif drop is not None:
        rarity, held = band(drop, DROP_BANDS), ""
        if price is not None:
            worth = RARITIES.index(band(price, PRICE_BANDS))
            limit = worth + 1 if worth >= 1 else 0
            if RARITIES.index(rarity) > limit:
                rarity, held = RARITIES[limit], ", held down by its price"
        given.append((rarity, f"drop rate 1/{drop:,}{held}"))
    if source:
        tier = max(RARITIES.index(band(source.get("combat") or 0, COMBAT_BANDS)),
                   RARITIES.index(band(source.get("req") or 0, LEVEL_BANDS)))
        parts = [f"{key} {source[key]}" for key in ("combat", "req") if source.get(key)]
        given.append((RARITIES[tier], "easiest drop source: " + ", ".join(parts)))
    if not given:
        return "common", ["no signal"]
    if armour and price is not None and price < ARMOUR_PRICE_FREE:
        others = [RARITIES.index(r) for r, why in given if not why.startswith("GE price")]
        if others and RARITIES.index(band(price, PRICE_BANDS)) > max(others) + 1:
            given = [(RARITIES[max(others) + 1], why + ", held to one step above its other signals")
                     if why.startswith("GE price") else (r, why) for r, why in given]
    best = max(RARITIES.index(r) for r, _ in given)
    return RARITIES[best], [f"{why} ({rarity})" for rarity, why in given]


# The patch an Infobox Seed names -> the seed word for it (anything else is "special").
SEED_PATCH_WORDS = {
    "allotment": "allotment", "flower": "flower", "herb": "herb_patch", "hop": "hop", "hops": "hop",
    "bush": "bush", "tree": "tree", "fruit tree": "fruit_tree", "cactus": "cacti", "cacti": "cacti",
    "mushroom": "mushroom", "special": "special", "vine flower": "vine_flower", "vine herb": "vine_herb",
    "vine bush": "vine_bush", "fertile soil": "fertile_soil", "farming patch": "dungeoneering_patch",
    "dungeoneering": "dungeoneering_patch", "farming patch (dungeoneering)": "dungeoneering_patch",
    "berry planter": "berry_planter", "arc": "berry_planter",
}


# The region a kind of seed grows in, when that is the only place for it.
SEED_REGIONS = {"berry_planter": "the_arc", "vine_flower": "karamja", "vine_bush": "karamja", "vine_herb": "karamja"}


def seed_patch(text, allowed):
    """The seed word for the patch in the page's Infobox Seed ("herb" -> herb_patch), "special" if
    it is none of the known patches, or None if the page has no Infobox Seed."""
    _, inside = find_template(text or "", ["Infobox Seed"])
    if not inside:
        return None
    patch = re.sub(r"\s+", " ", plain(template_fields(inside).get("patch", "")).lower().replace("_", " ")).strip()
    word = SEED_PATCH_WORDS.get(patch)
    if word is None:
        # (a vine patch worded another way: "flower vine", "vine (herb)")
        kind = next((k for k in ("flower", "herb", "bush") if k in patch), None) if "vine" in patch else None
        word = f"vine_{kind}" if kind else "special"
    return word if word in allowed else None


def seed_requirements(text, skill_words):
    """What planting a seed takes, from the Infobox Seed on its page: (skills, level). The skill is
    the one in brackets after what it grows ("Arbuck (Farming)"), else Farming: when there is no
    bracket, or the bracket only tells the wiki's pages apart ("Potato cactus (Plant)")."""
    _, inside = find_template(text or "", ["Infobox Seed"])
    if not inside:
        return [], None
    fields = template_fields(inside)
    found = re.search(r"\d+", plain(fields.get("level", "")))
    bracket = re.search(r"\(([A-Za-z]+)\)", plain(fields.get("grown", "")))
    word = bracket.group(1).lower() if bracket else "farming"
    if word not in skill_words:
        word = "farming"
    return ([word] if word in skill_words else []), (int(found.group()) if found else None)


# What gets an item when nothing makes it: the infobox that shows it (and the skill that gets it).
GATHER_INFOBOXES = (("Infobox logs", "woodcutting"), ("Infobox Logs", "woodcutting"), ("Fishing info", "fishing"),
                    ("Mining info", "mining"), ("Infobox ore", "mining"), ("Infobox Ore", "mining"),
                    ("Infobox Dungeoneering ore", "mining"))
# How a grimy herb's page words the level to grow it: "at level 50 Farming", "[[Farming]] level of 26",
# "with 67 [[Farming]]", "requiring farming level 65" (the skill may be a link, or "Dungeoneering/Farming|Farming").
_FARMING = r"(?:\[\[)?(?:[^\]|\[]+\|)?Farming(?:\]\])?"
FARMING_LEVEL = (re.compile(r"level\s+(\d+)\s+" + _FARMING, re.I), re.compile(_FARMING + r"\s+level\s+of\s+(\d+)", re.I),
                 re.compile(r"\bwith\s+(?:a\s+)?(\d+)\s+" + _FARMING, re.I), re.compile(r"\bfarming\s+level\s+(\d+)", re.I))


def farming_level(text):
    """The Farming level to grow a herb, from the sentence of its page about planting, growing or
    harvesting it, or None."""
    for sentence in re.split(r"(?<=[.!?])\s+|\n", text or ""):
        if re.search(r"seed|grown|harvest|plant", sentence, re.I):
            for pattern in FARMING_LEVEL:
                found = pattern.search(sentence)
                if found:
                    return int(found.group(1))
    return None


def gather_requirements(text, skill_words, categories=()):
    """What getting an item takes when no recipe or seed gives it: (skills, level), from the infobox of
    the logs, fish or ore on its page (the main catch's `level`: a version has level1, level2..., and
    a fish's swarm and whirlpool versions catch it far below its level). An ore's
    infobox only names the rock's page ("Infobox Ore|Promethium rock"), so its level is the sentence
    beside it: "requires level 90 Mining", with or without a link on the skill (the same skill; any
    other skill in the text is something else), or "no Mining requirement", which is level 1. For a
    fish with no infobox of its own (a page in the category Fish) it is the sentence "requires level 95
    Fishing to catch". For a grimy herb (a page in the category Herbs) it is the Farming level to grow it: how it is obtained,
    not the Herblore level to clean it, which is a use. Only how an item is obtained counts, never what
    it is used for (the Smithing level to smelt corrupted ore). ([], None) if none."""
    text = text or ""
    for name, skill in GATHER_INFOBOXES:
        _, inside = find_template(text, [name])
        if inside is None or skill not in skill_words:
            continue
        found = {key: int(m.group()) for key, value in template_fields(inside).items()
                 if re.fullmatch(r"level\d*", key) for m in [re.search(r"\d+", plain(value))] if m}
        # (the main catch: a fish's page has a version for each spot and the swarm and whirlpool ones, which
        # catch it far below its level, so the first version's level, else the plain `level`, not the lowest)
        main = found.get("level1", found.get("level", min(found.values()) if found else None))
        levels = [main] if main is not None else []
        if not levels:
            said = re.search(r"(?:requires?|requiring)\s+(?:at\s+least\s+)?level\s+(\d+)\s+(?:\[\[)?" + skill
                             + r"\b", text, re.I)
            if said:
                levels = [int(said.group(1))]
            elif re.search(r"\bno\s+(?:\[\[)?" + skill + r"(?:\]\])?\s+requirement", text, re.I):
                levels = [1]
        if levels:
            return [skill], levels[0]
    if "Fish" in categories and "fishing" in skill_words:
        # (a fish with no infobox of its own: Raw tiger shark "requires level 95 Fishing to catch")
        said = re.search(r"(?:requires?|requiring)\s+(?:at\s+least\s+)?level\s+(\d+)\s+(?:\[\[)?Fishing\b", text, re.I)
        if said:
            return ["fishing"], int(said.group(1))
    if "Herbs" in categories and "farming" in skill_words:
        level = farming_level(text)
        if level is not None:
            return ["farming"], level
    return [], None


def recipe_requirements(text, titles, skill_words):
    """What making an item takes, from the Infobox Recipe templates on its page: (skills, level).
    Only recipes with the item among their outputs count (not the ones that use it). `skills` are
    the allowed skill words of those recipes, in order; `level` is the level of the easiest recipe
    (the highest skill level it asks for), or None if the page has none."""
    wanted = {t.lower() for t in titles if t}
    skills, levels = [], []
    for inside in find_templates(text or "", ["Infobox Recipe"]):
        fields = template_fields(inside)
        # (also without a bracket: a recipe making "Prayer potion (3)" is for the "Prayer potion" page)
        made = [plain(v) for k, v in fields.items() if re.fullmatch(r"output\d*", k)]
        outputs = {m.lower() for m in made} | {strip_bracket(m).lower() for m in made}
        if not outputs & wanted:
            continue
        needed = []
        for key, value in fields.items():
            number = re.fullmatch(r"skill(\d+)", key)
            word = plain(value).lower()
            if number and word in skill_words:
                if word not in skills:
                    skills.append(word)
                level = re.search(r"\d+", plain(fields.get("skill" + number.group(1) + "lvl", "")))
                if level:
                    needed.append(int(level.group()))
        if needed:
            levels.append(max(needed))
    return skills, (min(levels) if levels else None)


DROPS = CACHE / "drops.json"


def drop_n(value):
    """The N of a drop rate "1 in N" from a DropsLine `rarity` ("1/384", "8/128", "44.5/128",
    "5%"), or None for "Always", "Unknown" and anything else that is not a number."""
    value = plain(value).replace(",", "").lstrip("~≈ ")
    found = re.fullmatch(r"([\d.]+)\s*/\s*([\d.]+)", value)
    try:
        if found:
            n = float(found.group(2)) / float(found.group(1))
        else:
            found = re.fullmatch(r"([\d.]+)\s*%", value)
            n = 100 / float(found.group(1)) if found else None
    except (ValueError, ZeroDivisionError):
        return None
    return n if n else None


def drop_rates(text):
    """{ item name (lower case): N } from the DropsLine templates of a page, N the most common
    (smallest) of its rates there. Quantities, notes and the lines with no rate are ignored."""
    rates = {}
    for match in re.finditer(r"\{\{\s*DropsLine\s*\|", text or ""):
        _, inside = find_template(text[match.start():], ["DropsLine"])
        fields = template_fields(inside or "")
        name, n = plain(fields.get("name", "")).lower(), drop_n(fields.get("rarity", ""))
        if name and n:
            rates[name] = min(rates.get(name, n), n)
    return rates


def remember_drops(pages):
    """Adds the drop rates of these pages to dev/wiki_cache/drops.json (keeping the most common rate
    of each item over everything read: the easiest way to get it is what counts) and returns all
    of it, { name: N }."""
    known = json.loads(DROPS.read_text(encoding="utf-8")) if DROPS.exists() else {}
    for page in pages.values():
        for name, n in drop_rates(page.get("text", "")).items():
            known[name] = min(known.get(name, round(n, 1)), round(n, 1))
    DROPS.parent.mkdir(parents=True, exist_ok=True)
    DROPS.write_text(json.dumps(known, indent=1, sort_keys=True), encoding="utf-8")
    return known


def linked_pages(text, until=None):
    """The titles of the pages a list page names, in order and without repeats. With `until`, only
    the text before the heading of that name counts (ValueError if there is no such heading).
    On a page of tables (like Bosses), a row's name is its second cell, after the picture, so the
    pages linked from descriptions, drops and the like are not taken. Without tables, every
    link counts. Links to files, categories and other namespaces are left out."""
    if until:
        heading = re.search(r"^(=+)[ \t]*" + re.escape(until) + r"[ \t]*\1[ \t]*$", text, re.M | re.I)
        if heading is None:
            raise ValueError(f'no "{until}" heading found')
        text = text[:heading.start()]
    targets = []
    if re.search(r"^\{\|", text, re.M):
        for row in re.split(r"^\|-.*$", text, flags=re.M)[1:]:
            cells = [line[1:].strip() for line in row.splitlines() if re.match(r"\|(?![-}+])", line)]
            link = re.fullmatch(r"\[\[([^\[\]|]+)(?:\|[^\[\]]*)?\]\]", cells[1]) if len(cells) > 1 else None
            # (a name made with the plink template, {{plink|Bronze bar}}, as the Bars page does; what follows it, an
            # amount like "x 5", is not part of the name)
            link = link or (re.match(r"\{\{plink[a-z]*\|([^|{}]+)(?:\|[^{}]*)?\}\}", cells[1]) if len(cells) > 1 else None)
            # (a table with no picture cell, as on the Necromancy weapons page, has the name in its first cell)
            link = link or (re.match(r"\{\{plink[a-z]*\|([^|{}]+)(?:\|[^{}]*)?\}\}", cells[0]) if cells else None)
            if link:
                targets.append(link.group(1))
    else:
        targets = re.findall(r"\[\[([^\[\]|]+)", text)
    titles = []
    for target in targets:
        title = target.split("#")[0].replace("_", " ").strip()
        if title and ":" not in title and title not in titles:
            titles.append(title)
    return titles


SHOP_ITEMS = ROOT / "dev" / "shop_items.json"      # what the shops sell, reduced (committed: see fetch_shops)
STORELINE_ROWS = 5000                               # rows of the storeline bucket asked for in one request


def shop_price(text):
    """A shop's price as a whole number of coins ("1,500" is 1500), or None for words ("not", "free")."""
    text = (text or "").strip().replace(",", "")
    return int(text) if re.fullmatch(r"\d+", text) else None


def no_stock(row):
    """Whether a storeline row says the shop starts with none of the item (a "store_stock" of 0): it only
    takes the item in from players, as the Hollow Hill's shop does with Dragon bones, so it sells nothing.
    A row with no stock written, or a stock that never runs out, is not this."""
    stock = str(row.get("store_stock") or "").strip()
    return bool(re.fullmatch(r"0+", stock)) and not row.get("store_stock_infinite")


def fold_storeline(items, row):
    """Adds one row of the storeline bucket to `items`: { item name in lower case: {"price": the
    cheapest, "shops": how many sell it, "infinite": whether any never runs out, "members": whether
    every one is members only} }. Rows of shops that are gone, prices in anything but coins
    (RuneCoins, tokens, points) and shops that start with none of the item (see no_stock) are left out.
    A price of 0 is a free starter item (Tutorial Island's bronze dagger), not what the item costs: it
    counts as a shop but not as the price."""
    if row.get("is_historical") or no_stock(row):
        return
    name = plain(str(row.get("sold_item") or "")).lower()
    currency = row.get("store_currency") or []
    currency = [currency] if isinstance(currency, str) else currency
    price = shop_price(str(row.get("store_sell_price") or ""))
    if not name or "coins" not in [str(c).lower() for c in currency] or price is None:
        return
    item = items.setdefault(name, {"price": None, "shops": 0, "infinite": False, "members": True})
    if price > 0:
        item["price"] = price if item["price"] is None else min(item["price"], price)
    item["shops"] += 1
    item["infinite"] = item["infinite"] or bool(row.get("store_stock_infinite"))
    item["members"] = item["members"] and bool(row.get("is_members_only"))


def write_shop_items(items):
    """dev/shop_items.json, one item to a line in name order, so a change shows only that item."""
    lines = [f"  {json.dumps(name, ensure_ascii=False)}: {json.dumps(items[name], ensure_ascii=False)}"
             for name in sorted(items)]
    SHOP_ITEMS.write_bytes(("{\n" + ",\n".join(lines) + "\n}\n").encode("utf-8"))


_shop_items = None


def shop_items():
    """What the shops sell (dev/shop_items.json, see fetch_shops), by item name in lower case; read once."""
    global _shop_items
    if _shop_items is None:
        _shop_items = json.loads(SHOP_ITEMS.read_text(encoding="utf-8")) if SHOP_ITEMS.exists() else {}
    return _shop_items


def sold_in_shop(name):
    """Whether a shop sells an item of this name (with or without a bracket after it)."""
    items = shop_items()
    return name.lower() in items or strip_bracket(name).lower() in items


def fetch_shops(wiki, refresh):
    """What the shops sell (see fold_storeline), from the storeline bucket, 5,000 rows to a request.
    Only the columns the rarity rules need are asked for, and each row is folded into its item and
    dropped, so what is kept is a record per item, not the rows. The work so far is kept in
    dev/wiki_cache/buckets/storeline.json (with the offset, so a run the request limit stops carries
    on), and a finished read is written to dev/shop_items.json. Returns the items."""
    state = None if refresh else read_cache("buckets", "storeline")
    if state is None:
        state = {"complete": False, "offset": 0, "rows": 0, "items": {}}
    while not state["complete"]:
        answer = wiki.get({"action": "bucket", "query": (
            "bucket('storeline').select('sold_item', 'store_sell_price', 'store_currency', 'store_stock_infinite',"
            " 'store_stock', 'is_members_only', 'is_historical')"
            f".orderBy('sold_item', 'asc').limit({STORELINE_ROWS}).offset({state['offset']}).run()")})
        if answer is None:
            print("request limit reached: run again to carry on")
            break
        rows = answer.get("bucket", [])
        for row in rows:
            fold_storeline(state["items"], row)
            if no_stock(row) and not row.get("is_historical"):
                state["no_stock"] = state.get("no_stock", 0) + 1      # (kept in the cache to show what was left out)
        state["offset"] += len(rows)
        state["rows"] += len(rows)
        state["complete"] = len(rows) < STORELINE_ROWS
        write_cache("buckets", "storeline", state)
        print(f"  {state['rows']} rows read, {len(state['items'])} items on sale")
    if state["complete"]:
        write_shop_items(state["items"])
    return state["items"]


DROP_ITEMS = ROOT / "dev" / "drop_items.json"      # where items drop and how often, reduced (committed)
SITE_CARDS = ROOT / "docs" / "cards.json"          # the deck as the site has it: the item names to ask aboutDROP_BATCH = 40                                    # item names asked for in one request of the dropsline bucket
DROPLINE_ROWS = 5000                               # rows of it a request returns at most
RATE = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*/\s*(\d[\d,]*(?:\.\d+)?)")


def rarity_ns(text):
    """The N (1 in N) of every rate in a dropsline's "Rarity": "Always" is 1, "1/9.72" is 9.72, a range
    ("1/30.7-1/28.9") gives both ends, "5%" is 20. A name ("Rare", "Varies") gives none."""
    text = plain(str(text or ""))
    if re.fullmatch(r"\s*always\s*", text, re.I):
        return [1.0]
    ns = []
    for top, bottom in RATE.findall(text):
        try:
            ns.append(float(bottom.replace(",", "")) / float(top.replace(",", "")))
        except (ValueError, ZeroDivisionError):
            pass
    ns += [100 / float(p) for p in re.findall(r"(\d+(?:\.\d+)?)\s*%", text) if float(p) > 0]
    return ns


def historical_source(name):
    """Whether a dropline's source is one the wiki hides by default ("WildyWyrm (2011, historical)")."""
    return bool(re.search(r"historical|non-permanent", name or "", re.I))


def dropline_kept(row):
    """The part of a dropline row worth keeping: (item name in lower case, [source, rarity, kinds, levels]),
    or None for a row with no item. `kinds` and `levels` are the line's "Drop type" and "Drop level". The
    rarity is the line's "Rarity" followed by its alternative rates ("Alt Rarities": the Camel staff's
    1/10,000 is 1/1,940 on a Slayer task, shown as the range 1/10,000-1/1,940), all of which count."""
    name = plain(str(row.get("item_name") or "")).lower()
    try:
        line = json.loads(row.get("drop_json") or "{}")
    except ValueError:
        return None
    if not name:
        return None
    rarity = str(line.get("Rarity") or "")
    alternatives = [str(a.get("text") or "") for a in line.get("Alt Rarities") or [] if isinstance(a, dict)]
    if not alternatives and line.get("Alt Rarity"):
        alternatives = [str(line["Alt Rarity"])]
    if alternatives and not re.fullmatch(r"\s*always\s*", rarity, re.I):
        rarity = " ".join([rarity] + alternatives)
    return name, [str(row.get("page_name") or ""), rarity, line.get("Drop type"), line.get("Drop level")]


# Kinds of source that hand an item over indirectly: a reward, a shop's stock, a Squeal of Fortune or
# Treasure Hunter prize, a search. A chest that gives 1,497 in 1,500 says nothing about how hard the item is
# to get, so these are left out.
INDIRECT_KINDS = {"reward", "store", "sof", "th", "search"}


def source_difficulty(kinds, groups):
    """(tier, combat level, requirement) of one source: a monster's combat level (COMBAT_BANDS) and the
    highest level any other kind asks for (Slayer to kill it, Hunter to catch it; LEVEL_BANDS), the tier
    the higher of the two (0 common to 3 epic). The lowest level of a kind is used (a source with
    several versions). None for a source that gives no level."""
    combat, req = None, None
    for kind, group in zip(kinds, groups):
        numbers = [n for n in (group if isinstance(group, list) else [group]) if isinstance(n, (int, float))]
        if numbers and isinstance(kind, str):
            if kind == "combat":
                combat = min(numbers)
            else:
                req = max(req or 0, min(numbers))
    if combat is None and req is None:
        return None
    tier = max(RARITIES.index(band(combat or 0, COMBAT_BANDS)), RARITIES.index(band(req or 0, LEVEL_BANDS)))
    return tier, combat, req


def reduce_drops(rows):
    """{ item name in lower case: {"common": the most common rate's N, "rarest": the rarest rate's N,
    "sources": how many lines, "levels": the lowest level any source asks, by kind, "easy": the easiest
    source's {"combat", "req"} (see source_difficulty)} } from the lines
    kept for each item (dropline_kept). Sources the wiki hides (historical_source) and indirect ones
    (INDIRECT_KINDS) are left out. A line's
    "Drop level" is a list of levels for each kind in its "Drop type": [[85], [65]] with ["combat",
    "slayer"] is a monster of combat level 85 that needs Slayer 65 to kill."""
    items = {}
    for name, lines in rows.items():
        for source, rarity, kinds, groups in lines:
            if historical_source(source) or (isinstance(kinds, list) and kinds and set(kinds) <= INDIRECT_KINDS):
                continue
            item = items.setdefault(name, {"common": None, "rarest": None, "sources": 0})
            item["sources"] += 1
            ns = rarity_ns(rarity)
            if ns:
                low, high = round(min(ns), 1), round(max(ns), 1)
                item["common"] = low if item["common"] is None else min(item["common"], low)
                item["rarest"] = high if item["rarest"] is None else max(item["rarest"], high)
            if isinstance(kinds, list) and isinstance(groups, list):
                hard = source_difficulty(kinds, groups)
                if hard and ("easy" not in item or hard[0] < item["_tier"]):
                    item["_tier"] = hard[0]
                    item["easy"] = {key: value for key, value in (("combat", hard[1]), ("req", hard[2])) if value}
                for kind, group in zip(kinds, groups):
                    numbers = [n for n in (group if isinstance(group, list) else [group]) if isinstance(n, (int, float))]
                    if numbers and isinstance(kind, str):
                        levels = item.setdefault("levels", {})
                        levels[kind] = min(levels.get(kind, min(numbers)), min(numbers))
    for item in items.values():
        item.pop("_tier", None)
    return items


def write_drop_items(items):
    """dev/drop_items.json, one item to a line in name order (a whole number written as one)."""
    def tidy(item):
        return {k: (int(v) if isinstance(v, float) and v == int(v) else v) for k, v in item.items()}
    lines = [f"  {json.dumps(name, ensure_ascii=False)}: {json.dumps(tidy(items[name]))}" for name in sorted(items)]
    DROP_ITEMS.write_bytes(("{\n" + ",\n".join(lines) + "\n}\n").encode("utf-8"))


def fetch_item_drops(wiki, names, refresh):
    """Where each of these items drops and how often, from the dropsline bucket (the table the wiki's
    "Drop sources" shows on an item's page, which is not in the page's text), `DROP_BATCH` names to a
    request and more requests for a batch with more than `DROPLINE_ROWS` rows. The lines worth keeping
    (dropline_kept: source, rate, kinds and levels) are in dev/wiki_cache/buckets/dropsline_rows.json,
    with the names done, so a run the request limit stops carries on, and a rule about what to keep
    or count (reduce_drops) can change without asking again. The reduced result is written to
    dev/drop_items.json. Returns (the items, whether every name was asked)."""
    state = None if refresh else read_cache("buckets", "dropsline_rows")
    if state is None:
        state = {"asked": [], "rows": {}}
    asked = set(state["asked"])
    todo = [name for name in names if name not in asked]
    print(f"{len(names)} items, {len(todo)} still to ask about")
    for start in range(0, len(todo), DROP_BATCH):
        batch = todo[start:start + DROP_BATCH]
        either = ", ".join("{'item_name', " + json.dumps(name, ensure_ascii=False) + "}" for name in batch)
        found, offset = {}, 0
        while True:
            answer = wiki.get({"action": "bucket", "query": (
                f"bucket('dropsline').select('item_name', 'page_name', 'drop_json').where(bucket.Or({either}))"
                f".limit({DROPLINE_ROWS}).offset({offset}).run()")})
            if answer is None:
                print("request limit reached: run again to carry on")
                return reduce_drops(state["rows"]), False
            rows = answer.get("bucket", [])
            for row in rows:
                kept = dropline_kept(row)
                if kept:
                    found.setdefault(kept[0], []).append(kept[1])
            offset += len(rows)
            if len(rows) < DROPLINE_ROWS:
                break
        state["rows"].update(found)
        state["asked"] += batch
        write_cache("buckets", "dropsline_rows", state)
        print(f"  {len(state['asked'])} of {len(names)} items asked, {len(state['rows'])} with a source")
    items = reduce_drops(state["rows"])
    write_drop_items(items)
    return items, True


_drop_items = None


def drop_items():
    """Where items drop (dev/drop_items.json, see fetch_item_drops), by item name in lower case; read once."""
    global _drop_items
    if _drop_items is None:
        _drop_items = json.loads(DROP_ITEMS.read_text(encoding="utf-8")) if DROP_ITEMS.exists() else {}
    return _drop_items


def common_drop(name, drops=None):
    """N for an item's most common drop rate: from every source the wiki lists (dev/drop_items.json), else
    from the monster pages read (`drops`, dev/wiki_cache/drops.json). None if neither knows one."""
    item = drop_items().get(name.lower())
    if item and item.get("common"):
        return item["common"]
    return (drops or {}).get(name.lower())


GEP_BATCH = 25       # prices asked for in one request
GEP_MARK = "@@"      # put round each answer so they can be told apart


def price_name(fields, title):
    """The name to ask the Grand Exchange price of: the infobox's default version, else its first
    name, else the page title. None if the name can't go in a template call."""
    name = plain(first_version(fields, "name")) or title
    return None if re.search(r"[|={}]", name) else name


def read_price(text):
    """A price from the wiki's {{GEP|item}} answer ("390", "1,234"), or None if it is not a plain
    number (an item that is not on the Grand Exchange gives words or nothing)."""
    text = (text or "").strip()
    return int(text.replace(",", "")) if re.fullmatch(r"\d[\d,]*", text) else None


def fetch_prices(wiki, names, refresh):
    """The Grand Exchange price of each item name, as { name: price or None }, by asking the wiki
    to expand {{GEP|name}}. Answers are kept in dev/wiki_cache; names not asked yet when the
    run's request limit is used up are left out."""
    prices, wanted = {}, []
    for name in dict.fromkeys(names):
        cached = None if refresh else read_cache("prices", name)
        if cached is not None:
            prices[name] = cached["price"]
        else:
            wanted.append(name)
    for start in range(0, len(wanted), GEP_BATCH):
        batch = wanted[start:start + GEP_BATCH]
        text = "".join(f"{GEP_MARK}{{{{GEP|{n}}}}}{GEP_MARK}" for n in batch)
        answer = wiki.get({"action": "expandtemplates", "prop": "wikitext", "text": text})
        if answer is None:
            print(f"  request limit reached; {len(wanted) - start} prices left for next time")
            break
        found = re.findall(re.escape(GEP_MARK) + "(.*?)" + re.escape(GEP_MARK),
                           answer.get("expandtemplates", {}).get("wikitext", ""), re.S)
        if len(found) != len(batch):
            print(f"  asked for {len(batch)} prices and got {len(found)} answers; skipping this batch")
            continue
        for name, value in zip(batch, found):
            prices[name] = read_price(value)
            write_cache("prices", name, {"price": prices[name], "fetched": time.strftime("%Y-%m-%d")})
    return prices


# The combat style of gear, from the "class" of its Infobox Bonuses.
COMBAT_STYLE_WORDS = {"melee": "melee_gear", "ranged": "ranged_gear", "magic": "magic_gear",
                      "necromancy": "necromancy_gear", "hybrid": "hybrid_gear"}


def gear_requirements(bonuses, skill_words):
    """What wearing an item takes, from its Infobox Bonuses `requirements` ({{sc|attack|70}}, or
    "60 {{Skill clickpic|Attack}}, 40 {{Skill clickpic|Strength}}"): (skills, level). The level is the
    highest one asked for, None if there is none."""
    skills, levels = [], []
    text = bonuses.get("requirements", "")
    found = re.findall(r"\{\{\s*sc\s*\|\s*([A-Za-z]+)\s*\|\s*(\d+)", text)
    found += [(skill, level) for level, skill in re.findall(r"(\d+)\s*\{\{\s*Skill clickpic\s*\|\s*([A-Za-z]+)", text, re.I)]
    for skill, level in found:
        if skill.lower() in skill_words:
            if skill.lower() not in skills:
                skills.append(skill.lower())
            levels.append(int(level))
    return skills, (max(levels) if levels else None)


def item_candidate(page, fields, bonuses, words, price=None, drop=None):
    """A candidate from an item page. The ids go to the plugin, which knows the items' config
    names. Tags: the item category words from its equipment slot and its wiki categories, and the
    skills whose categories it is in."""
    notes = []
    ids = all_ids(fields)
    if not ids:
        return None, "no item id on the page"
    if len(ids) > 1:
        notes.append(f"{len(ids)} item ids listed; using the first")
    name, desc = name_and_desc(page, fields, notes)

    explicit = set()        # (the words the wiki's own categories give, not the Disassembly ones: see the ingredient below)
    found = list(SLOT_WORDS.get(plain(bonuses.get("slot", "")).lower(), []))
    style = plain(bonuses.get("style", "")).lower()
    if "ammunition" in found:
        found += ["arrow"] if "arrow" in style else ["bolt"] if "bolt" in style else []
    combat = COMBAT_STYLE_WORDS.get(re.split(r"\W+", plain(bonuses.get("class", "")).lower())[0])
    if combat and combat in words["item_category"]:
        found.append(combat)
    if plain(fields.get("edible", "")).lower().startswith("yes"):
        found.append("food")
    patch = seed_patch(page.get("text", ""), set(words["item_category"]))
    if patch:
        found += ["seed", patch]
    cosmetic = [c for c in page.get("categories", [])
                if COSMETIC_CATEGORY.search(c.lower()) and not CAN_HAVE_COSMETICS.search(c.lower())]
    novelty = [c for c in page.get("categories", []) if NOVELTY_CATEGORY.search(c.lower())]
    if not novelty and strip_bracket(page["title"]).lower() in NOVELTY_PAGES:
        novelty = ["a known joke item"]
    if novelty and "novelty" in words["item_category"]:
        found = ["novelty"] + (["fashion"] if cosmetic else [])
        notes.append(f"looks like a novelty item ({novelty[0]}): tagged novelty, not weapon: check it is not used to fight")
    elif cosmetic:
        found = ["fashion"]
        notes.append(f"looks like a cosmetic ({cosmetic[0]}): tagged fashion only")
    else:
        # (the kind of item the page's Disassembly box says it is, "Potions" or "food", counts like a category)
        _, disassembly = find_template(page.get("text", ""), ["Disassembly"])
        kinds = [plain(template_fields(disassembly or "").get("category", ""))]
        for category in page.get("categories", []) + [k for k in kinds if k]:
            name_part = category.lower().removeprefix("disassemble category/")
            before = len(found)
            for key, keyed in ITEM_CATEGORY_WORDS.items():
                if re.search(r"\b" + re.escape(key) + r"\b", name_part):
                    found += keyed
            found += ITEM_EXACT_CATEGORY_WORDS.get(category.lower(), [])
            if category in page.get("categories", []) and not category.lower().startswith("disassemble category/"):
                explicit.update(found[before:])
        # (the kind of material a page's own categories give (Hides, Bones and ashes) wins over the one its Disassembly
        # box gives, which is only what it disassembles into: a hide disassembles into logs, a batwing into planks)
        own_kinds = explicit & MATERIAL_KINDS
        if own_kinds:
            found = [w for w in found if w not in MATERIAL_KINDS or w in own_kinds]
            if "raw_material" in explicit and "processed_material" not in explicit:
                found = [w for w in found if w != "processed_material"]
        # (a drink is not food: a page in both Food and Drinks is a drink)
        if "drink" in found:
            found = [w for w in found if w != "food"]
        # (nor is a potion, though its infobox says it can be eaten (drunk))
        if "potion" in found:
            found = [w for w in found if w not in ("food", "meal", "baked_goods", "fruit_veg", "raw_food")]
        # (a pie dish is a tool and a pie shell is made to be filled, neither is a pie, though the wiki files them under Pie)
        if re.search(r"\bpie (dish|shell)\b", strip_bracket(name).lower()):
            found = [w for w in found if w not in ("food", "baked_goods")]
            if re.search(r"\bpie dish\b", strip_bracket(name).lower()):
                found.append("tool")
        # (a pie no category says is food: Raw admiral pie has only Items and Recipes)
        if not found and FOOD_NAME_KINDS[1][0].search(strip_bracket(name).lower()):
            found.append("food")
        # (junk is all it is: a failed recipe, burnt food, what the wiki calls useless)
        if "junk" in found or JUNK_NAME.search(strip_bracket(name).lower() + " " + name.lower()):
            found = ["junk"]
            notes.append("junk: no use in the game: check it")
        # (bait, swamp paste and fish offcuts are used up by what they do: consumable, not food)
        if re.search(r"\b(bait|swamp paste|fish offcuts)$", strip_bracket(name).lower()):
            found = ["consumable"]
            notes.append("looks like a consumable (bait, swamp paste): check it")
        # (dough is made to be baked, not eaten: an intermediate, a processed ingredient)
        if "food" in found and re.search(r"\bdough\b", strip_bracket(name).lower()):
            found = ["processed_material", "ingredient"] + [
                w for w in found if w not in ("food", "meal", "baked_goods", "fruit_veg", "fish", "meat")]
            notes.append("dough: a processed ingredient, not food: check it")
        # (a food no category says the kind of: the wiki's Produce is fruit and vegetables, else the name often says.
        # Not an ingredient, which is decided below: in Cooking with no category of its own that says food, it is one)
        if ("food" in found and (INGREDIENT_CATEGORY not in page.get("categories", []) or "food" in explicit)
                and not {"meal", "baked_goods", "fruit_veg", "fish", "meat"} & set(found)):
            lowered = strip_bracket(name).lower()
            if "Produce" in page.get("categories", []):
                found.append("fruit_veg")
            else:
                for pattern, kind in FOOD_NAME_KINDS:
                    if pattern.search(lowered):
                        found.append(kind)
                        notes.append(f"food kind {kind} taken from the name: check it")
                        break
                else:
                    # (nothing says the kind: most of what is left is a dish, so suggest meal and say it is a guess)
                    found.append("meal")
                    notes.append("food kind not found: meal is a guess, check it")
        # (a raw meat or fish is a raw material, not food: raw_materials/meat or fish. A pie or a meal with meat in its
        # name is not)
        raw_kind = ("meat" if "meat" in found and "fish" not in found
                    else "fish" if "fish" in found and "meat" not in found else None)
        if (raw_kind and not {"meal", "baked_goods", "fruit_veg"} & set(found)
                and ("Uncooked food" in page.get("categories", []) or RAW_NAME.search(name.lower()))):
            found = ["raw_material"] + [w for w in found if w not in ("food", "raw_material")]
            notes.append(f"raw {raw_kind}: a raw material, not food: check it")
        # (any other food named raw or uncooked, or a part-made pie, is raw_food in place of its kind: a raw pie, a raw
        # soup, a raw potato. An ingredient is not: that is decided below)
        if "food" in found:
            if (RAW_NAME.search(name.lower()) or "Uncooked food" in page.get("categories", [])
                    or (PART_NAME.search(name.lower()) and "baked_goods" in found)):
                kinds = ("meal", "baked_goods", "fruit_veg")
                found = [w for w in found if w not in kinds] + ["raw_food"]
                notes.append("raw food: not cooked yet: check it")
        # (an herb is not food, though the Disassembly box may call it that)
        if "herb" in found:
            found = [w for w in found if w != "food"]
    # (an ingredient is cooked with, not eaten: in the category Cooking with no category of its own that makes it a food
    # or a drink (the Disassembly one calls barley and sweetcorn "food", which is only what they disassemble into), and
    # not worn. raw_material and ingredient, or processed_material if a recipe makes it, below)
    # (a dish named raw or uncooked, with no category of its own that says what it is, is raw_food: Uncooked cake)
    if (INGREDIENT_CATEGORY in page.get("categories", []) and "junk" not in found and not found
            and RAW_NAME.search(name.lower()) and not DOUGH_NAME.search(name.lower())
            and not RAW_INGREDIENT_NAME.search(strip_bracket(name).lower())
            and plain(fields.get("equipable", "")).lower() != "yes"):
        found = ["food", "raw_food"]
        notes.append("raw food: not cooked yet: check it")
    if (INGREDIENT_CATEGORY in page.get("categories", []) and "junk" not in found and "raw_food" not in found
            and not NOT_AN_INGREDIENT & explicit and plain(fields.get("equipable", "")).lower() != "yes"):
        found = ["raw_material", "ingredient"] + [w for w in found if w not in ("food", "raw_food", "raw_material", "ingredient")]
        notes.append("an ingredient (wiki category Cooking): check it is not a tool or a food")
    # (mined and nothing says what it is: sandstone, granite, rune essence. A raw material, but check it)
    if not found and "Mining" in page.get("categories", []) and plain(fields.get("equipable", "")).lower() != "yes":
        found = ["raw_material"]
        notes.append("filed under Mining: a raw material, check it is not treasure or a tool")
    # (a metal bar or a plank: named "... bar" or "... plank" and filed under the skill that makes it. Nothing else says
    # so: the wiki has no category of bars or planks, and a bar's Disassembly box says planks. A processed material and
    # that kind, whatever else the categories guessed (a refined plank is only an intermediate, a bar only an
    # ingredient, there); only what it is for (a quest, a minigame) is kept)
    material_name = strip_bracket(name).lower()
    for name_pattern, material_kind, material_categories in MATERIAL_NAMES:
        if (re.search(name_pattern, material_name) and not {"food", "drink"} & set(found)
                and material_categories & set(page.get("categories", []))):
            found = ["processed_material", material_kind] + [
                w for w in found if w in ("quest_item", "minigame", "treasure_trail", "slayer_drop", "discontinued")]
            notes.append(f"a {material_kind}: a processed material and a {material_kind}: check it")
            break
    # (a weapon whose categories gave no kind gets it from its name: Adamant claws -> claw)
    kind_words = {w for pair in ITEM_CATEGORY_WORDS.values() for w in pair if w in WEAPON_KIND_WORDS}
    if "weapon" in found and not kind_words.intersection(found):
        plain_name = strip_bracket(name).lower()
        for pattern, kind in WEAPON_NAME_KINDS:
            if re.search(pattern, plain_name):
                found.append(kind)
                notes.append(f"weapon kind {kind} taken from the name: check it")
                break
    # (a clean herb is the grimy one after Herblore has cleaned it: a processed material)
    if "herb" in found and re.match(r"clean\b", strip_bracket(name).lower()):
        found = ["processed_material" if w == "raw_material" else w for w in found]
    found = settle_tool_or_container(found, page, name, notes)
    # (a trimmed, gold, heraldic or god-themed piece, a cane: a treasure trail reward, which has its own deck file)
    if any(TRAIL_REWARD.match(c) for c in page.get("categories", [])) and "treasure_trail" not in found:
        found.append("treasure_trail")
        notes.append("a treasure trail reward: goes in the treasure trail file")
    category = []
    for word in found:
        parents = words["item_requires"].get(word, [])
        # (a word that needs one of several gets one already found, else the first)
        if parents and not any(p in category or p in found for p in parents):
            parents = parents[:1]
        else:
            parents = []
        for needed in parents + [word]:
            if needed in words["item_category"] and needed not in category:
                category.append(needed)
    tags = {"category": category} if category else {}
    if not category:
        notes.append("no category found: choose what kind of item it is")

    # Skills: from the recipes that make the item (the most reliable), then from its categories.
    # (an item with versions, like a potion's doses, has a name for each: name1, name2...)
    item_names = [plain(v) for k, v in fields.items() if re.fullmatch(r"name\d*", k)]
    made_with, level = recipe_requirements(page.get("text", ""), [page["title"], name, strip_bracket(name)] + item_names,
                                           set(words["skills"]))
    # (a potion flask has no recipe: the potion it holds has, so the skills and level are that potion's)
    if not made_with and "Potion flasks" in page.get("categories", []):
        holds = flask_potion(page)
        if holds is not None:
            made_with, level = recipe_requirements(
                holds.get("text", ""), [holds["title"], strip_bracket(holds["title"]), holds["title"] + " potion", page["title"]]
                + flask_potion_titles(page), set(words["skills"]))
            if made_with:
                notes.append(f"made with {holds['title']}'s recipe: its skills and level")
        # (the potion's page is not here (a Juju or Guthix one): a flask of a potion is Herblore's, and the level is unknown)
        if not made_with and "herblore" in words["skills"]:
            made_with = ["herblore"]
            notes.append("a potion flask: made with Herblore, but the potion's level was not found: check it")
    # (an ingredient a recipe makes, butter or flour, is processed; yeast or an egg that nothing makes is raw)
    if made_with and "ingredient" in category and "raw_material" in category:
        category = ["processed_material" if word == "raw_material" else word for word in category]
        tags["category"] = category
    # (an intermediate: no category says what it is, a recipe makes it and the page has the table of the recipes that
    # use it (Uses material list), as the Dry rabbit sandwich, made of bread and rabbit and used to make a rabbit
    # sandwich. Not being in Food or Drinks is how we know it is not usable as it is)
    if not category and made_with and "Uses material list" in page.get("text", ""):
        category = ["processed_material", "ingredient"]
        tags["category"] = category
        notes[:] = [n for n in notes if not n.startswith("no category found")]
        notes.append("an intermediate (made by a recipe, used by others): processed material and ingredient, check it")
    worn_with, worn_level = gear_requirements(bonuses, set(words["skills"]))
    if "novelty" in found:
        worn_with, worn_level = [], None      # (nobody needs Attack to wave a rubber chicken)
    grown_with, grown_level = seed_requirements(page.get("text", ""), set(words["skills"]))
    # (the level to plant or gather it also counts when a recipe that makes it gives no level: the
    # Banana tree seed has one that names Farming and no level)
    if grown_with and (not made_with or level is None):
        made_with, level = list(made_with) + [w for w in grown_with if w not in made_with], grown_level
    gathered_with, gathered_level = gather_requirements(page.get("text", ""), set(words["skills"]),
                                                        page.get("categories", []))
    if gathered_with and (not made_with or level is None):
        made_with, level = list(made_with) + [w for w in gathered_with if w not in made_with], gathered_level
    skills = list(made_with) + [w for w in worn_with if w not in made_with]
    for s in words["skills"]:
        if s not in skills and any(c.lower() in (s, s + " items") for c in page.get("categories", [])):
            skills.append(s)
    if grown_with and made_with == grown_with:
        notes.append("planted with " + ", ".join(made_with) + (f" (level {level})" if level else ""))
    elif gathered_with and made_with == gathered_with:
        notes.append("gathered or cleaned with " + ", ".join(made_with) + (f" (level {level})" if level else ""))
    elif made_with:
        notes.append("made with " + ", ".join(made_with) + (f" (level {level})" if level else ""))
    elif not worn_with and "novelty" not in found:
        notes.append("no recipe or wear requirement found on the page: check which skills it needs")
    if worn_with:
        notes.append("needs " + ", ".join(f"{w}" for w in worn_with) + f" level {worn_level} to wear")
    levels = [x for x in (level, worn_level) if x is not None]
    level = max(levels) if levels else None
    if skills:
        tags["skills"] = skills
    seed_region = next((SEED_REGIONS[w] for w in category if w in SEED_REGIONS), None)
    if seed_region in words["regions"]:
        tags["regions"] = [seed_region]     # (berry planters are on the Arc, vine patches in Karamja)
    membership = membership_tag(fields, notes)
    if membership:
        tags["membership"] = membership

    categories = [c.lower() for c in page.get("categories", [])]
    sold = sold_in_shop(name)
    # (an item that no recipe, gathering, planting or wearing gives a level for, and that no shop sells, is only
    # got from what drops it: how hard the easiest source is to reach says how hard the item is to get)
    easiest = (drop_items().get(name.lower()) or {}).get("easy") if level is None and not sold else None
    rarity, why = item_rarity(
        level=level, price=price, drop=round(drop) if drop else None, shop=sold, source=easiest,
        pet=any(PET_CATEGORY.search(c) for c in categories),
        discontinued=any(DISCONTINUED_CATEGORY.search(c) for c in categories),
        armour=bool({"armour", "skill_outfit"} & set(category)))
    notes.append("rarity is a guess: " + ", ".join(why))
    if price is None:
        notes.append("no Grand Exchange price found (not tradeable?)")
    if rarity != "legendary":
        missing = [x for x, known in (("the drop rate", drop), ("the level needed", level)) if not known]
        if missing:
            notes.append("check " + " and ".join(missing) + ": the rarity is the highest of them")

    return {"page": page["title"], "kind": "item", "ids": ids[:6], "name": name, "desc": desc,
            "rarity": rarity, "tags": tags, "notes": notes}, None


# Config names of an NPC's special copies (events, quests, tutorials, cutscenes, internal ones
# starting with "_"): an NPC's models are listed with these last, so its everyday look is first.
SPECIAL_MODEL = re.compile(r"^_|XMAS|EASTER|HALLOWEEN|^HW\d|ANNIVERSARY|TUTORIAL|CUTSCENE|^QUEST_|HEIST|MTX|TRANSMOG")


def everyday_first(models):
    """The models in order with the special copies (SPECIAL_MODEL) moved to the end."""
    return sorted(models, key=lambda m: bool(SPECIAL_MODEL.search(m)))


# NPCs the wiki names differently that the deck has as one card: name -> the card's name.
SAME_CARD = {
    "Lumbridge guardsman": "Lumbridge guard",      # both are members of the Lumbridge Guard
}


PLACE_REGIONS = {}          # place (a link target, lower case) -> its region, see place_regions


def place_regions(pages):
    """{ place: region } from NPC pages whose versions each give one region: a place (a link in a
    version's location) is in the region most of the NPCs found there give, if they agree (at least
    three in four). For the NPCs the wiki gives no region."""
    votes = defaultdict(Counter)
    for page in pages:
        _, fields = npc_infobox(page)
        if fields is None:
            continue
        numbers = sorted({int(k[len("location"):]) for k in fields if re.fullmatch(r"location\d+", k)}) or [0]
        for n in numbers:
            suffix = str(n) if n else ""
            regions = league_regions(plain(fields.get("leagueregion" + suffix) or fields.get("leagueregion", "")))
            if len(regions) != 1 or regions == ["global"]:
                continue
            region = REGION_ALIASES.get(regions[0], regions[0])
            for place in links(fields.get("location" + suffix, "")):
                votes[place.lower()][region] += 1
    found = {}
    for place, counts in votes.items():
        region, top = counts.most_common(1)[0]
        if top * 4 >= sum(counts.values()) * 3:
            found[place] = region
    return found


def places_without_region(pages):
    """The places (link targets) of the NPC pages that give no league region, whose region isn't
    known yet (PLACE_REGIONS): their own pages are read for it."""
    wanted = []
    for page in pages:
        _, fields = npc_infobox(page)
        if fields is None:
            continue
        if any(plain(v).strip() for v in numbered_fields(fields, "leagueregion")):
            continue
        for place in links(" ".join(numbered_fields(fields, "location"))):
            if place.lower() not in PLACE_REGIONS and place not in wanted:
                wanted.append(place)
    return wanted


def region_tag(regions, words):
    """An NPC's regions tag and a note about it, from its league regions: one region, or two (like
    an item from two regions: the card goes in the first's deck file and is tagged with the second
    too, so both regional packs give it); Global or three or more is a general card (no tag)."""
    if 1 <= len(regions) <= MAX_NPC_REGIONS and all(r in words["regions"] for r in regions):
        return regions, (None if len(regions) == 1
                         else f"in 2 league regions: goes in the {regions[0]} deck file, tagged {regions[1]} too")
    if regions == ["global"]:
        return None, "league region Global: a general card"
    if len(regions) > 1:
        return None, f"in {len(regions)} league regions: a general card"
    return None, "region unknown: choose the deck file"


# Gods a page's versions can be named for. A page whose infobox has versions for two or more of them (Spiritual mage:
# Zamorak, Armadyl, Saradomin, Bandos) is a card for each god's version, as each looks and serves differently.
GOD_VERSIONS = {"saradomin", "zamorak", "armadyl", "bandos", "zaros", "guthix", "seren", "sliske"}


def split_god_versions(found, pages, configs_of):
    """Each NPC candidate whose page has versions for two or more gods (GOD_VERSIONS) becomes one candidate per
    god: "Spiritual mage (Saradomin)", with that version's NPC and examine text. Its other versions (a quest's
    copy) are left out. Each split candidate gets its own `mark` (its name), which the Wiki Review keeps its
    Done and Skip marks under, as they share a page. `configs_of` is { npc id: config name }."""
    out = []
    for c in found:
        page = pages.get(c["page"]) if c["kind"] == "npc" else None
        fields = npc_infobox(page)[1] if page else None
        versions = {k[len("version"):]: plain(v).strip() for k, v in (fields or {}).items() if re.fullmatch(r"version\d+", k)}
        gods = {n: name for n, name in versions.items() if name.lower() in GOD_VERSIONS}
        if len(gods) < 2:
            out.append(c)
            continue
        for n, god in sorted(gods.items(), key=lambda item: int(item[0])):
            ids = [int(i) for i in re.findall(r"\d+", plain(fields.get("id" + n, "")))]
            config = next((configs_of[i] for i in ids if i in configs_of), None)
            if config is None:
                continue
            split = dict(c, name=f"{strip_bracket(c['name'])} ({god})", npc=config, others=[], also=[], mark=f"{c['page']} ({god})")
            examine = plain(fields.get("examine" + n) or fields.get("examine", "")).strip()
            if examine:
                split["desc"] = examine
            split["notes"] = [f"{god}'s version of {c['page']} ({len(gods)} gods' versions, one card each)"] + [
                note for note in c["notes"] if not re.match(r"\d+ models", note)]
            out.append(split)
    return out


# The skill trainers, by their NPC config: the skill masters of Burthorpe and Taverley and the tutorial's instructors
# (not its guides, critters or banker). They are tagged skill_trainer, which the Skill trainers set takes in.
TRAINER_CONFIG = re.compile(r"^(OMGE_SKILL_MASTER_|TUT6_(SURVIVAL|CHEF|MINING|COMBAT|FINANCE|PRAYER|MAGIC)$)")


def tag_trainers(found, words):
    """Adds skill_trainer to the NPC candidates one of whose configs is a trainer's (TRAINER_CONFIG)."""
    if "skill_trainer" not in words["category"]:
        return found
    for c in found:
        if c["kind"] != "npc":
            continue
        configs = [c.get("npc")] + c.get("others", []) + c.get("also", [])
        if any(TRAINER_CONFIG.match(m or "") for m in configs):
            category = c["tags"].get("category", [])
            if "skill_trainer" not in category:
                c["tags"] = dict(c["tags"], category=category + ["skill_trainer"])
    return found


def fold_lookalikes(found, cards, look_of):
    """Applies the lookalike rule (dev/lookalikes.py) to the NPC candidates named with a bracket, before
    merge_versions. One that looks the same as a card in the deck with its name but for the bracket keeps its
    name and gets a note: Done in the Wiki Review queues it, and dev/card_queue.py adds it to that card as a
    variant. One that looks the same as another candidate named without the bracket takes that name, so
    merge_versions makes them one candidate. Pets, roles and DIFFERENT_NPC titles are left as they are."""
    # The plain-named candidates, shaped like deck cards for lookalikes.twin.
    plain = [{"id": "", "name": c["name"], "base": lookalikes.base_name(c["name"]), "configs": [c["npc"]] + c["others"],
              "categories": c["tags"].get("category", [])}
             for c in found if c["kind"] == "npc" and title_bracket(c["name"]) is None]
    # (the cards made from each wiki page: a candidate is not a lookalike of its own card)
    made_from = defaultdict(set)
    for card_id, entry in wiki_pages.load().items():
        made_from[entry.get("page")].add(card_id)
    for c in found:
        if c["kind"] != "npc" or title_bracket(c["name"]) is None or c.get("pet") or c["page"] in DIFFERENT_NPC:
            continue
        configs, categories = [c["npc"]] + c["others"], c["tags"].get("category", [])
        card = lookalikes.twin(c["name"], configs, cards, look_of, categories, made_from[c["page"]])
        if card is not None:
            c["notes"] = [f"looks the same as the card {card['id']}: Done adds it to that card as a variant"] + c["notes"]
        elif (other := lookalikes.twin(c["name"], configs, plain, look_of, categories)) is not None:
            c["notes"] = [f"looks the same as {other['name']}: one card with it"] + c["notes"]
            c["name"] = other["name"]
    return found


def merge_versions(found, words):
    """One NPC candidate per card. The wiki often has a page for each version of an NPC ("Lumbridge
    guard (attackable)", "Lumbridge guardsman"; not a job's, "Lumbridge guardsman (bridge)", kept
    apart by name_and_desc): candidates with the same card name (see
    name_and_desc and SAME_CARD) become one, with every page's models to choose from (in order,
    without repeats, everyday looks first: see everyday_first). Its other details come from the
    page named like the card if there is one, otherwise the first; a note lists the pages. Its
    regions are every page's together (see region_tag). A pet named like an NPC that isn't one is
    its own card, by its page title: it is rated by how it is got, and is often another creature
    ("Shade (pet)" is a cat, Shade a Stronghold of Security ghost)."""
    pet_names = {c["name"] for c in found if c.get("pet")}
    shared = pet_names & {c["name"] for c in found if c["kind"] == "npc" and not c.get("pet")}
    for c in found:
        if c.get("pet") and c["name"] in shared:
            c["name"] = c["page"]
    merged, order = {}, []
    for c in found:
        if c["kind"] != "npc":
            order.append(c)
            continue
        group = merged.get(c["name"])
        if group is None:
            merged[c["name"]] = [c]
            order.append(c["name"])
        else:
            group.append(c)
    out = []
    for entry in order:
        if isinstance(entry, dict):
            out.append(entry)
            continue
        group = sorted(merged[entry], key=lambda c: (c["page"] != entry, c["page"]))
        first = dict(group[0])
        models = everyday_first(list(dict.fromkeys(m for c in group for m in [c["npc"]] + c["others"])))
        # (after they are put in order, so of the configs that look the same the everyday one stays;
        # `also` is those not offered, which the Wiki Review still knows as this NPC's)
        models, same_look = distinct_looks(models)
        first["npc"], first["others"], first["also"] = models[0], models[1:MAX_MODELS], models[MAX_MODELS:] + same_look
        first["sources"] = sorted({s for c in group for s in c["sources"]})
        places = list(dict.fromkeys(p for c in group for p in c["tags"].get("location", [])))
        if places:
            first["tags"] = dict(first["tags"], location=places)
        # The regions of every page (the seagull is Asgarnia and Morytania on one page, and the
        # Wilderness, Desert and Havenhythe on its decorative one: a general card). A page found
        # all over the world doesn't make the others' regions general.
        regions = list(dict.fromkeys(r for c in group for r in c["league_regions"]))
        if len(group) > 1 and "global" in regions and len(regions) > 1:
            regions.remove("global")
        tag, note = region_tag(regions, words)
        if tag:
            first["tags"] = {"regions": tag, **first["tags"]}
        if note:
            first["notes"] = first["notes"] + [note]
        if len(group) > 1:
            first["notes"] = [f"{len(group)} wiki pages: " + ", ".join(c["page"] for c in group)] + first["notes"]
        if len(models) > 1:
            first["notes"] = [f"{min(len(models), MAX_MODELS)} models (Next model); first is {models[0]}"] + first["notes"]
        out.append(first)
    for c in out:
        c.pop("league_regions", None)       # (only for the merge)
        c.pop("pet", None)
    return out


# The races of animals: an animal with a name and a gender on the wiki is still not a character.
ANIMAL_RACES = {"sheep", "cow", "chicken", "dog", "cat", "rat", "bird", "bear", "wolf", "goat", "horse", "frog", "spider"}

# Words for a job rather than a person: an NPC whose name ends in one is a role ("Cooking Tutor").
ROLE_WORDS = lookalikes.ROLE_WORDS
# (Not "man" or "woman": the plain Man and Woman aren't filed as characters anyway, and the Wise
# Old Man is one.)
NAME_LINKS = {"the", "of", "de", "von", "van", "du", "la", "le"}     # small words in real names


def is_role(name):
    """True if a name is a role, not a person's: the wiki ends those in a word in lower case
    ("Lumbridge guardsman") or a job ("Cooking Tutor"). A name ending in a capitalised name is a
    person, whatever comes before ("H.A.M. agent William", Explorer Jack, Fred the Farmer). A
    part in brackets ("Guard (Catherby)") is left out: it only says which one."""
    words = strip_bracket(name).replace("'s", "").split()
    if not words:
        return False
    return (words[-1][0].isalpha() and words[-1][0].islower()) or ends_in_job(name)


def ends_in_job(name):
    """True if a name (without its bracket) ends in a job in ROLE_WORDS, and isn't a person's
    named for it with a small word ("Fred the Farmer")."""
    words = strip_bracket(name).replace("'s", "").split()
    return bool(words) and words[-1].lower() in ROLE_WORDS and not any(w in NAME_LINKS for w in words)


def gender_of(page, fields):
    """ "male" or "female" if the wiki files the NPC as a male or female character, or its infobox
    gives one first (Evil Dave, "Male (Later Female)", is in neither category), else None."""
    categories = page.get("categories", [])
    if "Female characters" in categories:
        return "female"
    if "Male characters" in categories:
        return "male"
    given = re.match(r"(male|female)\b", plain(first_version(fields, "gender")).strip().lower())
    return given.group(1) if given else None


def is_character(page, fields, race):
    """True if the wiki gives the NPC as a male or female character, and it isn't an animal."""
    return gender_of(page, fields) is not None and race not in ANIMAL_RACES


# Summoning familiars: rated by their Summoning level plus a bonus for the charm their pouch takes
# (or a binding contract, a Slayer reward), from common to at most epic. A few are set by hand
# (NPC_RARITY).
FAMILIAR_CHARM_BONUS = {"gold": 0, "green": 5, "crimson": 10, "elder": 12, "blue": 15}
BINDING_CONTRACT_BONUS = 15
SKILL_BANDS = [(90, "epic"), (65, "rare"), (35, "uncommon")]     # (and other NPCs rated by a skill level)


def number(value):
    """The first number in a value ("level 45" -> 45), or 0 if it has none."""
    found = re.search(r"\d+", value or "")
    return int(found.group()) if found else 0


def familiar_rarity(page):
    """A Summoning familiar's rarity and why, or None if the page is not a familiar's. The charm is
    the one in its "Familiars that require ... charm" category."""
    _, inside = find_template(page.get("text", ""), ["Infobox Summoning familiar"])
    if inside is None:
        return None
    fields = template_fields(inside)
    level = number(plain(first_version(fields, "level")))
    charm = next((m.group(1).lower() for c in page.get("categories", [])
                  if (m := re.fullmatch(r"Familiars that require (\w+) charms?", c))), None)
    if charm in FAMILIAR_CHARM_BONUS:
        bonus, how = FAMILIAR_CHARM_BONUS[charm], f"{charm} charm"
    elif "binding contract" in plain(first_version(fields, "pouch")).lower():
        bonus, how = BINDING_CONTRACT_BONUS, "binding contract"
    else:
        bonus, how = 0, "no charm"
    return band(level + bonus, SKILL_BANDS), f"a familiar of level {level} with a {how} (+{bonus})"


# NPCs gathered from with a skill, rated by the level their examine gives, on the familiars' bands:
# (the wiki category, the examine's wording, what they are).
GATHERED_FROM = [
    ("Runespan", r"Requires Runecrafting \((\d+)\)", "a Runespan creature siphoned at Runecrafting level"),
    ("Wisps", r"harvestable by those with Divination level (\d+)", "a wisp harvested at Divination level"),
    # (the Arc's springs: "require a [[Divination]] level of at least 95", "require level 90 Divination")
    ("Divine energies", r"require (?:a \[\[Divination\]\] level of (?:at least )?|level )(\d+)(?= to| \[*Divination)",
     "a Divination spring harvested at Divination level"),
]


def gathered_rarity(page):
    """The rarity of a Runespan creature (essling, esshound, esswraith), a Divination wisp or spring
    (ancestral energy), by the level to gather from it, and why; or None if the page is none of them."""
    for category, examine, what in GATHERED_FROM:
        found = category in page.get("categories", []) and re.search(examine, page.get("text", ""))
        if found:
            level = int(found.group(1))
            return band(level, SKILL_BANDS), f"{what} {level}"
    return None


# Player-owned farm animals (Manor Farm's and the Anachronia ranch's), rated by the Farming level
# their species needs, from the "Animals" table on each farm's page: every breed and breeding
# exclusive takes its species' level. Farming goes to 120 and the ranch's dinosaurs to 118, so
# these bands reach further than the familiars', and stop at epic (the top four dinosaurs, from
# the corbicula rex at 112). They are set to weight the animals toward the bottom (about 37
# common, 33 uncommon, 24 rare, 16 epic, 4 legendary of the 114 breeds). A shiny (the wiki's
# "Shiny animals" list: the Jackalope, the Royal dragon, the lucidum dinosaurs) is one rarity
# higher, so only a shiny can be legendary.
FARM_PAGES = ["Player-owned farm", "Anachronia Dinosaur Farm"]     # (and the wiki categories of their pages)
SHINY_PAGE = "Shiny animals"
FARM_BANDS = [(112, "epic"), (97, "rare"), (64, "uncommon")]
FARM_LEVELS = {}            # animal page -> its species' Farming level, read in main (see farm_levels)
FARM_SHINIES = set()        # the shiny animals' pages, read in main (see shiny_animals)
FARM_LINK = re.compile(r"\[\[([^|\]#]+)[^\]]*\]\]|\{\{\s*plink\s*\|([^|}]+)")


def shiny_animals(page):
    """The pages of the shiny animals listed on the wiki's "Shiny animals" page."""
    text = page.get("text", "")
    listed = text[text.find("==List of shiny animals=="):] if "==List of shiny animals==" in text else ""
    return {title.strip() for title in re.findall(r"\{\{\s*Plinkt\s*\|([^|}]+)", listed)}


def farm_levels(farm_pages):
    """{ page title: Farming level } from the first table under each farm page's "Animals"
    heading: a species' rows (a rowspan) give its level once, and every page linked in them takes
    it. (Its other links, to places and drops, are no animal's page: farm_rarity only rates pages
    with an Animal infobox.)"""
    levels = {}
    for page in farm_pages:
        text = page.get("text", "")
        start = text.find("==Animals==")
        table = re.search(r"\{\|.*?\n\|\}", text[start:], re.S) if start >= 0 else None
        level = None
        for row in re.split(r"\n\|-", table.group(0) if table else ""):
            found = re.search(r"Skill clickpic\|Farming\|(\d+)", row)
            if found:
                level = int(found.group(1))
            if level is None:
                continue
            for linked, plinked in FARM_LINK.findall(row):
                title = (linked or plinked).strip()
                levels.setdefault(title[:1].upper() + title[1:], level)
    return levels


def farm_rarity(page):
    """A player-owned farm animal's rarity by its species' Farming level, and why; or None if the
    page is not one (it has no Animal infobox, or the farms' tables don't list it). A shiny is one
    rarity above its species'."""
    level = FARM_LEVELS.get(page["title"])
    if level is None or "Infobox Animal" not in page.get("text", ""):
        return None
    rarity = band(level, FARM_BANDS)
    if page["title"] in FARM_SHINIES:
        return RARITIES[RARITIES.index(rarity) + 1], f"a shiny farm animal raised at Farming level {level} ({rarity} + 1)"
    return rarity, f"a farm animal raised at Farming level {level}"


def skill_level_rarity(page):
    """The rarity of a Hunter creature, an NPC to pickpocket or one mined like a rock (the Arc's
    crablets: an alaea crablet needs 97 Mining), by the level it needs (its "Hunter info", "Thieving
    info" or "Infobox ores"), on the familiars' bands, and why; or None if it has none of them."""
    for template, skill, verb in (("Hunter info", "Hunter", "caught"), ("Thieving info", "Thieving", "pickpocketed"),
                                  ("Infobox ores", "Mining", "mined")):
        _, inside = find_template(page.get("text", ""), [template])
        if inside is None:
            continue
        # (the level of its first version; a box with versions for several skills, the black
        # warlock's net and barehanded, gives it as skill1lvl1)
        fields = template_fields(inside)
        found = re.search(r"\d+", plain(first_version(fields, "level") or first_version(fields, "skill1lvl")))
        if found:
            level = int(found.group())
            return band(level, SKILL_BANDS), f"{verb} at {skill} level {level}"
    return None


# A quest's official difficulty, and the rarity of a pet that needs it.
QUEST_TIERS = {"Novice": "common", "Intermediate": "uncommon", "Experienced": "rare", "Master": "epic",
               "Grandmaster": "epic"}


def quest_tier(quest):
    """The rarity of a pet that needs this quest (by its difficulty), or None if it isn't one."""
    return QUEST_TIERS.get(QUEST_DIFFICULTY.get(quest))
QUEST_DIFFICULTY = {}       # quest -> its official difficulty, read in main (see quest_difficulties)
QUEST_BASES = set()         # those quests' names, as quest_base gives them, read in main
SLAYER_RACES = {}           # Slayer category -> race, read in main (see slayer_races)


def quest_base(name):
    """A quest's name without "(miniquest)" or a part number: "Civil War I (miniquest)" -> "Civil War"."""
    return re.sub(r"\s+[IVX]+$", "", strip_bracket(name)).strip()


def is_quest(name):
    """True if this is a quest, or one named without its part number or "(miniquest)" (an infobox
    version "Civil War", for Civil War I to III)."""
    return quest_base(name) in QUEST_BASES


def box_regions(fields, strict=False):
    """The league regions of an infobox's versions: the first, and every other but one named for a
    quest it only appears in or a place that doesn't count (see npc_candidate). `strict` is for an
    NPC's other infoboxes, which only add where it lives: their first version is held to that too,
    and a box from a quest's update (Sir Tiffy Cashien's fight in Ritual of the Mahjarrat) gives none."""
    if strict and is_quest(plain(first_version(fields, "update")).strip()):
        return []
    numbers = sorted(int(k[len("version"):]) for k in fields if re.fullmatch(r"version\d+", k)) or [0]
    regions = []
    for n in numbers:
        # (without its bracket or part number: "Ritual of the Mahjarrat (dying)", "Swan Song, 1")
        version = re.sub(r",\s*\d+$", "", strip_bracket(plain(fields.get(f"version{n}", "")).strip()))
        if (strict or n != numbers[0]) and (is_quest(version) or version in SECONDARY_PLACES):
            continue
        for region in version_regions(fields, n):
            if region not in regions:
                regions.append(region)
    # (another version's Global, somewhere outside the regions, doesn't make one that has a region a
    # general card: Fairy Very Wise's in the Sparse Plane)
    if "global" in regions and len(regions) > 1 and "global" not in version_regions(fields, numbers[0]):
        regions.remove("global")
    return regions
PET_CATEGORIES = {"Pets", "Boss pets", "Skilling pets", "Companion pets", "Follower pets", "Object pets",
                  "Legendary pets", "Discontinued pets"}


# Pets bought with real money or given in a promotion get no cards (November 2026): one filed under
# a paid store, or whose every source (its pet infobox's location, split at "or") is one (a store,
# a paid pass or bundle, a Steam, mobile or Twitch promotion, a code, RuneFest), or whose
# page says it comes from Premier membership's token store (the Cheeky monkey). Not one that also
# has a way in the game: a shop (the Fishbowl: the Catherby fishing shop, or the Squeal of Fortune)
# or a price in a currency earned in the game (the Pumpkincrow: 1,000 candy corn, or H'oddments).
# Event pets and ones bought with currencies earned in the game (the Hero Store's) are kept.
PAID_PET_CATEGORIES = {"Treasure Hunter", "Treasure Hunter rewards", "Solomon's General Store", "Marketplace",
                       "Boneyard (Treasure Hunter promotion)"}
PAID_PET_SOURCE = re.compile(r"solomon|marketplace|treasure hunter|squeal of fortune|oddments|rare (item )?tokens?|premier|"
                             r"prime gaming|membership|runepass|hero pass|founder'?s? pack|bundle|pc gamer|steam|\bcode\b|"
                             r"runescape mobile|runefest|golden gnome|gameblast|twitch|mental health awareness", re.I)
IN_GAME_SOURCE = re.compile(r"\b(shop|store)\b|\d[\d,]*\s+[a-z]", re.I)    # a shop, or a price ("1,000 candy corn")
SKIPPED_PAID_PET = "a pet bought with real money or given in a promotion"


def paid_pet(page):
    """True for a pet bought with real money or given in a promotion (see PAID_PET_SOURCE)."""
    categories = page.get("categories", [])
    text = page.get("text", "")
    _, inside = find_template(text, ["Infobox Pet", "Infobox Pet details"])
    if inside is None and not PET_CATEGORIES & set(categories):
        return False
    location = first_version(template_fields(inside or ""), "location")
    sources = [s.strip() for s in re.split(r"\s+or\s+|\n|\*", plain(location)) if s.strip()]
    if any(not PAID_PET_SOURCE.search(s) and IN_GAME_SOURCE.search(s) for s in sources):
        return False
    lead = text[text.find("'''"):][:500]
    return (bool(PAID_PET_CATEGORIES & set(categories)) or (bool(sources) and all(PAID_PET_SOURCE.search(s) for s in sources))
            or re.search(r"Premier (Token Store|Club)", lead) is not None)


# Items a pet is unlocked with that are rare finds (its page names the item, not a drop).
PET_RARE_ITEMS = {"Corrupted egg", "Mossy rock", "Golden compass", "Parasitic orb", "Lucky dragonkin coin"}
# Words in a pet's source that mean an event or a promotion.
PET_EVENT_WORDS = ("event", "runefest", "advent", "christmas", "halloween", "easter", "novtumberfest",
                   "winter chill", "field of screams", "gielinorian giving", "expedition to the wilderness",
                   "marketplace", "premier", "hero pass", "bundle", "steam", "code", "mobile", "treasure hunter",
                   "membership", "prime gaming", "golden gnome awards")


def pet_rarity(page):
    """A pet's rarity and why, or None if the page is not a pet's. Skilling and boss pets are
    legendary, the wiki's "Legendary pets" epic. Others by what it takes to get one: a skill level
    (on the skill bands: a terrier needs 4 Summoning, common) or a quest (by its difficulty), the
    higher of the two; else rare if it comes from a token, uncommon if a shop sells it, and common
    (a cat). Its details are in its pet infobox (Infobox Pet, or Infobox Pet details)."""
    categories = page.get("categories", [])
    _, inside = find_template(page.get("text", ""), ["Infobox Pet", "Infobox Pet details"])
    if inside is None and not PET_CATEGORIES & set(categories):
        return None
    if "Boss pets" in categories or "Skilling pets" in categories:
        return "legendary", "a skilling or boss pet"
    if "Legendary pets" in categories:
        return "epic", "one of the wiki's legendary pets"
    fields = template_fields(inside or "")
    found = []
    # (the highest level it needs: a gecko, "10 Summoning, 27 Hunter", is 27)
    skills = plain(first_version(fields, "skillrequired"))
    level = max((int(n) for n in re.findall(r"\d+", skills)), default=0)
    if level:
        found.append((band(level, SKILL_BANDS), f"a pet needing level {level} ({skills})"))
    # (each quest it needs, the highest counting; not one marked for another form of it, the cat's
    # "Rat Catchers for wily")
    entries = [e for e in re.split(r"[*\n]", first_version(fields, "questrequired")) if e.strip()]
    for entry in entries:
        if re.search(r"\]\]\s+for\b", entry):
            continue
        for quest in links(entry) or [plain(q).strip() for q in entry.split(",")]:
            if quest_tier(quest):
                found.append((quest_tier(quest), f"a pet needing {quest} ({QUEST_DIFFICULTY[quest]})"))
    if found:
        return max(found, key=lambda f: RARITIES.index(f[0]))
    location = plain(first_version(fields, "location")).strip()
    where = location.lower()
    if "token" in where:
        return "rare", "a pet from a token"
    if where in ("pet shop", "pet store"):
        return "common", "an everyday pet from the pet shop"
    if "Items sold by shops" in categories or "shop" in where or "store" in where:
        return "uncommon", "a pet sold in a shop"
    # Else by where it comes from: a drop or a rare item is epic, a quest by its difficulty, a league
    # rare, an event or a promotion uncommon, a gift from an NPC common (as is one with no source),
    # and any other place or activity rare.
    text = page.get("text", "")
    lead = text[text.find("'''"):][:500].lower()
    if re.search(r"\bdrop", lead) or location in PET_RARE_ITEMS:
        return "epic", f"a pet from a drop or a rare item ({location or 'a drop'})"
    if quest_tier(location):
        return quest_tier(location), f"a pet from {location} ({QUEST_DIFFICULTY[location]})"
    if "league" in where:
        return "rare", f"a pet from a league ({location})"
    if "Discontinued pets" in categories or any(w in where for w in PET_EVENT_WORDS):
        return "uncommon", f"a pet from an event or promotion ({location or 'discontinued'})"
    if "(npc)" in where:
        return "common", f"a pet given by an NPC ({location})"
    if location and where not in ("n/a", "none"):
        return "rare", f"a pet from {location}"
    return "common", "a pet"


def quest_difficulties(wiki, refresh):
    """{ quest: official difficulty } from the wiki's quest infoboxes (one request; cached)."""
    cached = None if refresh else read_cache("buckets", "quest difficulty")
    if cached is not None:
        return cached
    answer = wiki.get({"action": "bucket", "query":
                       "bucket('infobox_quest').select('page_name','official_difficulty').limit(5000).run()"})
    if answer is None:
        return {}
    found = {r["page_name"]: r["official_difficulty"] for r in answer.get("bucket", []) if r.get("official_difficulty")}
    write_cache("buckets", "quest difficulty", found)
    return found


# NPCs set by hand, where the rules can't see what makes them matter (by page title, or the title
# without its bracket, so "Sliske (Desperate Times)" is Sliske too).
NPC_RARITY = {
    "Sliske": ("legendary", "Sliske, for his weight in the story"),
    # (not filed as a boss, and his first version is Nomad's Requiem at 699; Memory of Nomad is 1001)
    "Nomad": ("legendary", "Nomad, whose Memory of Nomad fight is combat level 1001"),
    "Meerkats": ("rare", "a familiar only from Treasure Trails"),
    # (caught at Hunter 71, which would make it rare, but met everywhere; "Imp (God Wars Dungeon)" too)
    "Imp": ("common", "an imp, found all over (though caught at Hunter 71)"),
    "Ghast (familiar)": ("epic", "the Ghast familiar"),
    # Sellers of the capes above a skillcape (a skillcape's seller, a skill master, is rare): none
    # is filed as a skill master. (The 120 master skillcapes are sold by the skill masters; the
    # completionist cape by a museum guard, who only guards it.)
    "Max": ("epic", "sells the max cape"),
    "Elen Anterth": ("epic", "sells the max cape, in the Max Guild"),
    "Curator Haig Halen": ("epic", "sells the master quest cape"),
    "Minerva": ("epic", "sells the master max cape"),
    # The Horsemen of the Apocalypse (Famine and Pestilence have no NPC yet, November 2026).
    "Death": ("epic", "a Horseman of the Apocalypse"),
    "War": ("epic", "a Horseman of the Apocalypse"),
    "Famine": ("epic", "a Horseman of the Apocalypse"),
    "Pestilence": ("epic", "a Horseman of the Apocalypse"),
    # The holidays' own figureheads (other holiday characters: see HOLIDAY_RARITY).
    "Santa Claus": ("rare", "a holiday's figurehead"),
    "Queen of Snow": ("rare", "a holiday's figurehead"),
    "Jack Frost": ("rare", "a holiday's figurehead"),
    "Easter Bunny": ("rare", "a holiday's figurehead"),
}
# The least rarity of the NPCs in a wiki category, and what they are: one the rules rate lower is
# raised to it (one rated higher keeps its rarity: Relomia, in 7 quests, is rare).
RARITY_FLOORS = {
    "God Emissaries": ("uncommon", "a god's emissary"),
}
# Characters who came with a holiday event, at least uncommon like the emissaries (Fame, Death's
# assistant at Halloween; Muncher): their first version's update is a holiday's and the wiki files
# them under a holiday event ("2011 Halloween event", "Valentine's Day 2016"). Both are needed:
# Hans and Reldo are filed under Christmas events they appeared in, and Myths of the White Lands'
# yeti came out in a "Christmas Event and Quest" update.
HOLIDAY = re.compile(r"Halloween|Hallowe'en|Christmas|Easter|Thanksgiving|Valentine", re.I)
HOLIDAY_RARITY = "uncommon"


def holiday_character(page, fields, character):
    """True for a character who came with a holiday event (see HOLIDAY_RARITY); not a pet, which goes
    by how it is got."""
    categories = page.get("categories", [])
    events = [c for c in categories if HOLIDAY.search(c) and ("event" in c.lower() or re.search(r"\d{4}", c))]
    return (character and "Pets" not in categories and bool(events)
            and HOLIDAY.search(first_version(fields, "update") or "") is not None)
# Shattered Worlds' pets, the only cards it has (see CUT_MINIGAMES): the anima creatures, bought
# with shattered anima in tiers 1 to 9 (their pages say "the tier 7 pet"): (lowest tier, rarity),
# from the top. The Abyssal hound, a very rare reward, is legendary like the boss pets.
ANIMA_PET_TIERS = [(7, "epic"), (4, "rare"), (1, "uncommon")]


def shattered_worlds_rarity(page):
    """A Shattered Worlds pet's rarity and why (see ANIMA_PET_TIERS), or None if the page is not one's."""
    if "Shattered Worlds" not in page.get("categories", []):
        return None
    if page["title"] == "Abyssal hound":
        return "legendary", "the Abyssal hound, a very rare Shattered Worlds reward"
    tier = re.search(r"tier ([1-9]) pet", page.get("text", ""))
    if tier and "Pets" in page.get("categories", []):
        rarity = next(r for lowest, r in ANIMA_PET_TIERS if int(tier.group(1)) >= lowest)
        return rarity, f"a tier {tier.group(1)} anima creature pet"
    return None
# The gods (the wiki's Category:Gods, October 2026), for a god whose NPC page is a bracketed one
# that is not filed there itself ("Azzanadra (Children of Mah)"). Not Gielinor or the Kendal, whose
# names are also a place and a quest's monster ("The Kendal (monster)").
GODS = {
    "Amascut", "Apmeken", "Armadyl", "Azzanadra", "Bandos", "Bik", "Birman", "Brassica Prime", "Crondis", "Ebeb",
    "Elidinis", "The Fates", "Ful", "Gara-Dul", "Guthix", "Hanalan", "Het", "Icthlarin", "Jas",
    "Jododu Otoku", "Kharazi", "Lord Vitur", "Mah", "Marimbo", "Ninbaradari", "Nyarlahydra",
    "Queen of Ashes", "Raharni", "Saradomin", "Scabaras", "Seren", "Shaika", "Skargaroth", "Tezcasathla",
    "Tumeken", "Tuska", "TzKal-Zuk", "Uvhastur", "V", "Wen", "Xau-Tak", "Yogsathla", "Zamorak", "Zaros",
}
# A boss from this combat level is legendary (the end-game ones: Nex, Telos, the Rise of the Six);
# below it, epic (the God Wars generals, the Barrows, the Giant mole) down to RARE_BOSS_LEVEL.
LEGENDARY_BOSS_LEVEL = 1000
# A boss below this combat level is rare: most quest and minigame bosses (Delrith, the Penance
# fighters, Barrelchest), but not the Barrows or the Daemonheim floor bosses.
RARE_BOSS_LEVEL = 100


def boss_named(categories):
    """True if the wiki files the page as a boss ("Bosses", "Free-to-play bosses"); not "Boss
    minions", the monsters fought alongside a boss, rated like any other."""
    return any("boss" in c.lower() and "minion" not in c.lower() for c in categories)


def npc_rarity(page, fields, character, named, words):
    """A guess at an NPC's rarity, and why (see rules_rarity), raised to its category's floor in
    RARITY_FLOORS if the rules give less."""
    rarity, why = rules_rarity(page, fields, character, named, words)
    for category, (floor, what) in RARITY_FLOORS.items():
        if category in page.get("categories", []) and RARITIES.index(rarity) < RARITIES.index(floor):
            rarity, why = floor, f"{what}, at least {floor}; the rules give {rarity}: {why}"
    if holiday_character(page, fields, character) and RARITIES.index(rarity) < RARITIES.index(HOLIDAY_RARITY):
        rarity, why = HOLIDAY_RARITY, f"a holiday character, at least {HOLIDAY_RARITY}; the rules give {rarity}: {why}"
    return rarity, why


def rules_rarity(page, fields, character, named, words):
    """A guess at an NPC's rarity, and why: the "Guidelines for NPCs" in CONTRIBUTING.md, which
    follow the deck's own cards (keep the two the same). `character` is whether the wiki files it
    as a character, `named` whether its name is a person's rather than a role's (see is_role).
    Spawns are the spawn points in the page's location table (monsters), or the pins on its maps
    (NPCs). A quest is one linked in the infobox, or a "Characters in <quest>" category."""
    categories = page.get("categories", [])
    text = page.get("text", "")

    level = number(first_version(fields, "level") or first_version(fields, "combat"))
    slayer = number(fields.get("slaylvl"))
    # (from all the page's infoboxes of its name: Zanik's first, for the Warforge, lists no quests)
    boxes = [fields] + other_infoboxes(page, fields)
    # (linked, or written out: "A Clockwork Syringe, Pieces of Hate"; "No" and "None" are none)
    quest_text = " ".join(value for box in boxes for value in numbered_fields(box, "quest"))
    quests = set(links(quest_text)) or {q.strip() for q in plain(quest_text).split(",")
                                         if q.strip() and q.strip().lower() not in ("no", "none", "n/a")}
    quests |= {c[len("Characters in "):] for c in categories if c.startswith("Characters in ")}
    # Each location row (LocLine) and each map lists its spawn points as x:..,y:.. (or x=..).
    location_rows = " ".join(re.findall(r"\{\{\s*LocLine.*?\}\}", text, re.S))
    maps = " ".join(value for box in boxes for value in numbered_fields(box, "map"))
    spawns = len(re.findall(r"\bx\s*[:=]\s*\d+", location_rows or maps))
    royalty = any(c in ("Monarchs", "Royalty") for c in categories)
    # (by the cape too: Acting Guildmaster Reiniger sells the archaeology cape, but isn't filed as one)
    skill_master = "Skill masters" in categories or bool(cape_skills(fields, words))
    slayer_master = "Slayer Master" in categories
    # The great races of the story, epic like a boss: the Mahjarrat, and the dragonkin who have a
    # name or are fought as bosses (Kerapac, Strisath; not their Nodon soldiers, dragonkin too).
    race = npc_race(page, fields)
    lore_race = ("a Mahjarrat" if "Mahjarrat" in categories
                 else "a dragonkin" if race == "dragonkin" and (named or boss_named(categories)) else None)
    # (the Dominion Tower holds the quests' bosses, the Evil Chicken and Sigmund among them)
    quest_boss = "Dominion Tower" in categories
    boss = quest_boss or boss_named(categories)

    hand_set = NPC_RARITY.get(page["title"]) or NPC_RARITY.get(strip_bracket(page["title"]))
    if hand_set:
        return hand_set
    shattered = shattered_worlds_rarity(page)
    if shattered is not None:
        return shattered
    # Gods (the wiki's Category:Gods, which takes those who rose to godhood, like Zamorak and
    # Azzanadra) are legendary, whatever their combat level.
    # (a god's own NPC page can be a bracketed one, "Azzanadra (Children of Mah)", so its title
    # without the bracket is looked for among the gods too)
    if is_god(page):
        return "legendary", "a god"
    # Pets first (a boss pet's category has "boss" in it, but it is not a boss): see pet_rarity.
    pet = pet_rarity(page)
    if pet is not None:
        return pet
    by_skill = familiar_rarity(page) or gathered_rarity(page) or farm_rarity(page)
    if by_skill is not None:
        return by_skill
    if boss:
        what = "a quest boss (Dominion Tower)" if quest_boss else "a boss"
        if level >= LEGENDARY_BOSS_LEVEL:
            return "legendary", f"{what} of combat level {level}"
        # (a Mahjarrat or dragonkin boss stays epic however low its level, and 0 is a level the wiki
        # doesn't give)
        if 0 < level < RARE_BOSS_LEVEL and not lore_race:
            return "rare", f"{what} of combat level {level}"
        return "epic", what
    # (after the bosses, so one fought at an end-game level stays legendary)
    if lore_race:
        return "epic", lore_race
    if slayer >= 10 and spawns < 20:
        return "rare", f"a Slayer monster of level {slayer} with {spawns} spawns"
    if named or skill_master or slayer_master:
        if len(quests) >= 12 or (len(quests) >= 5 and spawns >= 5):
            return "epic", f"a character in {len(quests)} quests" + (f", with {spawns} spawns" if spawns >= 5 else "")
        if skill_master:
            return "rare", "a skill master (sells a skillcape)"
        if len(quests) >= 5 or royalty:
            return "rare", "royalty" if royalty else f"a character in {len(quests)} quests"
        if len(quests) >= 3 and spawns >= 5:
            return "rare", f"a character in {len(quests)} quests, with {spawns} spawns"
        if slayer_master and not quests:
            return "uncommon", "a Slayer master"
        if quests:
            return "uncommon", f"a named character in {len(quests)} quests"
        # (one in no quests that is fought at level 30 or more goes by its combat level, below:
        # Glophren, the Champion of Champions, at 119)
        if level < 30:
            return "common", "a named character in no quests"
    if character and len(quests) >= 2:
        return "uncommon", f"a role in {len(quests)} quests"
    if slayer >= 5:
        return "uncommon", f"a Slayer monster of level {slayer}" + (f" with {spawns} spawns" if slayer >= 10 else "")
    if spawns >= 60:
        return "common", f"{spawns} spawns"
    # A Hunter creature or an NPC to pickpocket, by the level it needs, if it has no combat level.
    # One that can be fought goes by its combat level (below), unless it is a Hunter creature whose
    # Hunter level rates it higher: the chinchompas, fought at combat level 1 and 2, are caught at
    # Hunter 53 and 63. (Not one to pickpocket: a guard fought at 20 stays common.)
    by_level = skill_level_rarity(page)
    by_combat = "rare" if level >= 100 else "uncommon" if level >= 30 else "common"
    hunter = find_template(text, ["Hunter info"])[1] is not None
    if by_level is not None and (level == 0 or (hunter and RARITIES.index(by_level[0]) > RARITIES.index(by_combat))):
        return by_level
    if by_combat != "common":
        return by_combat, f"combat level {level}"
    # (with no gender the rules above don't see it as a character: Angurvadal, a sword)
    if (quests and not character and "Quest NPCs" in categories and race not in ANIMAL_RACES
            and not is_role(page["title"])):
        return "uncommon", f"a quest NPC in {len(quests)} quests"
    return "common", "an everyday NPC"


def is_god(page):
    """True for a god's page (see GODS)."""
    return "Gods" in page.get("categories", []) or strip_bracket(page["title"]) in GODS


def npc_candidate(page, kind, fields, names, words):
    """A candidate from an NPC or monster page."""
    notes = []

    if page["title"].endswith("(unreleased)"):
        return None, "unreleased"
    ids = all_ids(fields)
    # A stand-in with no model of its own is shown as the NPCs it turns into (Wizard Ellaron's id is
    # ARIANE1_ELLARON, which is ARIANE1_ELLARON_APPEARANCE in the game).
    # A stand-in for several NPCs, one of which the page lists itself, is only "whichever shows now": Spria's
    # SLAYER_MASTER_1_MULTI is Turael before While Guthix Sleeps and Spria after it. Only the page's own are kept.
    shown = []
    for i in ids:
        into = [t for t in LOOKS.turns_into(i) if t in names] if LOOKS.look(i) is None else []
        if any(t in ids for t in into):
            into = [t for t in into if t in ids]
        shown += [t for t in (into or [i]) if t not in shown]
    configs = [names[i] for i in shown if i in names]
    if not configs:
        return None, "no NPC id the plugin knows" if ids else "no NPC id on the page"
    name, desc = name_and_desc(page, fields, notes, versions_merge=True, places=words["location"])
    name = SAME_CARD.get(name, name)
    # A version the wiki gives no id is often the NPC as it usually is (Aris's "Human"): the game's
    # configs named for the NPC (DEMON_SLAYER_QIP_ARIS) come first then.
    versions = [k for k in fields if re.fullmatch(r"version\d+", k)]
    if BLANK_CONFIG.search(configs[0]) and len(versions) > len([k for k in fields if re.fullmatch(r"id\d+", k)]):
        configs = [n for n in configs_named(name, names) if n not in configs][:3] + configs
    # A page's other infoboxes of its name hold more of the NPC's looks (Zanik has nine, one for each
    # part of her story): one from each in turn, so the first few don't take every place in the list.
    others = other_infoboxes(page, fields)
    boxes = [configs] + [[names[i] for i in all_ids(box) if i in names] for box in others]
    configs = list(dict.fromkeys(c for turn in zip_longest(*boxes) for c in turn if c))
    # (a copy in the player-owned house looks the same: POH_GROWNCAT is GROWNCAT)
    configs = [c for c in configs if not (c.startswith("POH_") and c[len("POH_"):] in configs)]
    # (a blank stand-in a cutscene uses, DEMON_SLAYER_QIP_BLANK_NPC, shows nothing, so it goes last)
    configs = sorted(configs, key=lambda c: bool(BLANK_CONFIG.search(c)))
    is_pet = bool(PET_CATEGORIES & set(page.get("categories", [])))
    # A pet named for its kind in its infobox ("Cat") but more fully in its title ("Purple cat")
    # takes the title, so it isn't taken for the plain one.
    if is_pet and page["title"].lower().endswith(" " + name.lower()):
        name = page["title"]
    # A pet's young models (a puppy, a kitten, a baby) come after its grown ones, for a
    # page that lists its NPCs without naming its stages (the terrier's).
    if is_pet:
        configs = sorted(configs, key=lambda c: bool(re.search(r"PUPPY|KITTEN|BABY|JUVI", c)))

    tags = {}
    # The league regions of the NPC's versions: the first, and every other but one named for a quest
    # it only appears in (Reldo is in Falador for Succession) or for a place that doesn't count
    # (SECONDARY_PLACES: Manor Farm, the Dominion Tower). Chancy is in Rimmington and Varrock; the
    # Mage of Zamorak in the Wilderness and Varrock. Found all over the world (Global, like Rat) or
    # in several regions (Imp, Chicken: "Misthalin, Asgarnia, Kandarin"), it is a general card, which
    # has no region (the Card Builder puts a candidate without one in the general deck).
    regions = box_regions(fields)
    # A page's other infoboxes: with none in this one, the first of them that gives a region, by
    # any name (Zenevivia's NPC box has none, her Monster box says Misthalin, though for Love Story;
    # the Gargoyle sentinel's is its "Statue" box); with one, those of its name outside quests add
    # to it (Cruor: Asgarnia for Nex, Misthalin for the Angel of Death).
    if not regions:
        regions = next(filter(None, map(box_regions, other_infoboxes(page, fields, any_name=True))), [])
    elif regions != ["global"]:
        for other in others:
            regions += [r for r in box_regions(other, strict=True) if r not in regions and r != "global"]
    # A minigame that brings back monsters from elsewhere puts them in its own region too, which is
    # not where they are from (see SECONDARY_PLACES): left out when they have another.
    categories = page.get("categories", [])
    refought = {SECONDARY_PLACES[place] for box in [fields] + others for place in secondary_places(page, box)}
    if len(regions) > 1:
        regions = [r for r in regions if r not in refought] or regions
    home = next((HOME_REGIONS[c] for c in categories + [page["title"]] if c in HOME_REGIONS), None)
    if home in regions:
        regions = [home]
    regions = list(REGION_FIXES.get(page["title"], regions))
    # A page named for one of its places ("Firefly (The Lost Grove)", found in the Lost Grove and the
    # Piscatoris Hunter area) gets that place's region: the wiki lists the regions in the order of
    # the places ("Tirannwn,Kandarin"), so when there are as many of each, the place's is the one in
    # its position.
    places_listed = links(first_version(fields, "location"))
    bracket = title_bracket(page["title"])
    if len(regions) > 1 and bracket in places_listed and len(places_listed) == len(regions):
        regions = [regions[places_listed.index(bracket)]]
    # The wiki gives some NPCs no region (Lucien): they take the regions of their places, as the
    # NPCs that have one place them (PLACE_REGIONS).
    if not regions:
        implied = list(dict.fromkeys(PLACE_REGIONS[place.lower()] for place in links(" ".join(numbered_fields(fields, "location")))
                                     if place.lower() in PLACE_REGIONS))
        if implied:
            regions = implied
            notes.append("no league region on the wiki: " + ", ".join(implied) + " from its places")
    # (the regions tag is decided in merge_versions, with any other pages of the same card)

    # The location words for the place in the page title's brackets ("Guard (Catherby)",
    # "Lumbridge guardsman (Lumbridge Market)") and the places the infobox links to (Lumbridge
    # Castle -> lumbridge). A bracketed place that isn't a word yet is suggested as a new one if
    # the page is filed under it (the Card Builder points that out); other unknown places are only
    # mentioned in a note, as the infobox often links to a shop or building rather than a town.
    def location_word(place):
        return place if place in words["location"] else max(
            (w for w in words["location"] if place.startswith(w + "_")), key=len, default=None)

    # (every version's, Lucien's Ritual Site and the Flying Horse Inn he hides in disguised, when
    # they come to at most VERSION_PLACES; more is a role found all over, the trader crewmember's
    # twelve ports, and only the first version's are used)
    location_text = " ".join(numbered_fields(fields, "location"))
    if len({p.lower() for p in links(location_text) if not DATE_LINK.search(p)}) > VERSION_PLACES:
        location_text = first_version(fields, "location")
    # A monster's places are often only in its location table, as LocLine rows ("|loc=[[Mazcab]]"):
    # those are used when the infobox gives none, and there are at most LOCATION_TABLE_PLACES of
    # them (the airut's three; a giant spider's nine say it is found all over).
    if not location_text.strip():
        rows = [template_fields(row).get("loc", "") for row in find_templates(page.get("text", ""), ["LocLine"])]
        if len(set(links(" ".join(rows)))) <= LOCATION_TABLE_PLACES:
            location_text = " ".join(rows)
    places, new_words = [], []

    def add_place(place, new_ok):
        word = location_word(place) or (place if new_ok else None)
        if word and word not in places:
            places.append(word)
            if word not in words["location"]:
                new_words.append(f"location '{word}'")

    bracket = title_bracket(page["title"])
    if bracket:
        add_place(slug(bracket), place_in_brackets(page, fields))
    # Every place the infobox links to, as a new word if there is none for it yet (a shop or a
    # building as well as a town: change it to the town's in the Card Builder). Not a region or
    # the whole world, which are what the deck files and general cards are for.
    for target in links(location_text):
        place = slug(target)
        if place not in LEAGUE_REGIONS and place not in REGION_ALIASES and place != "gielinor" and not DATE_LINK.search(target):
            add_place(place, True)
    # A known place the page is filed under (Aggie: Draynor Village -> draynor). The category must
    # be the place itself, give or take "village", "town" or "city": "Lumbridge quests" or
    # "Taverley Dungeon" only mention one.
    gone = removed_places(npc_infobox(page)[1] or {})
    for wiki_category in page.get("categories", []):
        place = re.sub(r"_(village|town|city)$", "", slug(wiki_category))
        if place in words["location"] and place not in places and place not in gone:
            places.append(place)
    # (a place it is only fought again in, or met in the future, is left out when it has another:
    # Sigmund's Dominion Tower; the Stone face, only in the Dominion Tower, keeps it)
    secondary = {slug(place) for place in SECONDARY_PLACES}
    if any(p not in secondary for p in places):
        places = [p for p in places if p not in secondary]
    # (an NPC found all over, like Woman or Imp, has no location on the wiki, so a general card
    # only gets the places of something that lives in a few, like the crimson swift)
    if places:
        tags["location"] = places
    else:
        notes.append("no location on the wiki: add one if it has a home")

    category = []
    race = npc_race(page, fields)
    # The race's word, or the race itself as a new word (implings, titans) if it has none. A god
    # of an animal's race isn't an animal (Amascut's is Cat), and any god is tagged god.
    god = is_god(page)
    if race in RACE_WORDS:
        if RACE_WORDS[race] != "animal" or not god:
            category.append(RACE_WORDS[race])
    elif race and race not in RACE_NOT_WORDS:
        category.append(race)
    if god:
        category.append("god")
    page_categories = " ".join(page.get("categories", [])).lower()
    for key, word in CATEGORY_WORDS.items():
        if key in page_categories and word in words["category"] and word not in category:
            category.append(word)
    for wiki_category in page.get("categories", []):
        word, unless = CATEGORY_EXACT_WORDS.get(wiki_category.lower(), (None, None))
        if word and word in words["category"] and word not in category and unless not in category:
            category.append(word)
    if page["title"] in SITE_MANAGERS and "site_manager" not in category:
        category.append("site_manager")
    if kind == "Infobox Monster" and "monster" not in category:
        category.append("monster")
    if category:
        tags["category"] = category
    new_words += [f"category '{w}'" for w in category if w not in words["category"]]

    # Skills: a skill master's, from the skillcape they sell ("[[Defence cape]]" -> defence); a
    # skilling pet's ("the skilling pet for [[Mining]]"); and from the wiki's categories (thievable,
    # Slayer monsters, familiars).
    skills = cape_skills(fields, words)
    pet = re.search(r"skilling pets?\|skilling pet\]\] for (?:the )?\[\[(\w+)", page.get("text", ""))
    if pet and slug(pet.group(1)) in words["skills"]:
        skills.append(slug(pet.group(1)))
    for wiki_category in page.get("categories", []):
        # (a category named for a skill, "Hunter", files the NPCs that skill is trained on)
        named_for = slug(wiki_category)
        skill = CATEGORY_SKILLS.get(wiki_category) or (named_for if named_for in words["skills"] else None)
        if skill and skill not in skills:
            skills.append(skill)
    if skills:
        tags["skills"] = skills
    if new_words:
        notes.append("new tag words (add them to core/tagwords.lua, or change them): " + ", ".join(new_words))

    membership = membership_tag(fields, notes)
    if membership:
        tags["membership"] = membership

    gender = gender_of(page, fields)
    character = is_character(page, fields, race)
    # named: a person with a name, not a role (the Card Builder frames them close, like Bob; a
    # role or anyone else whole, like a guard).
    named = character and not is_role(name)
    rarity, why = npc_rarity(page, fields, character, named, words)
    notes.append(f"rarity is a guess ({why})")

    if first_version(fields, "removal") not in ("", "No"):
        notes.append("the wiki says this NPC was removed from the game")

    # (gender: the Card Builder picks a trade's male or female pose by it, such as
    # MALE_FARMER_INTERFACE_ANIM; race whether to frame it as short, like a dwarf.)
    return {"page": page["title"], "kind": "npc", "npc": configs[0], "others": configs[1:], "name": name,
            "league_regions": regions, "pet": is_pet,
            "named": named, "gender": gender, "race": race or None, "scenery": SCENERY_ART.get(page["title"]),
            "desc": desc, "rarity": rarity, "tags": tags, "notes": notes}, None


def lua_string(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def lua_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{k} = {lua_value(v)}" for k, v in value.items()) + " }"
    if isinstance(value, list):
        return "{ " + ", ".join(lua_value(v) for v in value) + " }"
    if isinstance(value, (int, float)):
        return str(value)
    if value is None:
        return "nil"
    return lua_string(value)


def write_candidates(found):
    lines = ["-- dev/wiki_candidates.lua",
             "-- Made by dev/wiki_cards.py from the RuneScape Wiki (runescape.wiki). Do not edit; run it again.",
             "-- Card candidates for the Wiki Review window (dev/wikireview.lua).",
             "return {"]
    for c in found:
        lines.append("    " + lua_value(c) + ",")
    lines.append("}")
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


SOURCES = CACHE / "sources.json"


def source(name, races=(), members=None, npcs=False, within=None):
    """A category or region to fetch, with the filters asked for with it (saved as just the name
    when it has none). `npcs`: only its NPCs (see --npcs); `within`: only its NPCs of that league
    region (see --within)."""
    races = sorted({slug(r) for r in races})
    if not races and not members and not npcs and not within:
        return name
    entry = {"name": name, "races": races, "members": members}
    if npcs:
        entry["npcs"] = True
    if within:
        entry["within"] = within
    return entry


def within_region(entry):
    """The league region (as the wiki names it) a saved category is narrowed to, or None."""
    return entry.get("within") if isinstance(entry, dict) else None


def npcs_only(entry):
    """True if a saved category or region is fetched for its NPCs only (--npcs)."""
    return isinstance(entry, dict) and entry.get("npcs", False)


def source_parts(entry):
    """A saved category or region as (name, races, members)."""
    if isinstance(entry, str):
        return entry, [], None
    return entry["name"], entry.get("races", []), entry.get("members")


def source_label(entry, region=False):
    """How a category or region is named in the candidates' sources (and the Wiki Review's list):
    "Lumbridge", "Misthalin (region)", "Lumbridge (dog)", "Global (region; rat, f2p)"."""
    name, races, members = source_parts(entry)
    within = within_region(entry)
    filters = ", ".join((["in " + within] if within else []) + races
                        + ([members] if members else []) + (["NPCs"] if npcs_only(entry) else []))
    if region:
        return f"{name} (region" + (f"; {filters})" if filters else ")")
    return f"{name} ({filters})" if filters else name


# The regions whose NPCs are general cards: found all over the world, or in several regions.
GENERAL_REGIONS = ("Global", MULTIPLE, NO_REGION)
# The other way: the wiki's names for those region words (the others are the word, capitalised).
WIKI_REGION_NAMES = {word: name.title() for name, word in REGION_ALIASES.items() if name in LEAGUE_REGIONS}


def passes(candidate, entry, own):
    """True if a candidate passes the filters of a category or region (a race filter is only for
    NPCs; items pass it). A general region's (GENERAL_REGIONS) must also be a general card: one
    with no regions of its own (`own`)."""
    name, races, members = source_parts(entry)
    if npcs_only(entry) and candidate["kind"] == "item":
        return False
    within = within_region(entry)
    if within and REGION_ALIASES.get(slug(within), slug(within)) not in (own or []):
        return False
    if name in GENERAL_REGIONS and own:
        return False
    if races and candidate["kind"] == "npc" and candidate.get("race") not in races:
        return False
    return not members or members in candidate["tags"].get("membership", [])


def remembered_sources(args):
    """The categories, regions and pages to make candidates from: this run's (with this run's
    --race and --members), added to the ones asked for before (unless --only), which are saved for
    next time."""
    saved = {}
    if SOURCES.exists() and not args.forget:
        saved = json.loads(SOURCES.read_text(encoding="utf-8"))
    this_run = {"categories": [source(c, args.race, args.members, args.npcs, args.within) for c in args.category],
                "regions": [source(r, args.race, args.members, args.npcs) for r in args.region],
                "weapons": [source(w, (), args.members) for w in args.weapons],
                "armour": [f"{slot}|{style}" for slot in args.armour for style in (args.style or [""])],
                "pages": list(args.page)}
    for key, new in this_run.items():
        saved.setdefault(key, [])
        for item in new:
            if item not in saved[key]:
                saved[key].append(item)
    if not (args.count or args.list):       # (a preview keeps nothing)
        SOURCES.parent.mkdir(parents=True, exist_ok=True)
        SOURCES.write_text(json.dumps(saved, indent=1), encoding="utf-8")
    chosen = this_run if args.count or args.list or args.only else saved
    return chosen["categories"], chosen["regions"], chosen.get("weapons", []), chosen["pages"], chosen.get("armour", [])


def candidate_sources(made, listed_in, filters, words):
    """The sources a candidate is shown under in the Wiki Review: those it was listed in whose
    filters it passes (a page asked for by name has none). One a general region listed that turns
    out to belong to one region (Fairy Very Wise, Global only in a later version) is filed under
    that region instead. (An NPC page's regions are its own here; merge_versions joins a card's.)"""
    own = made["tags"].get("regions") or region_tag(made.get("league_regions", []), words)[0]
    kept = [s for s in listed_in if s not in filters or passes(made, filters[s], own)]
    if not kept and own and any(source_parts(filters[s])[0] in GENERAL_REGIONS for s in listed_in if s in filters):
        kept = [source_label(WIKI_REGION_NAMES.get(own[0], own[0].replace("_", " ").title()), True)]
    return kept


def make_wiki(args):
    """The polite wiki client, with the contact from --contact or dev/wiki_contact.txt."""
    contact = args.contact
    if not contact and CONTACT_FILE.exists():
        # (utf-8-sig, as Windows editors often put an invisible marker at the start of the file)
        contact = (CONTACT_FILE.read_text(encoding="utf-8-sig").strip().splitlines() or [""])[0].strip()
    if not contact:
        print("No contact given: please pass --contact or put one in dev/wiki_contact.txt, so the wiki's"
              " admins can reach you if anything goes wrong.")
    return Wiki(contact, args.max_requests)


def bucket_key(name):
    """A bucket's name as the wiki's queries spell it ("Infobox seed" -> infobox_seed)."""
    return re.sub(r"\s+", "_", name.strip().lower())


def schema_fields(text):
    """{ field: type } from the text of a Bucket: page: the largest object in its JSON whose values
    are objects with a "type". Empty if the text is not JSON of that shape (it is printed anyway)."""
    try:
        data = json.loads(text)
    except ValueError:
        return {}
    best = {}

    def look(node):
        nonlocal best
        if isinstance(node, dict):
            fields = {k: v["type"] for k, v in node.items() if isinstance(v, dict) and "type" in v}
            if len(fields) > len(best):
                best = fields
            for value in node.values():
                look(value)
        elif isinstance(node, list):
            for value in node:
                look(value)

    look(data)
    return best


def bucket_peek(wiki, names, refresh):
    """{ name: { "schema": the Bucket: page's text, "fields": { field: type }, "rows": two sample
    rows, or "error" } } for each bucket (cached, so each is asked for once). The schemas of the
    buckets not cached are fetched together (one request); each then gets one sample query, selecting
    every field the schema has. None for a bucket the request limit ran out before."""
    out, todo = {}, []
    for name in names:
        cached = None if refresh else read_cache("buckets", "peek " + bucket_key(name))
        if cached is not None:
            out[name] = cached
        else:
            todo.append(name)
    schemas, asked = {}, set()
    for start in range(0, len(todo), 50):
        batch = todo[start:start + 50]
        answer = wiki.get({"action": "query", "titles": "|".join("Bucket:" + n.strip() for n in batch),
                           "prop": "revisions", "rvprop": "content", "rvslots": "main"})
        if answer is None:
            print("request limit reached: run again to carry on")
            break
        asked.update(batch)
        for page in answer["query"]["pages"]:
            if not page.get("missing") and page.get("revisions"):
                schemas[bucket_key(page["title"].split(":", 1)[-1])] = page["revisions"][0]["slots"]["main"]["content"]
    for name in todo:
        key = bucket_key(name)
        if key not in schemas:
            if name in asked:
                out[name] = {"schema": "", "fields": {}, "rows": [], "error": "no such bucket page"}
                write_cache("buckets", "peek " + key, out[name])
            continue
        fields = schema_fields(schemas[key])
        names_ = ", ".join(f"'{field}'" for field in fields if field != "page_name")
        query = f"bucket('{key}').select('page_name'{', ' + names_ if names_ else ''}).limit(2).run()"
        entry = {"schema": schemas[key], "fields": fields, "rows": []}
        try:
            answer = wiki.get({"action": "bucket", "query": query})
        except RuntimeError as error:
            entry["error"] = str(error)
            answer = {}
        if answer is None:
            print("request limit reached: run again to carry on")
            break
        entry["rows"] = answer.get("bucket", [])
        write_cache("buckets", "peek " + key, entry)
        out[name] = entry
    return out


def show_buckets(args):
    wiki = make_wiki(args)
    found = bucket_peek(wiki, args.bucket, args.refresh)
    for name in args.bucket:
        entry = found.get(name)
        print(f"\n== {name} ==")
        if entry is None:
            print("  (not fetched: the request limit ran out)")
            continue
        if entry.get("error"):
            print("  error:", entry["error"])
        if entry["fields"]:
            print("  fields:", ", ".join(f"{k} ({v})" for k, v in entry["fields"].items()))
        elif entry["schema"]:
            print("  schema (not the shape expected):", entry["schema"][:600])
        for row in entry["rows"]:
            print("  row:", json.dumps({k: (v if len(str(v)) < 70 else str(v)[:67] + "...") for k, v in row.items()},
                                       ensure_ascii=False))
    print(f"\n{args.max_requests - wiki.left} requests made")
    return 0


def show_subcategories(args):
    wiki = make_wiki(args)
    for category in args.subcategories:
        rows = list_subcategories(wiki, category, args.refresh)
        print(f"Subcategories of {category}: {len(rows)}")
        for name, pages, subcats in rows:
            print(f"  {name}  ({pages} pages" + (f", {subcats} subcategories" if subcats else "") + ")")
    print(f"{args.max_requests - wiki.left} requests made")
    print('Use a name with --category "NAME", or ask for its subcategories the same way.')
    return 0


def this_armour(args):
    """The armour sources asked for on this run's command line, as saved ("head|melee")."""
    return [f"{slot}|{style}" for slot in args.armour for style in (args.style or [""])]


def show_count(titles, sources, args, wiki):
    """The --count preview: how many pages each source would fetch, how many of them are cached
    already, and the requests and runs the rest take."""
    def cached(title):
        return not args.refresh and cache_path("pages", title).exists()

    for label in dict.fromkeys(label for title in titles for label in sources[title]):
        mine = [t for t in titles if label in sources[t]]
        print(f"  {label}: {len(mine)} pages ({sum(cached(t) for t in mine)} already cached)")
    to_fetch = sum(not cached(t) for t in titles)
    requests = math.ceil(to_fetch / BATCH)
    runs = max(1, math.ceil(requests / max(1, args.max_requests)))
    print(f"Total: {len(titles)} pages, {len(titles) - to_fetch} cached, {to_fetch} to fetch"
          f" = about {requests} requests ({runs} run{'s' if runs > 1 else ''} of {args.max_requests})")
    print(f"(This preview made {args.max_requests - wiki.left} requests; they are cached for the real run.)")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--category", action="append", default=[])
    parser.add_argument("--page", action="append", default=[])
    parser.add_argument("--region", action="append", default=[])
    parser.add_argument("--weapons", action="append", default=[], type=str.lower, choices=WEAPON_STYLES)
    parser.add_argument("--armour", action="append", default=[], type=str.lower, choices=ARMOUR_SLOTS)
    parser.add_argument("--style", action="append", default=[], type=str.lower, choices=ARMOUR_STYLES)
    parser.add_argument("--race", action="append", default=[])
    parser.add_argument("--members", choices=["f2p", "p2p"])
    parser.add_argument("--npcs", action="store_true")
    parser.add_argument("--within")
    parser.add_argument("--count", action="store_true")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--contact", default="")
    parser.add_argument("--max-requests", type=int, default=30)
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--only", action="store_true")
    parser.add_argument("--forget", action="store_true")
    parser.add_argument("--drops", action="append", default=[])
    parser.add_argument("--drops-from", action="append", default=[])
    parser.add_argument("--links-from", action="append", default=[])
    parser.add_argument("--until", default="")
    parser.add_argument("--all-bosses", action="store_true")
    parser.add_argument("--subcategories", action="append", default=[])
    parser.add_argument("--bucket", action="append", default=[])
    parser.add_argument("--shops", action="store_true")
    parser.add_argument("--item-drops", action="store_true")
    args = parser.parse_args()
    if args.subcategories:
        return show_subcategories(args)
    if args.bucket:
        return show_buckets(args)
    if args.item_drops:
        wiki = make_wiki(args)
        cards = json.loads(SITE_CARDS.read_text(encoding="utf-8"))["cards"]
        names = sorted({card["name"] for card in cards if card["kind"] == "item"})
        items, done = fetch_item_drops(wiki, names, args.refresh)
        print(f"{len(items)} items with a source{'' if done else ' so far'}; {args.max_requests - wiki.left} requests made")
        return 0
    if args.shops:
        wiki = make_wiki(args)
        items = fetch_shops(wiki, args.refresh)
        print(f"{len(items)} items on sale in coins; {args.max_requests - wiki.left} requests made")
        return 0
    if args.all_bosses:
        args.drops_from.append("Bosses")
        args.until = args.until or "Quest bosses"
    if (not args.category and not args.region and not args.weapons and not args.armour and not args.page and not args.drops
            and not args.drops_from and not args.links_from and not SOURCES.exists()):
        print(__doc__)
        return 1
    # (the pages a list page links to are asked for like --page ones, so they are remembered the same way)
    wiki = None
    for list_title in args.links_from:
        wiki = wiki or make_wiki(args)
        listed = fetch_pages(wiki, [list_title], args.refresh).get(list_title)
        if listed is None or listed.get("missing"):
            print(f'The page "{list_title}" could not be read: no pages taken from it')
            continue
        try:
            linked = linked_pages(listed.get("text", ""), args.until)
        except ValueError as problem:
            print(f'"{list_title}": {problem}, so nothing was taken from it')
            continue
        print(f'"{list_title}" links {len(linked)} pages' + (f' before "{args.until}"' if args.until else ""))
        args.page += [t for t in linked if t not in args.page]
    categories, regions, weapons, page_titles, armour = remembered_sources(args)
    if (not categories and not regions and not weapons and not armour and not page_titles and not args.drops
            and not args.drops_from):
        print("Nothing to fetch: give --category, --region, --weapons, --armour or --page.")
        return 1

    wiki = wiki or make_wiki(args)
    print("From:", ", ".join([source_label(c) for c in categories] + [source_label(r, True) for r in regions]
                             + ["Weapons: " + source_label(w) for w in weapons]
                             + ["Armour: " + a.replace("|", " ").strip() for a in armour]
                             + [f'page "{p}"' for p in page_titles]))
    # Each title, with the categories (or the page asked for) it came from, so the review window
    # can show one at a time.
    titles, sources = [], {}
    filters = {}        # a source's label -> the category or region it is, with its filters

    def add(title, source):
        if title not in sources:
            titles.append(title)
            sources[title] = []
        if source not in sources[title]:
            sources[title].append(source)

    for title in page_titles:
        add(title, title)
    # A filtered category or region is narrowed by asking the wiki first, so only its matching
    # pages are fetched (and checked again once they are).
    for entry in categories:
        name, races, members = source_parts(entry)
        label = source_label(entry)
        filters[label] = entry
        # (--refresh only re-asks for this run's categories, not every remembered one)
        refresh = args.refresh and name in args.category
        listed = category_pages(wiki, name, refresh)
        # (narrowed to the pages the region's structured data lists, before they are fetched: each
        # is checked by its own region once it is)
        within = within_region(entry)
        if within:
            in_region = region_pages(wiki, within, refresh)
            if in_region is None:
                print(f"  request limit reached before {label} was narrowed; it is fetched next run")
                continue
            in_region = set(in_region)
            listed = [t for t in listed if t in in_region]
        if races or members:
            listed = narrowed(wiki, listed, f'incategory:"{name}"', races, members, refresh)
            if listed is None:
                print(f"  request limit reached before {label} was narrowed; it is fetched next run")
                continue
        for title in listed:
            add(title, label)
    for entry in regions:
        name, races, members = source_parts(entry)
        label = source_label(entry, True)
        filters[label] = entry
        refresh = args.refresh and name in args.region
        listed = region_pages(wiki, name, refresh, members)
        if listed is None:
            continue                # (listed next run)
        if races:
            # (MULTIPLE's pages have no one value to search within, so the race is searched for
            # everywhere and matched against them)
            scope = "" if name in (MULTIPLE, NO_REGION) else f'insource:"leagueRegion = {name}"'
            listed = narrowed(wiki, listed, scope, races, None, refresh)
            if listed is None:
                print(f"  request limit reached before {label} was narrowed; it is fetched next run")
                continue
        for title in listed:
            add(title, label)
    for entry in weapons:
        name, _, members = source_parts(entry)
        label = "Weapons: " + source_label(entry)
        filters[label] = entry
        listed = weapon_pages(wiki, name, args.refresh and name in args.weapons)
        if listed is None:
            continue                # (listed next run)
        for title in listed:
            add(title, label)
    for entry in armour:
        slot, _, style = entry.partition("|")
        label = "Armour: " + (f"{slot} ({style})" if style else slot)
        listed = armour_pages(wiki, slot, style, args.refresh and entry in this_armour(args))
        if listed is None:
            continue                # (listed next run)
        for title in listed:
            add(title, label)
    if args.list:
        print_titles(titles, sources)
        return 0
    if args.count:
        return show_count(titles, sources, args, wiki)
    pages = fetch_pages(wiki, titles, args.refresh)
    # (the potion each potion flask holds gives its skills and level; it is read here, not made a candidate)
    held = [t for page in pages.values() if page and "Potion flasks" in page.get("categories", [])
            and flask_potion(page) is None
            for t in flask_potion_titles(page) if t not in pages and read_cache("pages", t) is None]
    if held:
        fetch_pages(wiki, list(dict.fromkeys(held)), False)
    drop_titles = list(args.drops)
    for list_title in args.drops_from:
        listed = fetch_pages(wiki, [list_title], args.refresh).get(list_title)
        if listed is None or listed.get("missing"):
            print(f'The page "{list_title}" could not be read: no drop rates asked for from it')
            continue
        try:
            linked = linked_pages(listed.get("text", ""), args.until)
        except ValueError as problem:
            print(f'"{list_title}": {problem}, so nothing was taken from it')
            continue
        print(f'"{list_title}" links {len(linked)} pages' + (f' before "{args.until}"' if args.until else ""))
        drop_titles += [t for t in linked if t not in drop_titles]
    drop_pages = fetch_pages(wiki, drop_titles, args.refresh) if drop_titles else {}
    drops = remember_drops(drop_pages)
    if drop_titles:
        print(f"Drop rates for {len(drops)} items are kept in {DROPS.relative_to(ROOT)}")
    # The Grand Exchange price of each item page, by asking the wiki for {{GEP|name}}.
    price_names = {title: price_name(dose_fields(pages[title], template_fields(
                       find_template(pages[title]["text"], ["Infobox Item"])[1] or ""))[0], title)
                   for title in titles if title in pages and "Infobox Item" in pages[title].get("text", "")}
    prices = fetch_prices(wiki, [n for n in price_names.values() if n], args.refresh) if price_names else {}

    NPC_IDS.update(npc_ids())
    names, words = npc_names(), allowed_words()
    if LOOKS.db is None:
        print("No readable client cache, so a candidate's models aren't checked for ones that look the same.")
    QUEST_DIFFICULTY.update(quest_difficulties(wiki, args.refresh))
    QUEST_BASES.update(map(quest_base, QUEST_DIFFICULTY))
    SLAYER_RACES.update(slayer_races(wiki, args.refresh))
    lists = fetch_pages(wiki, FARM_PAGES + [SHINY_PAGE, SITE_MANAGER_PAGE], args.refresh)
    FARM_LEVELS.update(farm_levels(lists[title] for title in FARM_PAGES if title in lists))
    FARM_SHINIES.update(shiny_animals(lists.get(SHINY_PAGE, {})))
    SITE_MANAGERS.update(site_managers(lists.get(SITE_MANAGER_PAGE, {})))
    PLACE_REGIONS.update(place_regions(json.loads(f.read_text(encoding="utf-8")) for f in (CACHE / "pages").glob("*.json")))
    # The other places of NPCs the wiki gives no region: their own pages give theirs (fetched once).
    unplaced = places_without_region(pages.values())
    for place, place_page in (fetch_pages(wiki, unplaced, False) if unplaced else {}).items():
        found = re.search(r"\|\s*leagueRegion\d*\s*=\s*([^\n|]+)", place_page.get("text", ""), re.I)
        regions = league_regions(plain(found.group(1))) if found else []
        if regions and regions != ["global"]:
            PLACE_REGIONS[place.lower()] = REGION_ALIASES.get(regions[0], regions[0])
    found, skipped = [], {}
    for title in titles:
        page = pages.get(title)
        if page is None:
            continue
        made, reason = candidate(page, names, words, prices.get(price_names.get(title)),
                                common_drop(pages[title].get('title') or title, drops))
        if made is not None:
            made["sources"] = candidate_sources(made, sources[title], filters, words)
            if not made["sources"]:
                made, reason = None, "not what its sources ask for (a race, free to play, NPCs only, or a region)"
        if made is not None:
            found.append(made)
        else:
            skipped[reason] = skipped.get(reason, 0) + 1
    found = split_god_versions(found, pages, names)
    look_of = lookalikes.cache_looks(LOOKS, NPC_IDS)
    if look_of is not None:
        found = fold_lookalikes(found, lookalikes.deck_cards(), look_of)
    found = merge_versions(found, words)
    found = tag_trainers(found, words)
    found.sort(key=lambda c: (c["kind"], (c["tags"].get("regions") or c["tags"].get("category") or ["~"])[0], c["name"]))
    write_candidates(found)

    print(f"{len(found)} candidates written to {OUTPUT.relative_to(ROOT)}")
    for reason, count in sorted(skipped.items()):
        print(f"  {count} pages skipped: {reason}")
    summary = f"{args.max_requests - wiki.left} requests made this run"
    if len(pages) < len(titles):
        summary += f"; {len(titles) - len(pages)} pages still to fetch (run it again)"
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
