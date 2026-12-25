# The hand patches of the Better Strongholds carry

`horizon-port-pack check` maps the standard structure libraries and leaves a
file whose types the game does not know as it is. YUNG's Better Strongholds'
placement type is one of those (`carry-report.json` →
`worldgen_types.unsupported: {"betterstrongholds:stronghold": 1}`), and the
game refuses a structure set with an unsupported placement — no start, no
`/locate`, nothing natural. The set is therefore rewritten as vanilla's
`minecraft:random_spread` plus Horizon's ring key.

## The Java it replaces

`Common/src/main/java/com/yungnickyoung/minecraft/betterstrongholds/world/placement/BetterStrongholdsPlacement.java`
(branch `1.21.1`, `137ecd25`): the class extends `RandomSpreadStructurePlacement`
and overrides only `isPlacementChunk`:

```java
long seed = ...getLevelSeed();
ChunkPos chunkPos = this.getPotentialStructureChunk(seed, chunkX, chunkZ);
if (chunkPos.x == chunkX && chunkPos.z == chunkZ) {
    int chunkDistance = (int) Math.sqrt((chunkX * chunkX) + (chunkZ * chunkZ));
    int shiftedChunkDistance = chunkDistance + (ringChunkThickness - chunkDistanceToFirstRing);
    int ringSection = shiftedChunkDistance / ringChunkThickness;
    if (maxRingSection.isPresent() && ringSection > maxRingSection.get()) return false;
    return ringSection % 2 == 1;
}
return false;
```

The codec's defaults for the inherited fields are vanilla's
(`locate_offset [0,0,0]`, `frequency_reduction_method default`, `frequency 1.0`,
`spread_type linear`, no `exclusion_zone`); the jar's file sets `salt`
596441294, `spacing` 85, `separation` 50, `chunk_distance_to_first_ring` 80,
`ring_chunk_thickness` 96, and **no** `max_ring_section`.

## The data it becomes

`horizon-world/src/worldgen/structure/start.rs:184` decodes
`"horizon:ring_sections": {"distance_to_first_ring", "thickness", "max_section"}`
and applies `(d + thickness - first) / thickness`, odd sections only, with the
same optional cap — the Java arithmetic exactly (the game's own test pins
`(d + 16) / 96` for first 80 / thickness 96, i.e. `d + 96 - 80`). Absent
`max_section` is the jar's unbounded case, so it is left out.

`patches/structure_set_stronghold.json` is the whole file; `tools/apply_patches.py`
copies it into the carried folder mod and is idempotent (the carry deletes
`content/carry` on a re-run, so the patch is re-applied after every carry).

## The leg processor (2026-11-25)

`Common/src/main/java/com/yungnickyoung/minecraft/betterstrongholds/world/processor/LegProcessor.java`
(branch `1.21.1`, `137ecd25`): `MapCodec.unit`, no JSON fields, in exactly eight
processor lists (`main`, `rooms/{armoury,grand_library,library_md,mess,portal_room,prison_lg}`,
`terminators`). `processBlock` acts on `YELLOW_STAINED_GLASS` and
`ORANGE_STAINED_GLASS` only, in the chunk being generated:

- yellow -> `stoneBrickSelector` = `STONE_BRICKS` default with `MOSSY` 0.3,
  `CRACKED` 0.2, `INFESTED` 0.05; orange -> `CYAN_TERRACOTTA`;
- a column of the same selector runs down through air/fluids from the block.

The game's `horizon:yung_pillar`
(`horizon-world/src/worldgen/structure/processor/pillars.rs`, `YungPillar::decode`
+ `YungRandomizer::get`) is the same processor: a `target_block`, a
`target_block_output` and `pillar_states` randomizer (each entry's
`probability` a share of `[0,1)`, the rest taking `defaultBlockState`), with
YUNG's centre-chunk guard. `patches/leg_processor_yung_pillar.json` is the two
mappings; `tools/apply_patches.py` inserts them before the vanilla
`minecraft:rule` where the Java entry sat.

**Documented difference:** the Java processor also builds stone-brick rafters
at the first two blocks of the column; `horizon:yung_pillar` draws only the
column. The platform has no rafter key at this pin, so the rafters stay a
recorded deviation (as in the other YUNG ports).

## The enhanced terrain adaptation (2026-12-16)

The structure's `enhanced_terrain_adaptation` is YUNG's API kernel
(`Common/src/main/java/.../terrainadaptation/adaptations/EnhancedTerrainAdaptation.java`,
branch `1.21.1`): a `kernel_size x kernel_size x kernel_size` weight table
`e^(-d²/kernel_distance)`, a `top` and a `bottom` action (`bury` +1, `carve` -1,
`none` 0) applied above and below a piece's floor, one `bottom_offset`, optional
`padding`, and YUNG's own junction gathering
(`EnhancedBeardifierHelper.java`: junctions of every nearby piece, not only
rigid ones) and box inflation (`YungJigsawStructure.adjustBoundingBox`:
`inflatedBy(kernelRadius)`).

