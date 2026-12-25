#!/usr/bin/env python3
"""Re-apply the Better Strongholds carry patches (idempotent).

`horizon-port-pack check` rewrites `content/carry/` from the jar, so every hand
patch lives in `patches/` and is copied in by this script after a fresh carry:

  1. `data/betterstrongholds/worldgen/structure_set/stronghold.json` — the mod's
     own placement type (`betterstrongholds:stronghold`, Java) becomes vanilla's
     `minecraft:random_spread` with `horizon:ring_sections`, which the game runs
     (provenance and the arithmetic: `patches/SOURCES.md`).
  2. `data/betterstrongholds/worldgen/processor_list/*.json` — the jar's bare
     `betterstrongholds:leg_processor` (8 uses) becomes two `horizon:yung_pillar`
     processors: YELLOW_STAINED_GLASS -> the Java stone-brick selector and a
     column, ORANGE_STAINED_GLASS -> cyan terracotta and the same column
     (LegProcessor.java at upstream commit 137ecd25). Inserted before the
     vanilla `minecraft:rule`, where the Java processor sat.
  3. `horizon-mod.toml` — the port's own version/description/authors, and the
     manifest comment naming the licence (the carried one says "for local use
     only", which stays true).

   4. `data/betterstrongholds/worldgen/processor_list/*.json` — the jar's bare
      `betterstrongholds:ore_processor` (2 uses) and `rare_block_processor`
      (2 uses) become the game's `horizon:pick`: nether gold ore -> the
      OreChances shares and purpur block -> the RareBlockChances shares
      (OreChances.java / RareBlockChances.java at upstream 137ecd25). Inserted
      before the vanilla `minecraft:rule`, where the Java processors sat.

   5. `data/betterstrongholds/worldgen/structure/stronghold.json` - the mod's
      `enhanced_terrain_adaptation` kernel (YUNG's API, `yungsapi:custom`) becomes
      the game's `horizon:enhanced_terrain_adaptation`, which `start.rs` decodes;
      `rigid_junctions` and `inflate` carry YUNG's own gathering
      (EnhancedBeardifierHelper, YungJigsawStructure.adjustBoundingBox). The
      mod's `max_y` has no decoder key and stays.

   6. `data/betterstrongholds/worldgen/processor_list/*.json` - the jar's bare
      `betterstrongholds:banner_processor` (9 uses, every list) becomes one
      `horizon:pick` on the gray wall banner: the three banners' block states
      (facing kept) and their pattern layers as the pick's `nbt`
      (BannerProcessor.java at upstream 1.21.1). Inserted before the vanilla
      `minecraft:rule`, where the Java processor sat.

   7. `data/betterstrongholds/worldgen/processor_list/*.json` - the jar's bare
      `betterstrongholds:ruin_processor` (7 uses: main, 5 rooms, terminators)
      becomes a vanilla `minecraft:rule` that keeps the world's air: a template
      block whose world position is air is not placed (RuinProcessor.java:
      `getBlockState(pos).isAir()` -> `Blocks.AIR`, `safe_blocks` empty).
      Inserted first, where the Java processor sat.

   8. `data/betterstrongholds/worldgen/template_pool/*.json` — the jar's
      `hall_doorway.json` carries entry weights 1100, 250 and 200, above the
      pin's `Codec.intRange(1, 150)` weight decode at ee172b7 (`jigsaw.rs`
      `weight()`, which leaves the whole pool out — the stronghold then grows
      only the start piece: measured run 51706801763, 596 stone bricks vs 941
      at 7ec3f5b, no chest rooms). Rescale every weight above 150 by /10
      (ceil to 1) so the jar's relative odds stay inside 1..150.

Prints one line per patch and exits non-zero if the carried tree is missing.

    apply_patches.py [--content DIR] [--check]
        --content DIR  the carried tree (default the port's content/carry)
        --check        write nothing; exit 1 if a patch is not applied (hosted ladder)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PORT = Path(__file__).resolve().parents[1]
CONTENT = PORT / "content" / "carry"
PATCHES = PORT / "patches"

MANIFEST = """\
# YUNG's Better Strongholds 5.1.3, carried from the ATM10 1.21.1 jar by
# horizon-port-pack; content API 0.2, verified at campaign pin ee172b7 (Minecraft 26.4.1).
# Licence: LGPL-3.0-only (META-INF/neoforge.mods.toml: license = "LGPLv3");
# the text travels in data/betterstrongholds/licence/ inside this package and
# as LICENSE at the port root. Local use only until publishing is approved.
id = "betterstrongholds"
name = "YUNG's Better Strongholds"
version = "0.2.6"
description = "A complete redesign of Minecraft's strongholds (worldgen data carry)"
authors = ["YUNGNICKYOUNG", "Acarii"]
api = "0.2"
side = "both"
capabilities = ["registries"]
"""


def is_ruin_rule(processor: dict) -> bool:
    """A `minecraft:rule` that keeps the world's air (location air -> air)."""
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--content", type=Path, default=CONTENT,
                        help="the carried tree (default the port's content/carry)")
    parser.add_argument("--check", action="store_true",
                        help="write nothing; exit 1 if a patch is not applied")
    args = parser.parse_args()
    content, check = args.content, args.check
    if not (content / "horizon-mod.toml").is_file():
        print(f"missing carried tree: {content}", file=sys.stderr)
        return 1
    missing = 0

    def write(target: Path, text: str, message: str) -> None:
        nonlocal missing
        if check:
            missing += 1
            print(f"MISSING {target.relative_to(content)}: {message}")
        else:
            target.write_text(text, encoding="utf-8")
            print(f"patched {target.relative_to(content)}: {message}")

    target = content / "data/betterstrongholds/worldgen/structure_set/stronghold.json"
    data = json.loads((PATCHES / "structure_set_stronghold.json").read_text(encoding="utf-8"))
    placement = data["placement"]
    assert placement["type"] == "minecraft:random_spread", placement["type"]
    assert "horizon:ring_sections" in placement, "the ring key is the point of the patch"
    text = json.dumps(data, indent=2) + "\n"
    if target.is_file() and target.read_text(encoding="utf-8") == text:
        print(f"kept {target.relative_to(content)}: {placement['type']} + horizon:ring_sections")
    else:
        write(target, text, f"{placement['type']} + horizon:ring_sections")

    # The jar names `betterstrongholds:leg_processor` (MapCodec.unit, no JSON
    # fields) in exactly these 8 lists; the carry drops the whole entry because
    # an unknown processor type refuses the list. Put the game's YUNG pillar
    # mapping where the Java processor sat: before the vanilla `minecraft:rule`.
    leg_lists = (
        "main.json",
        "rooms/armoury.json",
        "rooms/grand_library.json",
        "rooms/library_md.json",
        "rooms/mess.json",
        "rooms/portal_room.json",
        "rooms/prison_lg.json",
        "terminators.json",
    )
    # The jar names banner_processor in every processor list (9).
    banner_lists = leg_lists + ("statues.json",)
    mapping = json.loads((PATCHES / "leg_processor_yung_pillar.json").read_text(encoding="utf-8"))
    assert [p["target_block"]["id"] for p in mapping] == [
        "minecraft:yellow_stained_glass", "minecraft:orange_stained_glass"]
    for name in leg_lists:
        target = content / "data/betterstrongholds/worldgen/processor_list" / name
        data = json.loads(target.read_text(encoding="utf-8"))
        present = [p for p in data["processors"]
                   if p.get("processor_type") == "horizon:yung_pillar"]
        if present:
            print(f"kept {target.relative_to(content)}: {len(present)} yung_pillar mappings")
            continue
        data["processors"] = mapping + data["processors"]
        write(target, json.dumps(data, indent=2) + "\n",
              "leg_processor -> 2 x horizon:yung_pillar")

    # OreChances.java / RareBlockChances.java at 137ecd25 are bare MapCodec.unit
    # processors (no JSON fields): the carry drops them. Their whole behaviour is
    # a BlockStateRandomizer, which the game reads as `horizon:pick` (cumulative
    # `below` bounds + `default`, one nextFloat draw). Put each mapping where the
    # Java processor sat, before the vanilla `minecraft:rule`.
    picks = json.loads((PATCHES / "ore_rare_pick.json").read_text(encoding="utf-8"))
    lists = {
        "main.json": [picks["ore"], picks["rare"]],
        "rooms/armoury.json": [picks["ore"]],
        "rooms/grand_library.json": [picks["rare"]],
    }
    for name, mappings in lists.items():
        target = content / "data/betterstrongholds/worldgen/processor_list" / name
        data = json.loads(target.read_text(encoding="utf-8"))
        present = {p.get("block") for p in data["processors"]
                   if p.get("processor_type") == "horizon:pick"}
        absent = [m for m in mappings if m["block"] not in present]
        if not absent:
            print(f"kept {target.relative_to(content)}: {len(present)} horizon:pick mappings")
            continue
        data["processors"] = absent + data["processors"]
        write(target, json.dumps(data, indent=2) + "\n",
              f"{', '.join(m['block'].split(':')[1] for m in absent)} -> horizon:pick")

    # BannerProcessor.java at 137ecd25 replaces a gray wall banner (empty
    # pattern list) with one of three banners: the block state and the pattern
    # layers. `horizon:pick` carries both (state + nbt outcome, keep_properties
    # for the facing), so put it before the vanilla `minecraft:rule`, where the
    # Java processor sat. The Java also leaves a *decorated* gray banner alone
    # (its pattern list is not empty); the pick matches the block only, so the
    # 10 decorated banners in 5 templates are recoloured too - a recorded
    # deviation (patches/SOURCES.md).
    banner = json.loads((PATCHES / "banner_pick.json").read_text(encoding="utf-8"))
    for name in banner_lists:
        target = content / "data/betterstrongholds/worldgen/processor_list" / name
        data = json.loads(target.read_text(encoding="utf-8"))
        processors = data["processors"]
        if any(p.get("processor_type") == "horizon:pick"
               and p.get("block") == banner["block"] for p in processors):
            print(f"kept {target.relative_to(content)}: 1 gray_wall_banner horizon:pick")
            continue
        at = next((i for i, p in enumerate(processors)
                   if p.get("processor_type") == "minecraft:rule"), len(processors))
        processors.insert(at, banner)
        write(target, json.dumps(data, indent=2) + "\n",
              "banner_processor -> horizon:pick (3 banners, state + patterns)")

    # RuinProcessor.java at 137ecd25 replaces a template block with air where
    # the world already holds air (its `safe_blocks` list is empty in the jar's
    # bare JSON). The pin's `minecraft:rule` expresses exactly that: location
    # air -> air. The Java processor is its list's first entry, so the rule goes
    # first, before the picks that would otherwise consume a block the ruin
    # removes anyway. Deviation: the Java runs only during world generation
    # (WorldGenRegion) and honours a config toggle; the data rule has no guard.
    ruin = json.loads((PATCHES / "ruin_rule.json").read_text(encoding="utf-8"))
    ruin_lists = (
        "main.json",
        "rooms/armoury.json",
        "rooms/grand_library.json",
        "rooms/library_md.json",
        "rooms/mess.json",
        "rooms/prison_lg.json",
        "terminators.json",
    )
    for name in ruin_lists:
        target = content / "data/betterstrongholds/worldgen/processor_list" / name
        data = json.loads(target.read_text(encoding="utf-8"))
        processors = data["processors"]
        if any(is_ruin_rule(p) for p in processors):
            print(f"kept {target.relative_to(content)}: 1 ruin rule")
            continue
        processors.insert(0, ruin)
        write(target, json.dumps(data, indent=2) + "\n",
              "ruin_processor -> minecraft:rule (world air -> air)")

    # The mod's enhanced_terrain_adaptation (YUNG's API) is inert as written:
    # the game decodes `horizon:enhanced_terrain_adaptation` on the structure
    # (start.rs) and applies YUNG's own 0.8/0.4 factors. YUNG also gathers every
    # piece's junctions and inflates the start's box by the kernel radius, so
    # the mapping carries rigid_junctions + inflate (patches/SOURCES.md). The
    # mod's `max_y` has no decoder key at this pin and stays a gap.
    target = content / "data/betterstrongholds/worldgen/structure/stronghold.json"
    data = json.loads(target.read_text(encoding="utf-8"))
    mapping = json.loads(
        (PATCHES / "enhanced_terrain_adaptation.json").read_text(encoding="utf-8"))
    key, adapted = next(iter(mapping.items()))
    raw = data.pop("enhanced_terrain_adaptation", None)
    if raw is None and data.get(key) == adapted:
        print(f"kept {target.relative_to(content)}: {key} "
              f"{adapted['kernel_size']}/{adapted['kernel_distance']} "
              f"{adapted['top']}/{adapted['bottom']}")
    else:
        if raw is not None:
            for field in ("kernel_size", "kernel_distance", "top", "bottom"):
                assert raw[field] == adapted[field], (field, raw[field], adapted[field])
        data[key] = adapted
        write(target, json.dumps(data, indent=2) + "\n",
              f"enhanced_terrain_adaptation -> {key}")

    # The jar's `hall_doorway.json` carries entry weights 1100, 250 and 200.
    # ee172b7 decodes every pool entry weight as Codec.intRange(1, 150)
    # (jigsaw.rs `weight()`) and leaves the whole pool out when one is outside
    # it, so the stronghold would grow only its start piece. Rescale weights
    # above 150 by /10 (ceil to 1) to keep the jar's relative odds in range.
    pools_dir = content / "data/betterstrongholds/worldgen/template_pool"
    for target in sorted(pools_dir.rglob("*.json")):
        data = json.loads(target.read_text(encoding="utf-8"))
        high = [e for e in data.get("elements", [])
                if isinstance(e.get("weight"), int) and e["weight"] > 150]
        if not high:
            continue
        for entry in high:
            entry["weight"] = max(1, -(-entry["weight"] // 10))
        write(target, json.dumps(data, indent=2) + "\n",
              f"{len(high)} pool weight(s) >150 rescaled /10 into the pin's 1..150 range")

    manifest = content / "horizon-mod.toml"
    if manifest.read_text(encoding="utf-8") == MANIFEST:
        print(f"kept {manifest.relative_to(content)}")
    else:
        write(manifest, MANIFEST, "id, 0.2.6, licence comment")

    if check and missing:
        print(f"FAIL: {missing} patch(es) not applied", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

