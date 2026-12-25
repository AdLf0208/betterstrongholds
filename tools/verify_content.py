#!/usr/bin/env python3
"""Static fidelity check: the carried Better Strongholds data against the jar.

The port is a data carry, so the harness has to prove the carry is faithful and
loadable *before* the game is started: every count is read from the ATM10
1.21.1 jar and compared with the carried folder mod, every template must be
byte-identical, every reference a file makes (template locations, structure
ids, loot tables, block ids in the palettes) must resolve, and the one hand
patch (the placement) must be present.

Usage: verify_content.py [--content DIR] [--jar FILE] [--resources DIR]

Exit 0 only if every check passes; each failure prints `FAIL:` and the last
line is `PASS` (the e2e reads the exit status).
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nbt  # noqa: E402

PORT = Path(__file__).resolve().parent.parent
DEFAULT_JAR = PORT.parent / "_shared/licence-cache/betterstrongholds-5.1.3.jar"
DEFAULT_CONTENT = PORT / "content" / "carry"
DEFAULT_RES = Path.home() / ".cache/horizon-e2e/root/data/horizon-launcher/versions/nightly-2026-12-24-ee172b7/.local/horizon-client/26.4.1"

NS = "betterstrongholds"
WORLDGEN = ("structure", "structure_set", "template_pool", "processor_list")


def json_files(root: Path, *parts: str) -> list[Path]:
    return sorted((root.joinpath(*parts)).rglob("*.json"))


def walk_elements(pool: dict):
    """Every pool element of a template pool, including nested lists."""
    for entry in pool.get("elements", []):
        element = entry.get("element", {})
        yield element
        yield from walk_elements(element)


def is_ruin_rule(processor: dict) -> bool:
    """A `minecraft:rule` that keeps the world's air: location air -> air.

    This is the data form of the jar's `ruin_processor`: RuinProcessor.java
    replaces a template block with air where the world block at its position
    is already air (`getBlockState(pos).isAir()`), unless the template block is
    in `safe_blocks` (empty in the jar's bare JSON).
    """
    if processor.get("processor_type") != "minecraft:rule":
        return False
    rules = processor.get("rules") or []
    if len(rules) != 1:
        return False
    rule = rules[0]
    location = rule.get("location_predicate") or {}
    output = rule.get("output_state") or {}
    return (location.get("predicate_type") == "minecraft:block_match"
            and location.get("block") == "minecraft:air"
            and output.get("id") == "minecraft:air")


class Verifier:
    def __init__(self, jar: Path, content: Path, res: Path) -> None:
        self.jar_path = jar
        self.jar = zipfile.ZipFile(jar)
        self.jar_names = set(self.jar.namelist())
        self.content = content
        self.res = res
        self.failures: list[str] = []
        facts = json.loads((res / "facts.json").read_text(encoding="utf-8"))
        self.blocks = {state[0] for state in facts["states"]}
        self.items = set(json.loads((res / "items.json").read_text(encoding="utf-8")))

    # ---------------------------------------------------------------- helpers
    def ok(self, message: str) -> None:
        print(f"ok: {message}")

    def fail(self, message: str) -> None:
        self.failures.append(message)
        print(f"FAIL: {message}", file=sys.stderr)

    def jar_json(self, name: str) -> dict:
        return json.loads(self.jar.read(name).decode("utf-8"))

    def carried(self, *parts: str) -> list[Path]:
        return json_files(self.content, "data", NS, *parts)

    def manifest(self) -> dict:
        text = (self.content / "horizon-mod.toml").read_text(encoding="utf-8")
        out = {}
        for line in text.splitlines():
            line = line.split("#", 1)[0].strip()
            if "=" in line:
                key, value = line.split("=", 1)
                out[key.strip()] = value.strip().strip('"')
        return out

    # ------------------------------------------------------------------ checks
    def counts(self) -> dict[str, int]:
        census = collections.Counter()
        for name in self.jar_names:
            if not name.startswith(f"data/{NS}/"):
                continue
            if name.endswith(".nbt"):
                census["nbt"] += 1
            elif name.endswith(".json"):
                parts = name.split("/")
                # data/<ns>/worldgen/<family>/<file> vs data/<ns>/<family>/<file>
                census[parts[3] if parts[2] == "worldgen" else parts[2]] += 1
        return census

    def check_counts(self) -> None:
        jar = self.counts()
        got = {
            "structure": len(self.carried("worldgen", "structure")),
            "structure_set": len(self.carried("worldgen", "structure_set")),
            "template_pool": len(self.carried("worldgen", "template_pool")),
            "processor_list": len(self.carried("worldgen", "processor_list")),
            "loot_table": len(self.carried("loot_table")),
            "nbt": len(list((self.content / "data" / NS / "structure").rglob("*.nbt"))),
        }
        for family, count in got.items():
            want = jar[family]
            if count != want:
                self.fail(f"{family}: carried {count}, the jar has {want}")
            else:
                self.ok(f"{family}: {count} carried = {want} in the jar")

        tags = json_files(self.content, "data", NS, "tags")
        if len(tags) != 2:
            self.fail(f"own tags: carried {len(tags)}, the jar has 2 (biome + structure)")
        else:
            self.ok(f"tags: {len(tags)} carried = 2 in the jar (has_structure biome, structure tag)")

        vanilla_tags = sorted((self.content / "data/minecraft/tags").rglob("*.json"))
        if [p.name for p in vanilla_tags] != ["eye_of_ender_located.json"]:
            self.fail(f"vanilla tag additions: {[p.name for p in vanilla_tags]}")
        else:
            self.ok("vanilla tag addition: data/minecraft/tags/worldgen/structure/eye_of_ender_located.json")

        lang = sorted((self.content / "assets" / NS / "lang").glob("*.json"))
        if len(lang) != 3:
            self.fail(f"lang: carried {len(lang)}, the jar has 3")
        else:
            self.ok("lang: 3 carried = 3 in the jar (en_us, ru_ru, uk_ua)")

    def check_templates_identical(self) -> None:
        carried = {p.relative_to(self.content).as_posix()
                   for p in (self.content / "data" / NS / "structure").rglob("*.nbt")}
        jar = {n for n in self.jar_names
               if n.startswith(f"data/{NS}/structure/") and n.endswith(".nbt")}
        missing = jar - carried
        extra = carried - jar
        if missing or extra:
            self.fail(f"templates: {len(missing)} missing, {len(extra)} extra")
            return
        changed = [n for n in sorted(jar) if self.jar.read(n) != (self.content / n).read_bytes()]
        if changed:
            self.fail(f"templates not byte-identical: {changed[:5]}")
        else:
            self.ok(f"templates: {len(jar)} carried byte-identical to the jar's")

    def check_structure(self) -> None:
        path = self.carried("worldgen", "structure")[0]
        structure = json.loads(path.read_text(encoding="utf-8"))
        if structure.get("type") != "yungsapi:yung_jigsaw":
            self.fail(f"structure type is {structure.get('type')}, not YUNG's jigsaw")
        else:
            self.ok("structure: type yungsapi:yung_jigsaw (read by the game as Draws::Yung)")
        jar_structure = self.jar_json(f"data/{NS}/worldgen/structure/{path.name}")
        for field in ("biomes", "start_pool", "start_jigsaw_name", "size",
                      "max_distance_from_center", "start_height"):
            if structure.get(field) != jar_structure.get(field):
                self.fail(f"structure field {field} changed: {structure.get(field)!r} != {jar_structure.get(field)!r}")
        else:
            self.ok("structure: biomes/start_pool/start_jigsaw_name/size/max_distance/start_height are the jar's")

    def check_structure_set(self) -> None:
        path = self.carried("worldgen", "structure_set")[0]
        data = json.loads(path.read_text(encoding="utf-8"))
        placement = data.get("placement", {})
        jar = self.jar_json(f"data/{NS}/worldgen/structure_set/{path.name}")["placement"]
        if placement.get("type") != "minecraft:random_spread":
            self.fail(f"placement type is {placement.get('type')!r}: the game refuses an unknown one")
        rings = placement.get("horizon:ring_sections")
        want_rings = {
            "distance_to_first_ring": jar["chunk_distance_to_first_ring"],
            "thickness": jar["ring_chunk_thickness"],
        }
        if rings != want_rings:
            self.fail(f"horizon:ring_sections is {rings}, the jar's ring fields are {want_rings}")
        else:
            self.ok(f"structure set: minecraft:random_spread + horizon:ring_sections {rings} "
                    f"(BetterStrongholdsPlacement's odd rings)")
        for field in ("salt", "spacing", "separation"):
            if placement.get(field) != jar.get(field):
                self.fail(f"placement {field} changed: {placement.get(field)} != {jar.get(field)}")
        if not ("max_ring_section" in jar or "max_section" in placement):
            self.ok("structure set: unbounded, as the jar is (no max_ring_section)")
        if "max_ring_section" in jar:
            self.fail("the jar has max_ring_section and the patch does not carry it")
        ids = [entry.get("structure") for entry in data.get("structures", [])]
        if ids != [f"{NS}:stronghold"]:
            self.fail(f"structure set names {ids}")
        else:
            self.ok("structure set: one entry, betterstrongholds:stronghold")

    def check_pools(self) -> None:
        structure_dir = self.content / "data" / NS / "structure"
        carried = {p.relative_to(structure_dir).with_suffix("").as_posix() for p in structure_dir.rglob("*.nbt")}
        missing = []
        elements = collections.Counter()
        for path in self.carried("worldgen", "template_pool"):
            pool = json.loads(path.read_text(encoding="utf-8"))
            for element in walk_elements(pool):
                kind = element.get("element_type")
                elements[kind] += 1
                location = element.get("location")
                if location and location.split(":", 1)[1] not in carried:
                    missing.append(f"{path.name}: {location}")
                for nested in element.get("elements", []) or []:
                    loc = nested.get("location")
                    if loc and loc.split(":", 1)[1] not in carried:
                        missing.append(f"{path.name}: {loc}")
        if missing:
            self.fail(f"pools name templates the package does not carry: {missing[:5]}")
        else:
            self.ok(f"pools: {sum(elements.values())} elements in 12 pools, every location a carried template")
        expected = collections.Counter({"minecraft:single_pool_element": 77, "yungsapi:yung_single_element": 17})
        if elements != expected:
            self.fail(f"pool element types {dict(elements)} != the jar's {dict(expected)}")
        else:
            self.ok(f"pools: element types are the jar's ({dict(elements)})")

    def check_pool_weights(self) -> None:
        """The pin decodes each pool entry's weight as Codec.intRange(1, 150).

        ee172b7's jigsaw.rs `weight()` leaves the whole pool out when any entry
        is outside 1..150 (`Horizon: template pool ... is left out`). The jar's
        `hall_doorway.json` carries weights 1100, 250 and 200, which 7ec3f5b
        accepted (as_i64, no range) and ee172b7 refuses: the carried weights
        are rescaled by /10 (ceil to 1) to keep the jar's relative odds inside
        the pin's range (recorded in notes.md under Upstream defects fixed).
        """
        bad = []
        rescaled = 0
        for path in self.carried("worldgen", "template_pool"):
            rel = path.relative_to(self.content / "data" / NS).as_posix()
            jar_name = f"data/{NS}/{rel}"
            jar_pool = None
            if jar_name in self.jar_names:
                jar_pool = json.loads(self.jar.read(jar_name).decode("utf-8"))
            car_pool = json.loads(path.read_text(encoding="utf-8"))
            for index, entry in enumerate(car_pool.get("elements", [])):
                weight = entry.get("weight")
                if not (isinstance(weight, int) and 1 <= weight <= 150):
                    bad.append(f"{path.name}: element {index} weight {weight!r} is outside the pin's 1..150 decode range")
                    continue
                if jar_pool is None or index >= len(jar_pool.get("elements", [])):
                    continue
                jar_weight = jar_pool["elements"][index].get("weight")
                if isinstance(jar_weight, int) and jar_weight > 150:
                    want = max(1, -(-jar_weight // 10))
                    if weight != want:
                        bad.append(f"{path.name}: element {index} weight {weight} != the jar {jar_weight} rescaled /10 ({want})")
                    else:
                        rescaled += 1
                elif isinstance(jar_weight, int) and weight != jar_weight:
                    bad.append(f"{path.name}: element {index} weight {weight} != the jar's {jar_weight}")
        if bad:
            self.fail("pools: " + "; ".join(bad[:6]))
        else:
            self.ok(f"pools: every element weight is in the pin's 1..150 decode range ({rescaled} jar weights >150 rescaled /10)")

    def check_processors(self) -> None:
        java = collections.Counter()
        rules = 0
        for path in self.carried("worldgen", "processor_list"):
            data = json.loads(path.read_text(encoding="utf-8"))
            for processor in data.get("processors", []):
                kind = processor.get("processor_type", "")
                if kind == "minecraft:rule":
                    if is_ruin_rule(processor):
                        continue
                    rules += 1
                    for rule in processor.get("rules", []):
                        state = rule.get("output_state", {})
                        if "Name" in state:
                            self.fail(f"{path.name}: a rule output_state is still 1.21.1's {{Name}} shape")
                        name = state.get("id")
                        if name and name not in self.blocks:
                            self.fail(f"{path.name}: rule output {name} is not a 26.4.1 block")
                elif kind.startswith("minecraft:") or kind.startswith("horizon:"):
                    pass
                else:
                    java[kind] += 1
        if java:
            self.fail(f"processor lists still name Java processors: {dict(java)}")
        else:
            self.ok("processor lists: no Java processor left (the game refuses a list holding one)")
        if rules != 9:
            self.fail(f"processor lists: {rules} vanilla minecraft:rule processors, the jar has 9")
        else:
            self.ok("processor lists: the 9 vanilla minecraft:rule processors stay")

    def check_yung_pillar(self) -> None:
        """The jar's bare `leg_processor` (8 uses) must be carried as the game's
        `horizon:yung_pillar`, with the Java class's own target blocks and
        randomizers (LegProcessor.java at upstream commit 137ecd25):

        * yellow stained glass -> stoneBrickSelector (mossy 0.3, cracked 0.2,
          infested 0.05, default stone bricks), and the same column;
        * orange stained glass -> cyan terracotta, the same stone-brick column.
        """
        # Independent expected values: read from the Java processor, not from
        # the files under test.
        brick = {"id": "minecraft:stone_bricks"}
        stone_selector = {
            "entries": [
                {"blockState": {"id": "minecraft:mossy_stone_bricks"}, "probability": 0.3},
                {"blockState": {"id": "minecraft:cracked_stone_bricks"}, "probability": 0.2},
                {"blockState": {"id": "minecraft:infested_stone_bricks"}, "probability": 0.05},
            ],
            "defaultBlockState": brick,
        }
        want = {
            "minecraft:yellow_stained_glass": (stone_selector, stone_selector),
            "minecraft:orange_stained_glass": (
                {"entries": [], "defaultBlockState": {"id": "minecraft:cyan_terracotta"}},
                stone_selector,
            ),
        }
        java_uses = 0
        mapped = 0
        for path in self.carried("worldgen", "processor_list"):
            jar_name = "data/%s/worldgen/processor_list/%s" % (
                NS, path.relative_to(self.content / "data" / NS / "worldgen" / "processor_list").as_posix())
            jar_list = self.jar_json(jar_name)
            jar_has_leg = any(p.get("processor_type") == f"{NS}:leg_processor"
                              for p in jar_list.get("processors", []))
            data = json.loads(path.read_text(encoding="utf-8"))
            pillars = [p for p in data.get("processors", [])
                       if p.get("processor_type") == "horizon:yung_pillar"]
            if jar_has_leg:
                java_uses += 1
            if len(pillars) != (2 if jar_has_leg else 0):
                self.fail(f"{path.name}: {len(pillars)} horizon:yung_pillar entries, "
                          f"expected {2 if jar_has_leg else 0} (jar leg_processor={jar_has_leg})")
                continue
            for pillar in pillars:
                target = pillar.get("target_block", {}).get("id")
                if target not in want:
                    self.fail(f"{path.name}: yung_pillar target {target!r} is not "
                              "yellow/orange stained glass (LegProcessor.java)")
                    continue
                expected_output, expected_pillar = want[target]
                for field, expected in (("target_block_output", expected_output),
                                        ("pillar_states", expected_pillar)):
                    got = pillar.get(field)
                    if got != expected:
                        self.fail(f"{path.name}: yung_pillar {field} for {target} is "
                                  f"{got!r}, the Java processor gives {expected!r}")
                        continue
                    ids = [e["blockState"]["id"] for e in got["entries"]]
                    ids.append(got["defaultBlockState"]["id"])
                    unknown = [i for i in ids if i not in self.blocks]
                    if unknown:
                        self.fail(f"{path.name}: yung_pillar {field} names blocks "
                                  f"26.4.1 does not have: {unknown}")
                mapped += 1
        if java_uses != 8:
            self.fail(f"the jar has {java_uses} lists with leg_processor, expected 8")
        else:
            self.ok("jar: leg_processor appears in 8 processor lists")
        if mapped == 2 * java_uses and java_uses == 8:
            self.ok("processor lists: 16 horizon:yung_pillar mappings "
                    "(yellow -> weathered stone bricks, orange -> cyan terracotta; "
                    "both with the stone-brick column), every block a 26.4.1 id")
        else:
            self.fail(f"processor lists: {mapped} yung_pillar mappings for {java_uses} "
                      "leg_processor uses (expected 16)")

    def check_ore_rare(self) -> None:
        """The jar's bare `ore_processor` (2 uses) and `rare_block_processor`
        (2 uses) must be carried as `horizon:pick`, with the cumulative `below`
        bounds and default of the Java classes' BlockStateRandomizers
        (OreChances.java / RareBlockChances.java at upstream 137ecd25):

        * nether gold ore -> coal .2, iron .2, gold .2, lapis .15, redstone .15,
          emerald .05, diamond .05; default coal ore;
        * purpur block -> iron .3, quartz .3, gold .3, diamond .1; default iron.
        """
        # Independent expected values: read from the Java classes, not from the
        # files under test. `below` is cumulative (YUNG's `get` walks
        # `currBottom <= f < currBottom + probability`, one nextFloat draw).
        def picks(entries):
            below = 0.0
            out = []
            for share, block in entries:
                below = round(below + share, 10)  # clean decimals, not float artifacts
                out.append({"below": below, "state": {"id": "minecraft:" + block}})
            return out

        ore_entries = [(.2, "coal_ore"), (.2, "iron_ore"), (.2, "gold_ore"),
                       (.15, "lapis_ore"), (.15, "redstone_ore"),
                       (.05, "emerald_ore"), (.05, "diamond_ore")]
        rare_entries = [(.3, "iron_block"), (.3, "quartz_block"),
                        (.3, "gold_block"), (.1, "diamond_block")]
        want = {
            "minecraft:nether_gold_ore": {
                "picks": picks(ore_entries),
                "default": {"state": {"id": "minecraft:coal_ore"}},
            },
            "minecraft:purpur_block": {
                "picks": picks(rare_entries),
                "default": {"state": {"id": "minecraft:iron_block"}},
            },
        }
        java_uses = collections.Counter()
        mapped = collections.Counter()
        for path in self.carried("worldgen", "processor_list"):
            jar_name = "data/%s/worldgen/processor_list/%s" % (
                NS, path.relative_to(self.content / "data" / NS / "worldgen" / "processor_list").as_posix())
            jar_list = self.jar_json(jar_name)
            for kind in (f"{NS}:ore_processor", f"{NS}:rare_block_processor"):
                java_uses[kind] += sum(p.get("processor_type") == kind
                                       for p in jar_list.get("processors", []))
            data = json.loads(path.read_text(encoding="utf-8"))
            for pick in data.get("processors", []):
                if pick.get("processor_type") != "horizon:pick":
                    continue
                target = pick.get("block")
                if target not in want:
                    continue
                expected = want[target]
                for field in ("picks", "default"):
                    got = pick.get(field)
                    if got != expected[field]:
                        self.fail(f"{path.name}: pick for {target} {field} is "
                                  f"{got!r}, the Java randomizer gives {expected[field]!r}")
                        continue
                    ids = ([e["state"]["id"] for e in got] if field == "picks"
                           else [got["state"]["id"]])
                    unknown = [i for i in ids if i not in self.blocks]
                    if unknown:
                        self.fail(f"{path.name}: pick {field} names blocks "
                                  f"26.4.1 does not have: {unknown}")
                mapped[target] += 1
        if java_uses[f"{NS}:ore_processor"] != 2:
            self.fail(f"the jar has {java_uses[f'{NS}:ore_processor']} ore_processor uses, expected 2")
        else:
            self.ok("jar: ore_processor appears in 2 processor lists")
        if java_uses[f"{NS}:rare_block_processor"] != 2:
            self.fail(f"the jar has {java_uses[f'{NS}:rare_block_processor']} "
                      "rare_block_processor uses, expected 2")
        else:
            self.ok("jar: rare_block_processor appears in 2 processor lists")
        for target, expected in want.items():
            if mapped[target] != 2:
                self.fail(f"processor lists: {mapped[target]} horizon:pick mappings "
                          f"for {target}, expected 2")
            else:
                self.ok(f"processor lists: 2 horizon:pick mappings for {target} "
                        "(cumulative below bounds + default from the Java shared), "
                        "every block a 26.4.1 id")

    def check_banner(self) -> None:
        """The jar's bare `banner_processor` (9 uses, every processor list)
        must be carried as the game's `horizon:pick`, with the three banners'
        block states and pattern layers (BannerProcessor.java at upstream
        branch 1.21.1):

        * magenta wall banner: small_stripes white, stripe_top black,
          half_horizontal_bottom black, border black, stripe_middle black,
          stripe_center black (the enderman banner);
        * black wall banner: stripe_bottom gray, stripe_center black,
          half_horizontal gray, creeper black, skull black (the wither one);
        * purple wall banner: small_stripes magenta, bricks purple,
          curly_border magenta, border black (the portal one).

        `getRandomBanner` is `nextInt(3)`: the three outcomes share 1/3 each.
        The Java processor keeps the placeholder's facing and only touches a
        gray banner whose pattern list is empty; `keep_properties` carries the
        facing (the game copies the placeholder's properties on the picked
        block), and the pattern list rides the pick's `nbt` outcome.
        """
        # Independent expected values: read from BannerProcessor.java, not from
        # the files under test. The Java constants' registry ids are the 1.21.1
        # banner_pattern keys (STRIPE_SMALL = small_stripes, and
        # HALF_HORIZONTAL_MIRROR = half_horizontal_bottom per the 1.21.1 mappings);
        # the registry is unchanged at 26.4.1.
        want = [
            ("minecraft:magenta_wall_banner", [
                ("small_stripes", "white"), ("stripe_top", "black"),
                ("half_horizontal_bottom", "black"), ("border", "black"),
                ("stripe_middle", "black"), ("stripe_center", "black")]),
            ("minecraft:black_wall_banner", [
                ("stripe_bottom", "gray"), ("stripe_center", "black"),
                ("half_horizontal", "gray"), ("creeper", "black"),
                ("skull", "black")]),
            ("minecraft:purple_wall_banner", [
                ("small_stripes", "magenta"), ("bricks", "purple"),
                ("curly_border", "magenta"), ("border", "black")]),
        ]
        dyes = {"white", "orange", "magenta", "light_blue", "yellow", "lime",
                "pink", "gray", "light_gray", "cyan", "purple", "blue",
                "brown", "green", "red", "black"}
        patterns_dir = self.res / "data/minecraft/banner_pattern"
        expected = [
            (
                {"id": block},
                {
                    "id": "minecraft:banner",
                    "patterns": [{"pattern": f"minecraft:{p}", "color": c} for p, c in layers],
                },
            )
            for block, layers in want
        ]
        java_uses = 0
        mapped = 0
        for path in self.carried("worldgen", "processor_list"):
            jar_name = "data/%s/worldgen/processor_list/%s" % (
                NS, path.relative_to(self.content / "data" / NS / "worldgen" / "processor_list").as_posix())
            jar_list = self.jar_json(jar_name)
            jar_has_banner = any(p.get("processor_type") == f"{NS}:banner_processor"
                                 for p in jar_list.get("processors", []))
            data = json.loads(path.read_text(encoding="utf-8"))
            processors = data.get("processors", [])
            picks = [p for p in processors
                     if p.get("processor_type") == "horizon:pick"
                     and p.get("block") == "minecraft:gray_wall_banner"]
            if jar_has_banner:
                java_uses += 1
            if len(picks) != (1 if jar_has_banner else 0):
                self.fail(f"{path.name}: {len(picks)} gray_wall_banner horizon:pick entries, "
                          f"expected {1 if jar_has_banner else 0} (jar banner_processor={jar_has_banner})")
                continue
            for pick in picks:
                if pick.get("keep_properties") is not True:
                    self.fail(f"{path.name}: the banner pick does not keep the placeholder's "
                              "facing (keep_properties must be true)")
                if "default" in pick:
                    self.fail(f"{path.name}: the banner pick has a default, the Java always picks")
                got = pick.get("picks")
                if not isinstance(got, list) or len(got) != len(expected):
                    self.fail(f"{path.name}: banner pick has {got!r}, the Java has "
                              f"{len(expected)} outcomes")
                    continue
                bad = False
                for i, (outcome, (state, want_nbt)) in enumerate(zip(got, expected)):
                    # nextInt(3): equal thirds; the bound is f32 in the game.
                    if abs(outcome.get("below", -1) - (i + 1) / 3) > 1e-6:
                        self.fail(f"{path.name}: banner pick {i} bound is "
                                  f"{outcome.get('below')}, the Java draws uniformly ({i + 1}/3)")
                        bad = True
                    if outcome.get("state") != state or outcome.get("nbt") != want_nbt:
                        self.fail(f"{path.name}: banner pick {i} is "
                                  f"{outcome.get('state')}/{outcome.get('nbt')!r}, "
                                  f"the Java processor gives {state}/{want_nbt!r}")
                        bad = True
                if bad:
                    continue
                for outcome in got:
                    block = outcome["state"]["id"]
                    if block not in self.blocks:
                        self.fail(f"{path.name}: banner pick names {block}, not a 26.4.1 block")
                    for layer in outcome["nbt"]["patterns"]:
                        pid = layer["pattern"].split(":", 1)[1]
                        if not (patterns_dir / f"{pid}.json").is_file():
                            self.fail(f"{path.name}: pattern {layer['pattern']} is not a 26.4.1 banner_pattern")
                        if layer["color"] not in dyes:
                            self.fail(f"{path.name}: pattern colour {layer['color']} is not a dye")
                mapped += 1
        if java_uses != 9:
            self.fail(f"the jar has {java_uses} lists with banner_processor, expected 9")
        else:
            self.ok("jar: banner_processor appears in 9 processor lists (every list)")
        if mapped != java_uses:
            self.fail(f"processor lists: {mapped} gray_wall_banner horizon:pick mappings for "
                      f"{java_uses} banner_processor uses (expected {java_uses})")
        else:
            self.ok(f"processor lists: {mapped} gray_wall_banner horizon:pick mappings "
                    "(3 banners each: state + pattern layers from the Java), every id a 26.4.1 id")

        gray = decorated = 0
        for path in (self.content / "data" / NS / "structure").rglob("*.nbt"):
            template = nbt.read(path.read_bytes())
            names = [entry.get("Name") for entry in template.get("palette", [])]
            for block in template.get("blocks", []):
                if names[block["state"]] != "minecraft:gray_wall_banner":
                    continue
                gray += 1
                if (block.get("nbt") or {}).get("patterns"):
                    decorated += 1
        # The Java only recolours a gray banner with an empty pattern list; the
        # game's pick matches the block, so a decorated gray banner is
        # recoloured too. Known deviation (10: cmd_yung 3, sealed_collapse 4,
        # hallway_trap_0 2, hallway_end_chest_trap 1), recorded in notes.md and
        # patches/SOURCES.md - the guard makes a carry change visible.
        if decorated > 10:
            self.fail(f"templates: {decorated} gray wall banners carry patterns; the pick "
                      "would overwrite them (the Java leaves a decorated banner)")
        else:
            self.ok(f"templates: {gray} gray wall banners, {decorated} decorated "
                    "(the Java leaves those; the pick cannot tell - recorded deviation)")

    def check_ruin(self) -> None:
        """The jar's bare `ruin_processor` (7 uses) must be carried as a
        `minecraft:rule` that keeps the world's air (RuinProcessor.java at
        upstream 137ecd25: a template block becomes air where the world block
        is already air, `safe_blocks` empty in the jar's JSON).

        The Java processor sits first in each list, runs only during world
        generation and honours a config toggle; the data rule goes first too
        but has no such guard, so it also applies to `/place` (deviation
        recorded in notes.md).
        """
        java_uses = 0
        mapped = 0
        for path in self.carried("worldgen", "processor_list"):
            jar_name = "data/%s/worldgen/processor_list/%s" % (
                NS, path.relative_to(self.content / "data" / NS / "worldgen" / "processor_list").as_posix())
            jar_list = self.jar_json(jar_name)
            jar_processors = jar_list.get("processors", [])
            jar_has_ruin = any(p.get("processor_type") == f"{NS}:ruin_processor"
                               for p in jar_processors)
            if jar_has_ruin:
                java_uses += 1
                if jar_processors[0].get("processor_type") != f"{NS}:ruin_processor":
                    self.fail(f"{path.name}: the jar's ruin_processor is not first "
                              f"({jar_processors[0].get('processor_type')}) - the check assumes it")
            data = json.loads(path.read_text(encoding="utf-8"))
            processors = data.get("processors", [])
            ruin = [i for i, p in enumerate(processors) if is_ruin_rule(p)]
            expected = 1 if jar_has_ruin else 0
            if len(ruin) != expected:
                self.fail(f"{path.name}: {len(ruin)} ruin rule(s), expected {expected} "
                          f"(jar ruin_processor={jar_has_ruin})")
                continue
            if ruin and ruin[0] != 0:
                self.fail(f"{path.name}: the ruin rule is at index {ruin[0]}, "
                          "the Java processor was first")
            if ruin:
                rule = processors[ruin[0]]["rules"][0]
                if rule.get("input_predicate") != {"predicate_type": "minecraft:always_true"}:
                    self.fail(f"{path.name}: ruin rule input predicate "
                              f"{rule.get('input_predicate')!r}, the Java tests every template block")
                if (rule.get("output_state") or {}).get("id") not in self.blocks:
                    self.fail(f"{path.name}: ruin rule output is not a 26.4.1 block")
                mapped += 1
        if java_uses != 7:
            self.fail(f"the jar has {java_uses} lists with ruin_processor, expected 7")
        else:
            self.ok("jar: ruin_processor appears in 7 processor lists")
        if java_uses != 7 or mapped != java_uses:
            self.fail(f"processor lists: {mapped} ruin rules for {java_uses} "
                      "ruin_processor uses (expected 7)")
        else:
            self.ok(f"processor lists: {mapped} ruin rules (world air -> air, "
                    "first in the list, from the Java)")

    def check_enhanced_terrain(self) -> None:
        """The jar's yung_jigsaw `enhanced_terrain_adaptation` kernel must be
        carried as the game's `horizon:enhanced_terrain_adaptation` (the pin
        decodes it on a structure: `start.rs` reads it; the shape is
        docs/modding/src/how-to/content-mods.md "enhanced_terrain_adaptation").

        YUNG's API also gathers every nearby piece's junctions (not only rigid
        ones) and inflates the start's box by the kernel radius
        (EnhancedBeardifierHelper.java, YungJigsawStructure.adjustBoundingBox),
        which the game models with `rigid_junctions` and `inflate`. The mod's
        `max_y` has no decoder key at this pin and stays a recorded gap.
        """
        path = self.carried("worldgen", "structure")[0]
        carried = json.loads(path.read_text(encoding="utf-8"))
        jar = self.jar_json(f"data/{NS}/worldgen/structure/{path.name}")
        java = jar.get("enhanced_terrain_adaptation")
        if not java:
            self.fail("the jar's structure carries no enhanced_terrain_adaptation: "
                      "the check assumes the 5.1.3 artefact")
            return
        want = {
            "kernel_size": java["kernel_size"],
            "kernel_distance": java["kernel_distance"],
            "top": java["top"],
            "bottom": java["bottom"],
            "rigid_junctions": True,
            "inflate": True,
        }
        if "enhanced_terrain_adaptation" in carried:
            self.fail("structure: the raw yungsapi enhanced_terrain_adaptation is still "
                      "there (inert: the game reads horizon:enhanced_terrain_adaptation)")
        got = carried.get("horizon:enhanced_terrain_adaptation")
        if got is None:
            self.fail(f"structure: 0 horizon:enhanced_terrain_adaptation entries, expected 1 "
                      f"(jar enhanced_terrain_adaptation=True)")
            return
        for field, expected in want.items():
            if got.get(field) != expected:
                self.fail(f"structure: enhanced_terrain_adaptation {field} is "
                          f"{got.get(field)!r}, the jar/YUNG's API gives {expected!r}")
        if got == want:
            self.ok("structure: horizon:enhanced_terrain_adaptation carries the jar's kernel "
                    f"({want['kernel_size']}/{want['kernel_distance']}, "
                    f"{want['top']}/{want['bottom']}) with YUNG's rigid junctions + inflated box")

    def check_template_blocks(self) -> None:
        unknown = collections.Counter()
        entities = collections.Counter()
        loot = set()
        for path in (self.content / "data" / NS / "structure").rglob("*.nbt"):
            template = nbt.read(path.read_bytes())
            for paletted in template.get("palettes", []):
                for entry in paletted.get("palette", []):
                    name = entry.get("Name")
                    if name and name not in self.blocks:
                        unknown[name] += 1
            for block in template.get("blocks", []):
                entity = block.get("nbt")
                if isinstance(entity, dict) and isinstance(entity.get("LootTable"), str):
                    loot.add(entity["LootTable"])
            for entity in template.get("entities", []):
                if isinstance(entity.get("nbt"), dict):
                    kind = entity["nbt"].get("id")
                    if isinstance(kind, str):
                        entities[kind] += 1
        if unknown:
            self.fail(f"templates name blocks 26.4.1 does not have: {dict(unknown)}")
        else:
            self.ok("templates: every palette entry is a block 26.4.1 has")
        carried_loot = {f"{NS}:chests/{p.stem}" for p in self.carried("loot_table", "chests")}
        unknown_loot = {t for t in loot
                        if not t.startswith("minecraft:") and t not in carried_loot}
        if unknown_loot:
            self.fail(f"templates name loot tables the package does not carry: {unknown_loot}")
        else:
            self.ok(f"templates: {len(loot)} chest loot tables, all carried or vanilla")
        if entities:
            self.ok(f"templates: {sum(entities.values())} entities ({', '.join(sorted(entities))})")

    def check_loot(self) -> None:
        unknown = collections.Counter()
        named = 0

        def walk(value):
            nonlocal named
            if isinstance(value, dict):
                name = value.get("name")
                if isinstance(name, str) and name.startswith("minecraft:"):
                    named += 1
                    if name not in self.items:
                        unknown[name] += 1
                for child in value.values():
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)

        for path in self.carried("loot_table"):
            walk(json.loads(path.read_text(encoding="utf-8")))
        if unknown:
            self.fail(f"loot tables name items 26.4.1 does not have: {dict(unknown)}")
        else:
            self.ok(f"loot tables: every one of the {named} items they name is a 26.4.1 item")

    def check_tags(self) -> None:
        biome_tag = self.carried("tags", "worldgen", "biome", "has_structure")[0]
        data = json.loads(biome_tag.read_text(encoding="utf-8"))
        values = data.get("values", [])
        optional = [v for v in values if isinstance(v, dict)]
        if any(v.get("required") is not False for v in optional):
            self.fail("the biome tag has a non-optional entry object")
        else:
            self.ok(f"biome tag: {len(values)} entries, {len(optional)} optional "
                    f"(#forge:/#c:/#byg:, dropped by the game as unknown)")
        plain = [v for v in values if isinstance(v, str)]
        vanilla = [v for v in plain if v.startswith("#minecraft:")]
        own = [v for v in plain if not v.startswith("#minecraft:")]
        if not vanilla:
            self.fail("the biome tag has no #minecraft: biome tag")
        else:
            self.ok(f"biome tag: {len(vanilla)} #minecraft: biome-tag entries, {len(own)} plain biome ids")

        own_tag = self.carried("tags", "worldgen", "structure")[0]
        ids = json.loads(own_tag.read_text(encoding="utf-8")).get("values", [])
        if ids != [f"{NS}:stronghold"]:
            self.fail(f"structure tag values {ids}")
        else:
            self.ok("structure tag: betterstrongholds:stronghold")

        vanilla_add = self.content / "data/minecraft/tags/worldgen/structure/eye_of_ender_located.json"
        ids = json.loads(vanilla_add.read_text(encoding="utf-8")).get("values", [])
        if f"{NS}:stronghold" not in ids:
            self.fail("eye_of_ender_located does not name our structure")
        else:
            self.ok("vanilla tag addition: eye_of_ender_located names betterstrongholds:stronghold")

    def check_outside(self) -> None:
        outside = self.content.parent / "outside"
        names = [p.name for p in outside.rglob("*.json")] if outside.is_dir() else []
        if names != ["follow_ender_eye.json"]:
            self.fail(f"outside/ holds {names}, expected only the vanilla advancement")
        else:
            self.ok("outside: data/minecraft/advancement/story/follow_ender_eye.json "
                    "(vanilla data a content mod may not hold)")
        packaged = [p for p in (self.content / "data/minecraft").rglob("*") if p.is_file()]
        if any(p.suffix == ".json" and "advancement" in p.parts for p in packaged):
            self.fail("the package carries a vanilla advancement")
        else:
            self.ok("package: no vanilla advancement inside it (only tag additions under data/minecraft)")

    def check_manifest_and_licence(self) -> None:
        manifest = self.manifest()
        if manifest.get("id") != NS:
            self.fail(f"manifest id is {manifest.get('id')!r}")
        for key, want in (("api", "0.2"), ("side", "both"), ("version", "0.2.6")):
            if manifest.get(key) != want:
                self.fail(f"manifest {key} is {manifest.get(key)!r}, expected {want!r}")
        if manifest.get("capabilities") != '["registries"]':
            self.fail(f"manifest capabilities are {manifest.get('capabilities')!r}")
        self.ok("manifest: id/version 0.2.6/api 0.2/side both/capabilities registries")

        licence_dir = self.content / "data" / NS / "licence"
        for name in ("copying.txt", "notice.txt"):
            if not (licence_dir / name).is_file():
                self.fail(f"the package has no {name}")
        text = (licence_dir / "copying.txt").read_text(encoding="utf-8") if (licence_dir / "copying.txt").is_file() else ""
        if "GNU LESSER GENERAL PUBLIC LICENSE" not in text or "Version 3, 29 June 2007" not in text:
            self.fail("copying.txt is not the LGPL v3 text")
        else:
            self.ok("licence: LGPL v3 text and the NOTICE are inside the package (data/betterstrongholds/licence/)")

    def check_worldgen_record(self) -> None:
        report = json.loads((self.content.parent / "carry-report.json").read_text(encoding="utf-8"))
        types = report["worldgen_types"]
        # The raw carry cannot know the mod's placement type; the patch is what
        # makes the set runnable, so the report must show it and nothing else.
        if types["unsupported"] != {f"{NS}:stronghold": 1}:
            self.fail(f"carry report: unexpected unsupported worldgen types: {types['unsupported']}")
        else:
            self.ok("carry report: the one unsupported type is the placement, which the patch replaces")
        dropped = sum(types["processors_dropped"].values())
        if dropped != 41:
            self.fail(f"carry report: {dropped} Java processors dropped, expected the jar's 41 uses")
        else:
            self.ok(f"carry report: {dropped} Java processor uses dropped, counted by type")
        lost = types["rules_lost"]
        if lost != {"yungsapi:yung_jigsaw enhanced_terrain_adaptation": 1, "yungsapi:yung_jigsaw max_y": 1}:
            self.fail(f"carry report: unexpected YUNG's fields lost: {lost}")
        else:
            self.ok("carry report: the raw carry loses YUNG's max_y and enhanced_terrain_adaptation "
                    "(the patch restores the latter; max_y stays a gap)")

    def run(self) -> int:
        self.check_counts()
        self.check_templates_identical()
        self.check_structure()
        self.check_structure_set()
        self.check_pools()
        self.check_pool_weights()
        self.check_processors()
        self.check_yung_pillar()
        self.check_ore_rare()
        self.check_banner()
        self.check_ruin()
        self.check_enhanced_terrain()
        self.check_template_blocks()
        self.check_loot()
        self.check_tags()
        self.check_outside()
        self.check_manifest_and_licence()
        self.check_worldgen_record()
        if self.failures:
            print(f"\nFAIL: {len(self.failures)} check(s) failed", file=sys.stderr)
            return 1
        print("\nPASS: the carried data matches the jar and every reference resolves")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--jar", type=Path, default=DEFAULT_JAR)
    parser.add_argument("--content", type=Path, default=DEFAULT_CONTENT)
    parser.add_argument("--resources", type=Path, default=DEFAULT_RES)
    args = parser.parse_args()
    return Verifier(args.jar, args.content, args.resources).run()


if __name__ == "__main__":
    sys.exit(main())