The pin decodes the same kernel under `horizon:enhanced_terrain_adaptation`
(`horizon-world/src/worldgen/structure/enhanced_terrain.rs`,
`start.rs:494`), applies YUNG's 0.8 (piece) / 0.4 (junction) factors
(`horizon-core/src/density/beardifier.rs`), and models the two extra YUNG
behaviours as `rigid_junctions` and `inflate`
(`docs/modding/src/how-to/content-mods.md`, "enhanced_terrain_adaptation").
`patches/enhanced_terrain_adaptation.json` is the mapping:
`kernel_size` 24, `kernel_distance` 24, `bury`/`bury` from the jar, plus
`rigid_junctions: true` and `inflate: true` from the Java above.

**Remaining gap:** the jar's `max_y: 60` is a `yung_jigsaw` field the pin has no
decoder key for (the only `max_y` the structure code reads is
`horizon:start_checks`'), so it is not carried into behaviour.


## The banner processor (2026-12-16)

`Common/src/main/java/com/yungnickyoung/minecraft/betterstrongholds/world/processor/BannerProcessor.java`
(branch `1.21.1`, `137ecd25`, re-read through the GitHub API at that exact
commit and byte-identical to the branch tip): `MapCodec.unit`, no JSON fields,
in every one of the nine processor lists. `processBlock` acts on a
`GRAY_WALL_BANNER` whose pattern list is null or empty and replaces it with one
of three banners, `WALL_BANNERS.get(nextInt(3))`:

| Banner | Block | Pattern layers (bottom first) |
|---|---|---|
| enderman | magenta wall banner | small_stripes white, stripe_top black, half_horizontal_bottom black, border black, stripe_middle black, stripe_center black |
| wither | black wall banner | stripe_bottom gray, stripe_center black, half_horizontal gray, creeper black, skull black |
| portal | purple wall banner | small_stripes magenta, bricks purple, curly_border magenta, border black |

The Java keeps the placeholder's `HORIZONTAL_FACING` and copies the banner's
own block-entity tag (the pattern layers) onto the block.

The game's `horizon:pick`
(`horizon-world/src/worldgen/structure/processor.rs`, `Pick::decode`,
`Pick::apply`) picks one of a list of outcomes with one `nextFloat` draw,
optionally keeps the placeholder's properties (`Block.withPropertiesOf`), and
an outcome may carry a replacement `nbt` compound. `patches/banner_pick.json`
is the one mapping (three outcomes at equal thirds, the Java's `nextInt(3)`
distribution): the block states above with `keep_properties: true`, and each
outcome's `nbt` is `{id: "minecraft:banner", patterns: [...]}` so the placed
banner entity decodes with its layers
(`horizon-client/src/save.rs`, `decode_banner`; `horizon-items/src/banner_layer.rs`
reads `patterns` entries `{pattern, color}`).

**Documented difference:** the Java leaves a gray banner alone when its pattern
list is not empty; the game's pick matches the block name only, so the ten
decorated gray banners (cmd_yung 3, sealed_collapse 4, hallway_trap_0 2,
hallway_end_chest_trap 1) are recoloured too. `tools/verify_content.py` guards
that count.

**Registry ids:** the Java constants map to the 1.21.1 `banner_pattern` registry
keys, which 26.3 keeps unchanged (`STRIPE_SMALL` = `small_stripes`,
`HALF_HORIZONTAL_MIRROR` = `half_horizontal_bottom`; the other names are their
own). The `layers_from_nbt` list keeps a layer only when its pattern id and dye
name resolve.

## Gates for the processors the game cannot express (2026-12-16, re-measured at 7ec3f5b)

`horizon-world/src/worldgen/structure/processor.rs` at the pin decodes no
processor for the remaining Java ones:

- `armorstand_processor` (2 uses) and `itemframe_processor` (2): they dress an
  entity; the decode set has no entity processor (entities are not `BlockInfo`),
  and `horizon:edit` is a static block-entity NBT modifier on a `minecraft:rule`,
  not an entity one.
- `redstone_processor` (8): it reads the world below a redstone wire and writes
  a block there; no processor writes outside its own position except the pillar
  family, which is fixed to a placeholder column.
- `ruin_processor` (7): it turns a template block to air where the world is
  already air - expressible as a `minecraft:rule` with a `location_predicate`
  block_match air, but at the harness's in-air `/place` site it would gut the
  structure and the banner/chest legs with it, so it needs a buried-placement
  harness before it can be carried with its in-game proof.
- `end_portal_frame_processor` (1): it sets `eye=true` with probability
  `filledPortalFrameChance` (0.1 default) keeping the frame's facing.
  `horizon:pick` + `keep_properties` would copy the placeholder's `eye` back
  over the picked one (`with_properties_of`, processor.rs), and no key draws a
  chance for one property while keeping another.
