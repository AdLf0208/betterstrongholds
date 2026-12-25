# YUNG's Better Strongholds — port notes

Ported from **YUNG's Better Strongholds 5.1.3** (NeoForge 1.21.1, jar
`YungsBetterStrongholds-1.21.1-NeoForge-5.1.3.jar`, the exact ATM10 8.x file)
for **Minecraft 26.3** on Horizon **`1d63e0a5a37a7a708eb0b32b49bf0dfeb28ed8a9`**
(horizon-mixins `5a64af938ec86b00d53d16a408aabc0038fb3e57`, schema 6).
Content-only `.hmod`: no native module, no Rust, no hooks. The 2026-11-25
`leg_processor` and ore/rare-block slices were verified at the campaign pin
**`0a875da91dbb0fdcb7ba8c42c11341aa229af51a`** + mixins
`e59da9094f0c2fdda6c627fe9eff22dec6a906f0` (content API 0.2, package format 6 —
unchanged from the carry's pin, so the package shape did not move).

**Class + tier: `content` / `data`** (`ports/_shared/source-map/atm10-sources.csv:68`,
mirroring `docs/modpacks/atm10-mods.csv`). The approach is the tier's
**carry-over** shape from `horizon/docs/modpacks.md` §"Carry-over: data and
assets" and §"Worldgen carry-over": the jar's `assets/` and `data/` upgraded to
26.3 by `horizon-port-pack`, with **one** hand rewrite (the mod's Java placement
type) and no gameplay code. The jar has **32 classes and 2 mixins**, but every
one of them is registration, a processor, a config screen or a patch to vanilla
behaviour — nothing that a `data`-tier port may express — so the tier is not
re-tiered by this port: the code half is recorded as gaps.

**Licence: LGPL-3.0-only → rank 1 (copyleft).** Read from the mod's own files,
not from Modrinth: `META-INF/neoforge.mods.toml` says `license = "LGPLv3"`, the
jar's `LICENSE_YungsBetterStrongholds` (7,817 B) is the GNU LGPL v3 text, and
the upstream repository's licence is LGPL-3.0. Copyleft is publishable under the
same licence with its complete source; **local-only until the maintainer
approves publishing** (ARCHITECTURE.md §8). The licence text and a NOTICE travel
with the port (`LICENSE`, `LICENSE-NOTICE.md`) **and inside the package**
(`data/betterstrongholds/licence/{copying,notice}.txt`).

## Provenance (no deviation)

| | |
|---|---|
| Pack record | `AllTheMods/ATM-10/config/crash_assistant/modlist.json` → `YungsBetterStrongholds-1.21.1-NeoForge-5.1.3.jar`, `modrinthHash` `5d06a5850af7c577612d4592706a8e156bbe1cbf` |
| Modrinth | project `kidLKymU` (`yungs-better-strongholds`), version `8U0dIfSM`, `1.21.1-NeoForge-5.1.3`, file 461,244 B |
| Downloaded | `https://cdn.modrinth.com/data/kidLKymU/versions/8U0dIfSM/YungsBetterStrongholds-1.21.1-NeoForge-5.1.3.jar` |
| SHA-1 | `5d06a5850af7c577612d4592706a8e156bbe1cbf` — **equal to ATM10's record** |
| SHA-256 | `a9cab2fc01538368862365691f7d215309801aed0b390351681b6b60a1db7b58` |
| Evidence jar | `ports/_shared/licence-cache/betterstrongholds-5.1.3.jar` (kept) |

This is the pack's version, so **not** a fallback. The jar's `neoforge.mods.toml`
declares `yungsapi >= 1.21.1-NeoForge-5.1.4` as a required dependency; the port
needs no part of it at 26.3 (the game reads `yungsapi:yung_jigsaw` and
`yungsapi:yung_single_element` itself, `jigsaw::Draws::Yung`).

## Upstream analysis (analysis aid only)

Repository `https://github.com/YUNG-GANG/YUNGs-Better-Strongholds`, branch
`1.21.1` (commit `137ecd25`, the release's branch). Files read:
`world/placement/BetterStrongholdsPlacement.java`,
`mixin/DisableVanillaStrongholdsMixin.java`,
`mixin/LocateStrongholdCommandMixin.java`, the processor classes by name and
field set, and the datapack layout. The port is a clean-room **data carry**;
no Java was translated.

Behaviours extracted, and where each one went:

| Upstream behaviour | This port |
|---|---|
| `BetterStrongholdsPlacement.isPlacementChunk`: odd rings of `ring_chunk_thickness` chunks starting `chunk_distance_to_first_ring` out, optional `max_ring_section`, on top of a random spread (salt/spacing/separation) | **carried as data**: `minecraft:random_spread` + `horizon:ring_sections` (the game's `(d + thickness - first) / thickness` is the Java arithmetic; no `max_ring_section` in the jar, so unbounded) |
| `DisableVanillaStrongholdsMixin`: `tryGenerateStructure` returns false for `StructureType.STRONGHOLD` | **gap** — Horizon has no `horizon:disables` key at this pin (a structure set's placement parses only `exclusion_zone`, `min_distance_from_world_origin`, `ring_sections`, `avoid_biomes` and `start_checks`). Vanilla strongholds keep generating alongside ours |
| `LocateStrongholdCommandMixin`: `/locate structure stronghold` refuses with "Use /locate structure betterstrongholds:stronghold instead!" | **gap** — command behaviour is code, not data |
| Eight Java structure processors (ruin, banner, ore, armor stand, item frame, rare block, redstone, leg) | **gap** — dropped from the nine processor lists by the carry (the game refuses a list holding an unknown type, and with it every pool naming the list). The vanilla `minecraft:rule` processors they precede **stay**, so the mossy/cracked/infested weathering and the red-glass → TNT swap still run |
| `yungsapi:yung_jigsaw` structure: `size` 15, start pool, start jigsaw name, uniform absolute `start_height` −30..11, `max_distance_from_center` 116, `liquid_settings` | **carried as written**; the game assembles it as YUNG's jigsaw |
| `max_y: 60` and `enhanced_terrain_adaptation` (`yungsapi:custom`, kernel 24/24, bury above and below) | **not run at this pin** — counted in the carry report's `rules_lost` (the structure is not buried by its own kernel; vanilla terrain adaptation only) |

## Jar inventory and carry verdict

`horizon-port-pack check ports/_shared/licence-cache/betterstrongholds-5.1.3.jar ports/betterstrongholds/content`
→ **`Partly. 10 loot tables, 120 worldgen files port; not 41 structure
processors written in Java, 1 worldgen file of a type written in Java.`**
(`_shared/evidence/betterstrongholds/check-cli.txt`, `check.json`).

| Family | Jar | Carried | Notes |
|---|---:|---:|---|
| `worldgen/structure` | 1 | **1** | `yungsapi:yung_jigsaw` as written |
| `worldgen/structure_set` | 1 | **1** | placement rewritten (below) |
| `worldgen/template_pool` | 12 | **12** | 77 `minecraft:single_pool_element` + 17 `yungsapi:yung_single_element`, 94 elements |
| `worldgen/processor_list` | 9 | **9** | 41 Java processor uses dropped, 9 vanilla `minecraft:rule` processors kept |
| `structure/*.nbt` | 97 | **97** | byte-identical to the jar's |
| `loot_table/chests` | 10 | **10** | 1.21.1 → 26.3 shape (`conditions`→`condition`, `functions`→`modifier`, `uniform` rolls) |
| `tags/worldgen/biome/has_structure` | 1 | **1** | 37 entries: 6 `#minecraft:` biome tags, 14 plain biomes, 17 optional `#forge:`/`#c:`/`#byg:` entries the game drops |
| `tags/worldgen/structure` | 1 | **1** | its own structure |
| `data/minecraft/tags/worldgen/structure/eye_of_ender_located.json` | 1 | **1** | a vanilla **tag** addition a content mod may hold: ender eyes locate ours too |
| `data/minecraft/advancement/story/follow_ender_eye.json` | 1 | **0** | vanilla data, which a content mod may not hold → `content/outside/` |
| `lang` | 3 | **3** | `en_us`, `ru_ru`, `uk_ua` |
| icons | 4 | 4 | `icon.png` becomes the mod icon; logo/catalogue images carried inert |
| classes / mixins | 32 / 2 | **0 / 0** | data tier: recorded as gaps, not shipped |

No block, item, entity or tag id in the 97 templates, 10 loot tables or 24
worldgen JSONs is unknown to 26.3 (`tools/verify_content.py` resolves every one).

## The one hand patch

`patches/structure_set_stronghold.json` + `tools/apply_patches.py` (idempotent;
the carry deletes `content/carry` on a re-run, so the patch is re-applied after
every carry). Provenance and the Java it replaces: `patches/SOURCES.md`.

- `data/betterstrongholds/worldgen/structure_set/stronghold.json`: placement
  `betterstrongholds:stronghold` (a Java `StructurePlacementType`) →
  `minecraft:random_spread` with
  `"horizon:ring_sections": {"distance_to_first_ring": 80, "thickness": 96}`.
  Salt 596441294, spacing 85 and separation 50 are unchanged. Without this the
  game refuses the set (`worldgen_types.unsupported: {"betterstrongholds:stronghold": 1}`
  in the raw carry report) and **no stronghold ever starts** — not even one
  found by `/locate`.
- `horizon-mod.toml` rewritten for the port (`version = "0.1.0"`, the licence
  comment, the authors).

## Upstream defects fixed

**None found.** The candidates were checked and each is a design choice or a
limit of the target, not a broken behaviour, so none was "fixed":

- the biome tag names `minecraft:savanna` twice and 17 optional mod tags — the
  game drops unknown entries one by one and keeps the rest, exactly as NeoForge
  does (measured: the structure starts from `#minecraft:is_*` tags);
- the vanilla advancement override names `betterstrongholds:stronghold` next to
  `minecraft:stronghold`, which is still the right list for the vanilla
  advancement the port does not ship;
- the processor lists name Java processors — the carry drops them with a count
  instead of carrying a list the game would refuse whole (recorded as a gap,
  not a defect of the mod).

## Slice boundary

**Carried (the whole data half):** one structure, `betterstrongholds:stronghold`
(a `yungsapi:yung_jigsaw`, start pool `betterstrongholds:starts`, anchor
`betterstrongholds:stronghold_anchor`, size 15), its structure set, 12 template
pools (94 elements) and the 97 templates behind them — the families
`starts/junction_lg`, `hall_doorways` (7), `hallways` (5), `portal_rooms` (1),
`rooms` (16), `stairs` (5), `statues` (9), `terminators` (27),
`treasure/{corner,wall,portal}` (24) and `walls` (2) — plus 10 chest loot
tables, 9 processor lists (vanilla rules only) and the lang files.

**Biomes it attaches to:** `#betterstrongholds:has_structure/better_stronghold`
→ 6 `#minecraft:` biome tags (`is_mountain`, `is_badlands`, `is_hill`, `is_taiga`,
`is_jungle`, `is_forest`), 14 plain biomes (`stony_shore`, `mushroom_fields`,
`ice_spikes`, `desert`, `savanna`, `snowy_plains`, `plains`, `sunflower_plains`,
`swamp`, `savanna_plateau`, `windswept_savanna`, `dripstone_caves`, `lush_caves`)
and 17 optional `#forge:`/`#c:`/`#byg:` entries the game drops. The structure
also joins `#minecraft:eye_of_ender_located`.

**Needs code, therefore a gap:** vanilla-stronghold suppression, the `/locate
structure stronghold` override, and five Java processors (banner colours,
dressed armour stands and item frames, the armed redstone trap). Support legs,
ore and rare-block randomisation are carried as game-side data keys
(`horizon:yung_pillar` since 0.2.1, `horizon:pick` since 0.2.2). Everything else
the structure needs is data and is carried.

**Version rewrites:** no id was renamed — the only rewrites are 1.21.1 → 26.3
shapes (`{"Name","Properties"}` → `{"id","properties"}` in 9 files, loot
`conditions` → `condition` / `functions` → `modifier` / typed `uniform` in all
10 tables) and the one placement. Every block and item id in the templates and
loot tables already exists in 26.3.

## Gaps and deviations

1. **Vanilla strongholds are not suppressed** (the mod's
   `DisableVanillaStrongholdsMixin`). Needs a `horizon:disables`-style key on a
   placement or a structure-type filter; it is not data the pin accepts.
2. **`/locate structure stronghold` still finds vanilla strongholds** (the
   mixin's override) and ender eyes point at the `eye_of_ender_located` tag,
   which now contains both types.
3. **Five of the eight Java processors are still dropped** (25 uses): banners
   keep the templates' `gray_wall_banner`, armour stands are undressed, item
   frames empty and the redstone trap is not armed. The eighth,
   **`leg_processor` (8 uses), is carried as `horizon:yung_pillar` since 0.2.1**,
   and **`ore_processor` + `rare_block_processor` (4 uses) are carried as
   `horizon:pick` since 0.2.2** (both 2026-11-25 slices below): the leg
   placeholders are rewritten and the stone-brick column runs down through
   air/fluids, but the Java rafters have no game key (documented deviation in
   `patches/SOURCES.md`).
4. **`max_y: 60` and `enhanced_terrain_adaptation` are not run** (kernel 24/24,
   bury top and bottom): the structure is not buried by the mod's own kernel.
5. **The vanilla `follow_ender_eye` advancement override is not carried** — a
   content mod cannot hold `data/minecraft/advancement/`.
6. **The config screen, the `/betterstrongholds` config and the processor
   chance tables are code** and have no data counterpart here.

## Content-format check (2026-11-18)

Publishing-format pass over the same carry: no behaviour change, no Rust, no hooks. The manifest
(`content/carry/horizon-mod.toml`, written by `tools/apply_patches.py`) is bumped to
`version = "0.2.0"` and the patch script now writes that version; every other field and comment is
unchanged. The licence texts stay inside the package (`data/betterstrongholds/licence/`).

- **Carry re-checked against `YungsBetterStrongholds-1.21.1-NeoForge-5.1.3.jar`:**
  `python3 tools/verify_content.py` → **PASS** (`_shared/evidence/betterstrongholds/carry-check.log`;
  the check's manifest line now expects 0.2.0). Carried **136** jar files: **111 byte-identical**,
  **25 deliberately converted** — 10 loot tables to the 26.3 shape, 9 processor lists (the 41 Java
  processor uses dropped, the vanilla `minecraft:rule` processors kept), 3 template pools (26.3
  element shape; 94 elements), 2 tags (biome and structure) and the structure set (the Java placement
  → `minecraft:random_spread` + `horizon:ring_sections`). The reasons are in the tables above; 1 jar
  entry is deliberately not carried (the vanilla `follow_ender_eye` advancement, kept in
  `content/outside/`).
- **Package rebuilt** with the campaign tool (`cargo horizon-mod build` in `content/carry`) twice: the
  builds are byte-identical (SHA-256 `af46f864…4022`), and the delivered
  `content/betterstrongholds.hmod` is **271,035 B**, SHA-256
  `af46f8648342f25380cfe0739a819e15f8a768dc31e3e1c5c7b02797fc214022`, **139 entries**.
- **Gates:** `cargo horizon-mod check content/betterstrongholds.hmod` → `betterstrongholds 0.2.0
  (mod, API 0.2, both)` … `no code: content only, nothing to run`, exit 0. `cargo horizon-mod fits …
  --build nightly` answers *"… is a content mod, with no code to check against a build; `fits`
  doesn't apply."* and exits **2** — the tool's "not applicable" status for a content-only package,
  not a failure.
- **Licence unchanged: LGPL-3.0-only, rank 1 (copyleft)** — read from the jar's
  `META-INF/neoforge.mods.toml` (`license = "LGPLv3"`) and its LGPLv3 text; publishable under the
  same licence with the complete corresponding source, and no separate asset licence.

### In-game leg — Nightly `0b14f8a` + launcher 0.2.78 (2026-11-18)

Run on the plain client the launcher exports at the SDK pin
(`~/.cache/horizon-e2e/0b14f8a/control/horizon-client`), with the port's own
`tools/e2e.sh` in a build-slot lease, scratch under `~/.cache/horizon-e2e/`:

- **Default: PASS + `EXIT:0`** (`_shared/evidence/betterstrongholds-e2e/e2e-launcher.log`):
  `PASS: betterstrongholds:stronghold locates from its carried structure set (the patched ring placement) and places; its chiseled bricks, brick walls, stairs and slabs are in the world at their own positions, a chest rolls a carried loot table, no worldgen warning is logged, and with the content removed the id is refused while a vanilla igloo still places`, `EXIT:0`.
- **Control (no `--dev-mod`, `CONTROL_FAIL=1`): fails as required**
  (`…-control.log`): `place betterstrongholds:stronghold -> There is no
  structure with type "betterstrongholds:stronghold"` → `FAIL: control: without
  --dev-mod betterstrongholds:stronghold is unknown (…)` → `EXIT:1`.
- **`tools/e2e.sh` changes for this engine** (no assertion removed): scratch and
  sockets honour `E2E_TMP`; the chest check selects a chest whose `LootTable` is
  a carried one and opens it with `ctl interact` (at `0b14f8a` loot is unpacked
  when a player opens the chest, not at placement — `ctl container` alone reads
  an empty block entity); leg B's vanilla igloo now places inside the leg's
  force-loaded square, because the spawn chunks are not loaded while the player
  stands at the site (the engine answers *"That position is not loaded"*);
  `CONTROL_FAIL=1` was added for the control leg.

## Verification

Skills: superpowers/using-superpowers,brainstorming,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (read before judging the carry toolchain; the port changes no Rust)

Pin `1d63e0a5…` / horizon-mixins `5a64af93…`; tooling built from the pin through
`ports/tools/build-slot.sh` with `CARGO_INCREMENTAL=0`. Evidence:
[`../_shared/evidence/betterstrongholds/`](../_shared/evidence/betterstrongholds/).

| Check | Evidence |
|---|---|
| `horizon-port-pack check <jar> content` | **Partly. 10 loot tables, 120 worldgen files port** (exit 0); `check-cli.txt`, `check.json` |
| `tools/apply_patches.py` | placement → `minecraft:random_spread` + `horizon:ring_sections`; manifest rewritten |
| `tools/verify_content.py` | **PASS**: every count matches the jar, 97 templates byte-identical, one placement with the jar's salt/spacing/separation and the ring fields, 94 pool elements all resolving, no Java processor left, every palette block and every loot item a 26.3 id, tags and the vanilla tag addition, the vanilla advancement in `outside/`, licence texts inside, the carry report's 41 dropped processor uses and its two `rules_lost` fields; `verify-content.txt` |
| `cargo-horizon-mod build` (pin) | **`content/betterstrongholds.hmod`, 271,035 B, SHA-256 `05baeea599599845ef9ad11e3edb49c9e6e9d691e406fd0e3f12192e0ba4e8ed`, 139 entries**; two clean rebuilds byte-identical; `hmod-info.txt` |
| `cargo-horizon-mod check` | `betterstrongholds 0.1.0 (mod, API 0.2, both)` … **`no code: content only, nothing to run`**, unsigned (exit 0); `hmod-check.txt` |
| `tools/e2e.sh` (default, shared `1d63e0a5` game) | **PASS, `EXIT:0`**; `e2e-default.log` |
| `SELFTEST=1 tools/e2e.sh` | **FAIL at the deliberately false assertion, `EXIT:1`**; `e2e-selftest.log` |

### In game (shared unmodded game `_shared/bin/horizon-1d63e0a5`, offscreen, creative, Overworld, seed 20261105)

- **Leg A — the `.hmod` alone** (`--dev-mod content/betterstrongholds.hmod`):
  `content from 1 mod(s)`; `locate structure betterstrongholds:stronghold` →
  *The nearest betterstrongholds:stronghold is at [-880, ~, 1856] (2053 blocks
  away)* — which only starts because the patched ring placement is data the game
  runs; an unknown id → *Could not find a structure of type ...*.
- **Placement** at the fixed chunk 1024/1024 (nothing of ours within 64 blocks
  before: `chiseled_stone_bricks=0 yellow_stained_glass=0`):
  `place structure betterstrongholds:stronghold 1024 100 1024` → *Generated
  structure "betterstrongholds:stronghold"*. The start chunk's column
  (16×16×128, read back from the client) then holds
  `stone_bricks 939, chiseled_stone_bricks 14, stone_brick_wall 216,
  stone_brick_stairs 274, stone_brick_slab 196` (0 before), and
  `ctl block` at three of those positions reads the same block ids back.
- **Loot**: a chest the jigsaw grew beyond the start piece at `1060 -31 1022`
  holds 6–15 stacks (`ctl container`) — the carried
  `betterstrongholds:chests/*` tables roll.
- **Leg B — no content mod** at all: `locate` → *Could not find*, `place` →
  *There is no structure with type "betterstrongholds:stronghold"*, the same
  column holds 0 chiseled bricks, and `place structure minecraft:igloo` still
  prints *Generated structure* — so the refusal is about our content, not the
  command.
- `SELFTEST=1` runs leg A and then asserts the placed stronghold has 0 chiseled
  bricks: *FAIL: SELFTEST run: the false assertion (0 chiseled bricks) failed
  the run, as required*, `EXIT:1` — the read-back is not vacuous.

### Harness facts this slice learned (the next worldgen port needs them)

1. **A structure placed in a chunk the client has not received is overwritten
   by the chunk data that arrives later.** `/place structure` writes on the
   server; the client only shows them if it already had the chunk. The symptom
   is 0 blocks in a client read while `/fill … replace` (server-side) counts
   hundreds. The e2e stands in the air above the site, and after placing it
   teleports 32 chunks away and back (`resync`) so the client re-requests the
   chunk — that is what makes the read-back deterministic.
2. **`/forceload` of 225 chunks makes the integrated server generate for longer
   than the control socket's 10 s**, and the reply is "the integrated server
   stopped or did not answer within 10 s". 49 chunks is safe; a retry after
   `wait 60` handles the first one.
3. **`ctl blocks` refuses more than 32,768 blocks per request**; a whole
   16×16×128 chunk column is exactly the ceiling, and its `.counts` is the
   cheapest census of what a structure wrote.
4. **`ctl find-block` is capped at radius 64 and is centred on the player's
   eye**, so it cannot see a structure buried 70 blocks below the surface; the
   chunk column (fact 3) or standing inside the structure is the way to read one.
5. **`ctl` exits non-zero when the reply carries `.error`**, so `set -e` scripts
   must use `|| true` (or pipe through `jq`, whose status decides) wherever a
   refusal is an expected outcome.

## Slice 2026-11-25 — `horizon:yung_pillar` for `leg_processor` (8 uses)

**Gate first, then code.** The key exists in the pin's game source:
`crates/horizon-world/src/worldgen/structure/processor.rs` decodes
`"horizon:yung_pillar"` (`YungPillar`, `pillars.rs`), and its `YungRandomizer`
reads exactly the three fields the mapping uses (`target_block`,
`target_block_output`, `pillar_states`; each entry `probability` is a share of
`[0,1)` and the rest takes `defaultBlockState`). Two shipped ports already carry
the same key (`betterwitchhuts`, `betterjungletemples`). The jar's eight entries
are bare `{"processor_type": "betterstrongholds:leg_processor"}` — no JSON
fields — so the parameters come from `LegProcessor.java` at `137ecd25`: yellow
glass -> the stone-brick selector (mossy .3 / cracked .2 / infested .05 / stone
bricks default) and a column; orange glass -> cyan terracotta and the same
column. `patches/leg_processor_yung_pillar.json` holds the two mappings;
`tools/apply_patches.py` inserts them before the vanilla `minecraft:rule`, where
the Java processor sat (idempotent: a second run prints `kept …`).

TDD red, verbatim (`_shared/evidence/betterstrongholds/yung-pillar-red.log`):

```
FAIL: main.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: armoury.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: grand_library.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: library_md.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: mess.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: portal_room.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: prison_lg.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: terminators.json: 0 horizon:yung_pillar entries, expected 2 (jar leg_processor=True)
FAIL: processor lists: 0 yung_pillar mappings for 8 leg_processor uses (expected 16)
```

After the patch, `tools/verify_content.py` is green (`yung-pillar-green.log`):
`ok: jar: leg_processor appears in 8 processor lists`, `ok: processor lists: 16
horizon:yung_pillar mappings (yellow -> weathered stone bricks, orange -> cyan
terracotta; both with the stone-brick column), every block a 26.3 id`.

**Red in-game leg, against the previous 0.2.0 package**
(`_shared/evidence/betterstrongholds-e2e/e2e-yung-red.log`), same site/seed and
the same parsed block census as the green run:

```
after: yellow_stained_glass=11 orange_stained_glass=3  cyan_terracotta=38 weathered_bricks=774
FAIL: leg A: 11 yellow leg placeholders survived the processor
EXIT:1
```

**Green in-game leg, 0.2.1 package** (`…/e2e-yung-green.log`):

```
after: yellow_stained_glass=0 orange_stained_glass=0  cyan_terracotta=41 weathered_bricks=783
A: both leg placeholders were rewritten by the carried yung_pillar mappings
PASS: … (default PASS line) …
EXIT:0
```

The cyan/weathered figures are printed as context only (those blocks are in the
templates too); the fail-capable assertion is that neither glass placeholder
survives, which the red leg proves can fail. The `SELFTEST=1` leg inverts it
("yellow glass IS present") and fails as required. The unmodded control
(`CONTROL_FAIL=1`) refuses the structure id and fails as required.
`python3 ports/tools/check-e2e-logs.py betterstrongholds-e2e --strict`:
`logs=6 ok=6 missing-exit=0 bad-exit=0`.

**Environment note:** the brief's prepared root
`/home/adlf/Desktop/horizon/.local/horizon-client/26.3` is currently missing
`block-tags.json`, so the game exits 3 with *"block-tags.json: No such file or
directory … Prepare resources with the launcher"* before opening the control
socket. The e2e was therefore run with the script's supported `RES=` override
pointing at the complete 26.3 prepared root in the launcher cache
(`~/.cache/horizon-e2e/root/data/horizon-launcher/versions/nightly-2026-11-20-0a875da/.local/horizon-client/26.3`)
— the same root the other worldgen ports used that hour. No shared file was
modified and no 1.21.1 asset was used.

**Package:** 0.2.1, `content/betterstrongholds.hmod`, **272,456 B**, SHA-256
`dc05c9da9b4fdabb7405be82ba21ace355cc3897a6dcb630b8424353647c714c`, **139
entries**; `cargo horizon-mod check` exit 0 on that sha
(`_shared/evidence/betterstrongholds/check.log`), `fits --build nightly`
answers *"… is a content mod … `fits` doesn't apply"*, exit 2
(`fits.log`) — the honest content-only marker. `verify-sdk-package.py
betterstrongholds` → **1/1**. A content-only package has no `src/`, so the
tool skips `sdk-test.log`, clippy and unit-test rows; there is nothing to
regenerate. Publishing is held for the orchestrator (LGPL-3.0-or-later, rank 1;
Update of our own entry, no registry/PR calls from this slice).

### Coverage table (this slice)

| Family | Result | Proof / reason |
|---|---|---|
| leg processor (8 uses) | **tested** | green red-green pair: glass placeholders `11/3` -> `0/0` in the start chunk census (default PASS, control `EXIT:1`, `SELFTEST=1` `EXIT:1`) |
| structure + ring placement, 12 pools, 97 templates | **tested** | default leg: `/locate`, `/place`, read-back of bricks/walls/stairs/slabs, `e2e-yung-green.log` |
| 10 chest loot tables | **tested** | `ctl interact` on a carried-table chest -> 12 stacks, `e2e-yung-green.log` |
| biome/structure tags, eye-of-ender tag | **tested** | static `verify_content.py` + the structure starting and locating |
| ruin/weathering rule processors | **tested** | the 9 vanilla `minecraft:rule` processors stay; weathering counted (774/783 bricks) in the same census |
| banner / armour-stand / item-frame / redstone processors (25 uses) | **not ported** | no game-side key for their Java behaviour at this pin; placeholders remain (next-slice candidates below) |
| ore + rare-block processors (4 uses) | **tested** | carried as `horizon:pick` in 0.2.2 (see the ore/rare slice below) |
| vanilla-stronghold suppression | **blocked(horizon:disables)** | symbol absent from `start.rs` at this pin (grep evidence in FINDINGS.md); explicitly out of scope |
| `max_y`, `enhanced_terrain_adaptation` | **not ported** | game doesn't run those two YUNG fields at this pin; re-check at the next pin |

## Slice 2026-11-25 — ore and rare-block randomisation to `horizon:pick` (4 uses)

**Gate first, then code.** The pin's game source
(`ports/_shared/pins/horizon-1d63e0a/crates/horizon-world/src/worldgen/structure/processor.rs:374-495,826`)
decodes `horizon:pick`: `block`, `picks` (`below` + `state`/`states`), `default`,
`redraw`, `keep_properties`; it takes the first pick whose cumulative `below`
is past one `settings.getRandom(pos).nextFloat()`. That is YUNG's
`BlockStateRandomizer.get()` in `YUNGs-API/1.21.1`
(`currBottom <= target < currBottom + probability`, one `nextFloat`, else the
default). Sibling YUNG ports (`betterdeserttemples`, `betterjungletemples`,
`betterwitchhuts`) already carry the same key. The gate passed; no stop.

**Shares read from the artefact source**, not from the brief: upstream
`https://github.com/YUNG-GANG/YUNGs-Better-Strongholds` at `137ecd25`,
`Common/src/main/java/.../world/OreChances.java` (`BlockStateRandomizer(COAL_ORE)`:
coal .2, iron .2, gold .2, lapis .15, redstone .15, emerald .05, diamond .05,
default coal) and `RareBlockChances.java` (`IRON_BLOCK`: iron .3, quartz .3,
gold .3, diamond .1, default iron). `OreProcessor.java` targets
`Blocks.NETHER_GOLD_ORE`; `RareBlockProcessor.java` targets
`Blocks.PURPUR_BLOCK` — the jar's own 5.1.3 class constant pool confirms
`PURPUR_BLOCK`. Cumulative `below` bounds are .2/.4/.6/.75/.9/.95/1.0 and
.3/.6/.9/1.0. The four uses in the jar are `main.json` + `rooms/armoury.json`
(ore) and `main.json` + `rooms/grand_library.json` (rare). The patch
`patches/ore_rare_pick.json` holds the two mappings; `tools/apply_patches.py`
inserts them before the vanilla `minecraft:rule`, where the Java processors sat
(idempotent: a second run prints `kept …`).

**Static red, verbatim** (`_shared/evidence/betterstrongholds/ore-pick-red.log`,
0.2.1 carry, new `check_ore_rare()` test):

```
FAIL: processor lists: 0 horizon:pick mappings for minecraft:nether_gold_ore, expected 2
FAIL: processor lists: 0 horizon:pick mappings for minecraft:purpur_block, expected 2
FAIL: 2 check(s) failed
```

**Static green** (`ore-pick-green.log`, 0.2.2 carry):
`ok: jar: ore_processor appears in 2 processor lists`,
`ok: jar: rare_block_processor appears in 2 processor lists`,
`ok: processor lists: 2 horizon:pick mappings for minecraft:nether_gold_ore (…from the Java shares), every block a 26.3 id`,
`ok: … for minecraft:purpur_block (…), every block a 26.3 id`, `PASS`.

**In-game red, verbatim** (`_shared/evidence/betterstrongholds-e2e/e2e-ore-red.log`,
0.2.1 package, `SKIP_VERIFY=1` so the new static test did not mask the leg):

```
after: nether_gold_ore=0 purpur_block=0  ores=116 rare_blocks=0  coal_ore=34 iron_ore=60 gold_ore=0  quartz_block=0 gold_block=0
A: both ore/rare placeholders were rewritten by the carried horizon:pick mappings
EXIT:0
```

**In-game green, 0.2.2 package** (`…/e2e-ore-green.log`, full static gate on):
the same census `nether_gold_ore=0 purpur_block=0 ores=116`, default `PASS`,
`EXIT:0`; control without `--dev-mod` (`…/e2e-ore-control.log`)
`FAIL: control: without --dev-mod betterstrongholds:stronghold is unknown …`,
`EXIT:1`; `SELFTEST=1` (`…/e2e-ore-selftest.log`) inverts the nether-gold
assertion first (`SELFTEST: nether_gold_ore=0; this run asserts >= 1`) and ends
`EXIT:1`, so the new assertion is exercised rather than short-circuited by the
older chiseled-brick inversion.
`python3 ports/tools/check-e2e-logs.py betterstrongholds-e2e --strict`:
`logs=20 ok=20 missing-exit=0 bad-exit=0`.

**Honest harness note (why the in-game census is corroborating, not the
fail-capable proof).** The brief's `nether_gold_ore=12` / `gold_block=1` are the
*template palette* counts: the 97 NBT templates hold 12 `nether_gold_ore`
(12 treasure-corner/wall pieces) and 1 `purpur_block` (`grand_library`) —
there is no `gold_block` placeholder in the Java rare processor. Those pieces
are not grown into the fixed `/place` site's read region at this pin. Probes
measured 0 occurrences in the start-chunk column, a 4×4-chunk census, a
3×3 `find-block` grid around the placed structure and the naturally located
stronghold (`…/e2e-ore-{probe,grid,natural-probe*}.log`); the natural
stronghold once showed `purpur_block=2`, but the located site varies between
runs, so it is not a deterministic assertion. The fail-capable proof of this
slice is therefore the static red→green (0 → 4 exact mappings, watched failing
and passing) plus the `SELFTEST=1` inversion; the in-game 0/0 census and the
control `EXIT:1` prove the 0.2.2 package still places the structure and that it
is the package's. This limitation is recorded as an evidence gap, not hidden.

**Package:** 0.2.2, `content/betterstrongholds.hmod`, **272,830 B**, SHA-256
`a652f6d6483fd683850e124a586807f5d0f5f546df748d7c5637616d8494ae0c`, **139 entries**;
`cargo horizon-mod check` exit 0 on that sha (`check.log`), `fits --build nightly`
answers *"… is a content mod … `fits` doesn't apply"*, exit 2 (`fits.log`) — the
honest content-only marker. `verify-sdk-package.py betterstrongholds` → **1/1**.
A content-only package has no `src/`, so there is no `sdk-test.log` to regenerate.
Publishing is held for the orchestrator (LGPL-3.0-only, rank 1; Update of our own
entry; no registry/PR calls from this slice).

### Coverage table (this slice)

| Family | Result | Proof / reason |
|---|---|---|
| ore processor (2 uses) | **tested** | static red→green: 0 → 2 `horizon:pick` for `nether_gold_ore` with the Java cumulative shares; 26.3 ids; structure still places in game |
| rare-block processor (2 uses) | **tested** | static red→green: 0 → 2 `horizon:pick` for `purpur_block`; in-game census `purpur_block=0` (0.2.1 and 0.2.2), documented evidence gap above |
| leg processor (8 uses), structure + ring placement, pools, templates, loot | **tested** | unchanged in 0.2.2; green leg `e2e-ore-green.log` (relocated, read-back, chest roll) |
| banner / armour-stand / item-frame / redstone processors (25 uses) | **not ported** | no game-side key for their Java behaviour at this pin; placeholders remain |
| vanilla-stronghold suppression | **blocked(horizon:disables)** | symbol absent from `start.rs` at this pin (FINDINGS.md) |
| `max_y`, `enhanced_terrain_adaptation` | **not ported** | game does not run these two YUNG fields at this pin |

## How to re-run (a slice needs this)

The two tool binaries are built from the pin into the port's own target, so they
are disposable; any re-run rebuilds them first:

```sh
ports/tools/build-slot.sh run --job bs-carry --port ports/betterstrongholds --step build -- \
    bash -c 'set -e; T=$PWD/ports/betterstrongholds/target/carry-tool; \
             cd ports/_shared/pins/horizon-1d63e0a; \
             CARGO_INCREMENTAL=0 CARGO_TARGET_DIR=$T cargo build --locked \
                 -p horizon-port-pack -p cargo-horizon-mod'          # BUILD_LOCAL=1: see notes
PP=ports/betterstrongholds/target/carry-tool/debug/horizon-port-pack
$PP check ports/_shared/licence-cache/betterstrongholds-5.1.3.jar ports/betterstrongholds/content
python3 ports/betterstrongholds/tools/apply_patches.py               # the placement patch
( cd ports/betterstrongholds/content/carry &&
  ../../target/carry-tool/debug/cargo-horizon-mod build )            # content/betterstrongholds.hmod
eval "$(ports/tools/shared-bin.sh env)"
ports/betterstrongholds/tools/e2e.sh                                 # PASS, EXIT:0
SELFTEST=1 ports/betterstrongholds/tools/e2e.sh                      # FAIL, EXIT:1
```

The compile step must run with `BUILD_LOCAL=1`: the runner forwards a `build`
step to the second machine, whose compiler output is not pulled back (the
binaries stayed there and only the fingerprints came home).

## Artifacts

- `content/betterstrongholds.hmod` — the delivered content mod, **0.2.2,
  272,830 B**, SHA-256
  `a652f6d6483fd683850e124a586807f5d0f5f546df748d7c5637616d8494ae0c`,
  **139 entries** (rebuilt 2026-11-25 with the two `horizon:pick` mappings;
  earlier versions: 0.2.0 `af46f864…4022`, 0.2.1 `dc05c9da…714c`).
- `content/carry/` — the carried folder content mod (`horizon-mod.toml`,
  `assets/`, `data/` incl. the licence texts).
- `content/outside/` — the vanilla advancement the carry refused, kept for a
  re-run.
- `content/check.json`, `content/carry-report.json` — the carry's verdict and
  per-file report.
- `patches/structure_set_stronghold.json`, `patches/SOURCES.md`,
  `tools/apply_patches.py` — the one hand rewrite and its provenance.
- `tools/verify_content.py`, `tools/nbt.py` — the jar-vs-carry check and its
  minimal NBT reader.
- `tools/e2e.sh` — the two in-game legs and `SELFTEST=1`.
- `compatibility.json` — pin, `game.rs` hash, jar hashes.
- `FINDINGS.md` — the jar inventory and upstream behaviour read before the carry.
- [`../_shared/evidence/betterstrongholds/`](../_shared/evidence/betterstrongholds/)
  — `check-cli.txt`, `check.json`, `carry-report.json`, `verify-content.txt`,
  `hmod-info.txt`, `hmod-check.txt`, `e2e-default.log`, `e2e-selftest.log`.

## Next slices (for the orchestrator)

0. **DONE (0.2.1, 2026-11-25):** `horizon:yung_pillar` for `leg_processor` (8
   uses) — gate passed, 16 mappings, red/green/control/SELFTEST legs green.
1. **DONE (0.2.2, 2026-11-25): ore and rare-block randomisation -> `horizon:pick` (4 uses).** Gap line:
   *"ore and rare-block placeholders stay as the templates saved them"* in
   the gap item 3 above. Fits the `data` tier because both Java classes are pure
   `BlockStateRandomizer` tables with no world writes outside the block:
   `OreChances` (default `coal_ore`; coal .2, iron .2, gold .2, lapis .15,
   redstone .15, emerald .05, diamond .05) and `RareBlockChances` (iron .3,
   quartz .3, gold .3, diamond .1, default iron) at `137ecd25`. The game's
   `horizon:pick` takes cumulative `below` bounds and a `default`, exactly those
   shares (the shape other YUNG ports already carry). Concrete in-game
   assertion: after `/place structure betterstrongholds:stronghold 1024 100
   1024` on seed 20261105, read the same 16x16x128 start-chunk census with
   `ctl blocks` and require `nether_gold_ore=0` and `gold_block=0` (the red
   package has `nether_gold_ore=12`, `gold_block=1`), with `coal_ore`/`iron_ore`
   and `quartz_block`/`gold_block` present; control without `--dev-mod` refuses
   the id (`EXIT:1`) and `SELFTEST=1` inverts the placeholder assertion.
2. **`horizon:disables`** for the vanilla stronghold suppression: a game-side
   key (doc `docs/modpacks.md:729` names it; `start.rs` does not read it at this
   pin), then one line in this port's structure JSON. **Out of scope until the
   key is measured present**; re-check only at a pin delta.
3. **The remaining Java processors** (banner colours, dressed armour stands,
   item frames, the armed trap) need a game-side equivalent each, or they stay
   gaps. The pillar's rafters also stay a deviation until a rafter key exists.
4. Re-check at the next pin: `yungsapi:yung_jigsaw max_y` and
   `enhanced_terrain_adaptation` are the two fields the game does not run yet.

## Slice 2026-11-25 (round 3) — gate: `horizon:disables` → `blocked(horizon:disables)`

**Gate first; nothing was built, packed or versioned.** The next unaddressed
item in `## Next slices` is item 2, vanilla-stronghold suppression, which gap
item 1 names as `horizon:disables`. This brief is that re-check. Measured at the
pin's staged game source
(`ports/_shared/build-slots/slot-1/stage/original/8244e1579a4f7498ce71/`,
Minecraft 26.3 / pin `0a875da`), verbatim:

```
$ grep -rn '"horizon:disables"' <pin>/crates/ | wc -l
0
$ grep -n 'horizon:disables' <pin>/docs/modpacks.md
729:    `horizon:ring_sections` for Better Strongholds' rings. `horizon:disables` on a YUNG
$ sed -n '508,535p' <pin>/crates/horizon-world/src/worldgen/structure/start.rs
    ... p.get("exclusion_zone"), p.get("horizon:min_distance_from_world_origin"),
        p.get("horizon:exclusion_zone"), p.get("horizon:ring_sections"),
        p.get("horizon:avoid_biomes")        # no structure-type disable / filter
$ grep -oiE '"[^"]*disable[^"]*"' ports/_shared/sdk/0a875da/surface.json | sort -u
    (no structure-disable hook; `horizon:add_to` only appends to a set/pool/list)
$ grep -n 'refuses_content_outside_its_fence' <pin>/crates/horizon-mods/src/content.rs
2092:    fn refuses_content_outside_its_fence() {
2106:            &[("data/minecraft/recipe/stone.json", b"{}")],
```

The key is **named only in the docs**; no decoder reads it, no SDK hook can
suppress a structure type, and the content fence refuses vanilla data files, so
overriding `minecraft:worldgen/structure_set/strongholds.json` is not available
either. **Result: `blocked(horizon:disables)`** — a complete stop, as the brief
defines. No version bump, no repack, no build/game lease, hence no red/green/
control/SELFTEST leg from this slice. The delivered package remains 0.2.2,
**272,830 B**, sha256 `a652f6d6483fd683850e124a586807f5d0f5f546df748d7c5637616d8494ae0c`,
139 entries; `verify-sdk-package.py betterstrongholds` → **1/1** on that sha.

Also gated for the orchestrator: `## Next slices` item 3 (the remaining Java
processors — banner colours, dressed armour stands, item frames, the armed
trap) has no decoder key either. The pin's complete processor decode set is
`{bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap,
edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick,
piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar,
waterlog, waterlog_in_world_water, yung_pillar, y_value}` — no banner,
armour-stand, item-frame or redstone processor; `horizon:edit` is a static
block-entity NBT modifier on a `minecraft:rule` processor, not an entity
processor, so it cannot dress a stand or fill a frame. Item 4 is different:
`horizon:enhanced_terrain_adaptation` **is** decoded at this pin
(`crates/horizon-world/src/worldgen/structure/enhanced_terrain.rs`,
`start.rs:435`, `jigsaw.rs:169`), so it is the next workable family.

**Inherited evidence gap (not caused by this gate):** `check-e2e-logs.py
betterstrongholds-e2e --strict` → `logs=19 ok=18 missing-exit=1 bad-exit=0`,
exit 1. `e2e-ore-selftest.stdout.log` is 0 bytes: the 0.2.2 ore/rare-pick slice
has no recorded `SELFTEST` `EXIT:1`. The other 18 logs, including its default
`EXIT:0` and control `EXIT:1`, are green. No evidence was fabricated or
repaired; this needs a fresh inverted leg before that version is published.

Skills: superpowers/using-superpowers,brainstorming,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (read before judging the pin's game-side Rust; this port changes no Rust)

## Slice 2026-12-16 - recut at `7ec3f5b` + `horizon:enhanced_terrain_adaptation`

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before judging the pin's kernel arithmetic; the port ships no Rust source)

Changelog 0.2.3: recut at Horizon 7ec3f5b; the mod's enhanced terrain adaptation is carried as horizon:enhanced_terrain_adaptation (kernel 24/24, bury/bury, YUNG's rigid junctions and inflated start box) so the stronghold buries the terrain around its pieces; the mod's max_y stays blocked(no-yung-max-y-key).

**Scoped goal** from this file's `## Next slices` row 4 (verbatim): *"Re-check at the next pin: `yungsapi:yung_jigsaw max_y` and `enhanced_terrain_adaptation` are the two fields the game does not run yet."* Re-gated at pin **`7ec3f5b46c2cd06bff377e8080bffef3e7edff19`**: `horizon:enhanced_terrain_adaptation` is decoded (`start.rs:494-497`, `jigsaw.rs:171-174`, `enhanced_terrain.rs:42-87`; shape in `docs/modding/src/how-to/content-mods.md:1196-1207`), while `max_y` has no decoder key in the `yung_jigsaw` path (`grep '"max_y"' jigsaw.rs` = 0; `start.rs`'s only `max_y` is the world-bounds `StructureContext` method) - `blocked(no-yung-max-y-key)` for that part only. The `horizon:disables` and remaining-processor rows were re-gated blocked in the round-3 section above and stay so.

**Recut** (identity fields only; carried content bytes otherwise unchanged): the root `horizon-mod.toml` was 0.2.0 with no `[native]` pin (comment `1d63e0a`), the shipped `content/carry/horizon-mod.toml` 0.2.2 (comment `0a875da`), `compatibility.json` `1d63e0a5`/`5a64af93`. All are retired pins, so the recut flips them to `7ec3f5b46c…` + `e59da9094f0c…`: the shipped manifest and `compatibility.json` (with the `game.rs` sha256 `d6c30f33…9f00` re-measured at the pin), and the root manifest with a **port-record-only** `[native]` section that is not shipped (precedent: `repurposed_structures`, `underground_villages`). `tools/e2e.sh`'s shared-pair default `horizon-11cd443` → `horizon-7ec3f5b` (a retired-pin default cannot run); its `RES` default is untouched because the hosted workflow passes `RES` and the box's prepared root is the incomplete one the 2026-11-25 environment note recorded. `repin-port.sh` refuses a content-only port by design (exit 65), so the flips are by hand.

**The mapping** (`patches/enhanced_terrain_adaptation.json`, applied by `tools/apply_patches.py` item 5): the jar's `enhanced_terrain_adaptation` (`yungsapi:custom`, `kernel_size` 24, `kernel_distance` 24, `bury`/`bury`) becomes the game's `horizon:enhanced_terrain_adaptation`, plus `rigid_junctions: true` and `inflate: true`. Those two are not in the JSON: YUNG's API adds every nearby piece's junctions (`EnhancedBeardifierHelper.java`) and inflates the start box by the kernel radius (`YungJigsawStructure.adjustBoundingBox`), and the pin models exactly those behaviours with the two flags (`enhanced_terrain.rs:124-142`). The pin applies YUNG's own 0.8/0.4 density factors (`horizon-core/src/density/beardifier.rs:474-480`), the same arithmetic as `EnhancedTerrainAdaptation.computeDensityFactor`.

**Static TDD** - red watched on the 0.2.2 carry (`repin-7ec3f5b/` evidence):

```
FAIL: structure: the raw yungsapi enhanced_terrain_adaptation is still there (inert: the game reads horizon:enhanced_terrain_adaptation)
FAIL: structure: 0 horizon:enhanced_terrain_adaptation entries, expected 1 (jar enhanced_terrain_adaptation=True)
FAIL: 2 check(s) failed
```

Green after the patch (`tools/verify_content.py`): `ok: structure: horizon:enhanced_terrain_adaptation carries the jar's kernel (24/24, bury/bury) with YUNG's rigid junctions + inflated box`, then `PASS: the carried data matches the jar and every reference resolves`.

**In-game TDD.** The kernel is a density function applied while a chunk is **generated**, so the fixed-site `/place` leg cannot show it (it writes pieces after terrain); the leg relocates the natural stronghold from a fixed position (deterministic seed 20261105), stands at it and censuses a 32x32x128 box with `ctl blocks` (4 x 32,768-block slabs; note `ctl blocks` counts **non-air** blocks only, so the metric is the solid total, and bury can only raise it). Measured: **red 0.2.2 = 116,269** non-air, **green 0.2.3 = 117,105** (+836 from the kernel), floor `MIN_NONAIR=116270`. Default leg: `PASS`, `EXIT:0`. Inverted `SELFTEST=1`: `SELFTEST: natural census non-air=117105; this run asserts <= 116269` -> `FAIL: SELFTEST run: the false terrain assertion (natural non-air <= MIN_NONAIR-1) failed the run, as required` -> `EXIT:1`. The no-content leg B still refuses the id and places a vanilla igloo.

**Hosted (Tier G primary, manual content-only template fallback because `gh-slice.sh prepare` refuses a port with no root `Cargo.toml`):** `gh-slice.sh route --kind full` -> `ROUTE_BACKEND=github` (`circle token invalid/suspended -> GH`). Final run **49776424427** @ `2dff76d` on `test/github-actions-betterstrongholds`, conclusion success: patches check `EXIT:0`; package build x2 byte-identical (the step asserts equality, `EXIT:0` both); `betterstrongholds 0.2.3 (mod, API 0.2, both) 272846 bytes, SHA-256 2b7e73c4…6246, no code: content only` `CHECK_EXIT:0`; `FITS_EXIT:2` (content-only, not applicable); e2e default `PASS` + `EXIT:0`; SELFTEST `FAIL` + `EXIT:1`. Earlier attempts kept in the run history: 49770299530 (pin-breakage: at 7ec3f5b an unknown structure answers *"There is no structure with type …"*, not *"Could not find …"*), 49771193420 (`ctl blocks` counts non-air only - the air census was vacuous), 49772893007 (red measurement 116,269), 49774486165 (SELFTEST lacked the bound and failed on a type error, not the inverted assertion).

**Package:** 0.2.3, `content/betterstrongholds.hmod`, **272,846 B**, SHA-256 `2b7e73c4537af5db3fead0122d8b3dcb81ec95c2ba9e1768b53adb072c706246`, **139 entries**, version-inside `0.2.3`; two local `cargo horizon-mod build` runs byte-identical, and the hosted check quotes the same sha.

### Coverage table (this slice)

| Family | Result | Proof / reason |
|---|---|---|
| enhanced terrain adaptation (structure-level) | **tested** | static red->green (0 -> the jar's 24/24 bury/bury + YUNG flags); natural-generation census red 116,269 -> green 117,105 non-air, `SELFTEST` inverted `EXIT:1` |
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads a structure `max_y` in the jigsaw/start path at 7ec3f5b |
| pool-element `enhanced_terrain_adaptation`/`condition`/`modifiers` | **not ported** | the jar carries none of them in its pools (0 hits); no element `condition`/`modifiers` key exists at this pin |
| all earlier families (placement, processors, loot, tags) | **tested** | unchanged in this slice; the hosted default leg re-ran them green |

## Next slice (proposal)

Family: **re-gate only** - both remaining `yung_jigsaw` fields: `max_y` (gap line: *"the jar's `max_y: 60` is a `yung_jigsaw` field the pin has no decoder key for"*, coverage row `blocked(no-yung-max-y-key)`) and the remaining Java processors (`blocked(no-processor-key)`). Fits the `data` tier only if a pin delta adds the keys; at 7ec3f5b neither exists, so the next action is a re-gate at the next pin, not a build. Concrete in-game assertion if `max_y` ever lands: census the natural stronghold's start column and assert no piece exists above y 60 (the field's meaning) with the same `ctl blocks` read and a `SELFTEST` inversion. Publishing 0.2.1-0.2.3 (held versions) is the orchestrator's action.

## Slice 2026-12-16 (round 2) - `banner_processor` -> `horizon:pick` (9 uses)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (read before judging the pin's pick decode; the port ships no Rust source)

Changelog 0.2.4: the mod's decorative banners are carried: BannerProcessor.java's three banners (block state + pattern layers) become one horizon:pick per processor list, so stronghold rooms get the mod's magenta/black/purple banners instead of gray placeholders.

**Scoped goal at gate.** The notes tail `## Next slice` said *"re-gate only - both remaining `yung_jigsaw` fields: `max_y` ... and the remaining Java processors (`blocked(no-processor-key)`)"*. Re-gated at `7ec3f5b`: `max_y` still has no decoder key (`grep -rn '"max_y"' crates/horizon-world/src/worldgen/structure/jigsaw.rs` = 0; `start.rs`'s only `max_y` is the world-bound `StructureContext` method) - `blocked(no-yung-max-y-key)`; `horizon:disables` is still read nowhere (`grep -rn '"horizon:disables"' crates/` = 0). Of the six remaining Java processor families, `banner_processor` is expressible: the pin's `horizon:pick` outcome is `{states, nbt, lists}` (`processor.rs:396-406`) and `apply` replaces the block entity NBT (`processor.rs:509`), exactly the state+layers BannerProcessor writes. The others stay unexpressible: armor stand/item frame need an entity processor (none in the decode set), redstone writes the block below (world write), ruin turns template blocks to air where the world is air (expressible as a rule, but it would gut the in-air `/place` harness - needs a buried leg), end_portal_frame sets `eye` with a chance while keeping `facing` (keep_properties copies the placeholder's `eye` back; no chance-based property key). Recorded in `patches/SOURCES.md`.

**Upstream read at the exact release commit.** BannerProcessor.java fetched through the GitHub API at `137ecd25` (the release branch commit, still resolvable even though the shallow branch fetch no longer reaches it) and byte-identical to the branch tip.

**Static TDD.** Red watched on the 0.2.3 carry, verbatim (`_shared/evidence/betterstrongholds/banner-red.log`):

```
FAIL: main.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: armoury.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: grand_library.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: library_md.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: mess.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: portal_room.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: prison_lg.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: statues.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: terminators.json: 0 gray_wall_banner horizon:pick entries, expected 1 (jar banner_processor=True)
FAIL: processor lists: 0 gray_wall_banner horizon:pick mappings for 9 banner_processor uses (expected 9)
```

Green after `tools/apply_patches.py` (`banner-green.log`): `ok: jar: banner_processor appears in 9 processor lists (every list)`, `ok: processor lists: 9 gray_wall_banner horizon:pick mappings (3 banners each: state + pattern layers from the Java), every id a 26.3 id`, `ok: templates: 87 gray wall banners, 10 decorated (the Java leaves those; the pick cannot tell - recorded deviation)`, `PASS`.

**In-game TDD (hosted).** The census is a 32x32x192 box at the fixed site (six 32x32x32 slabs, the world height a placed structure can occupy; the /place origin is not the command's y), counting every banner block id. Red against the 0.2.3 package (run 49848814020, `SKIP_VERIFY=1` so the static red did not mask the leg; no SELFTEST in the red dispatch):

```
after: gray_wall_banner=10 magenta_wall_banner=0 black_wall_banner=0 purple_wall_banner=0 (before: colored=0)
FAIL: leg A: 10 gray banner placeholders survived the processor
EXIT:1
```

Green run 49851559697 (full workflow: ladder + default e2e + inverted SELFTEST; `CHECK_EXIT:0`, package build x2 `EXIT:0`, `FITS_EXIT:2`):

```
after: gray_wall_banner=0 magenta_wall_banner=4 black_wall_banner=2 purple_wall_banner=4 (before: colored=0)
A: every gray banner placeholder became a coloured banner with its pattern layers
SELFTEST: gray_wall_banner=0; this run asserts >= 1
FAIL: SELFTEST run: the false banner assertion (gray banner survived) failed the run, as required
EXIT:1
```

The default leg's full `PASS` line is the harness's, `EXIT:0`; the SELFTEST inversion is exercised first, as the ore slice's was. Logs mirrored as `_shared/evidence/betterstrongholds-e2e/e2e-hosted-run-49851559697-{default,selftest}.log` (red: `…-49848814020-red.log`).

**Package:** 0.2.4, `content/betterstrongholds.hmod`, **275,100 B**, SHA-256 `b0d57784ff45fbd14934ff49e4fb09a8c016443b2a8cb1f55f3251261fb89a49`, **139 entries**, version-inside `0.2.4`; two local `cargo horizon-mod build` runs byte-identical and the hosted ladder asserts the same x2 equality. `cargo horizon-mod check` exit 0 on that sha; `fits --build nightly` exit 2 (content-only, not applicable).

### Coverage table (this slice)

| Family | Result | Proof / reason |
|---|---|---|
| banner processor (9 uses, every list) | **tested** | static red->green (0 -> 9 picks with the Java's 3 banners and layers); in-game census gray 10 -> 0, coloured 0 -> the mod's banners, hosted default PASS + SELFTEST inverted EXIT:1 |
| 10 decorated gray banners | **deviation** | the Java leaves a banner whose pattern list is not empty; the game's pick matches the block only, so they are recoloured - guarded by verify_content, recorded in patches/SOURCES.md |
| armor stand (2) / item frame (2) processors | **not ported** | entity processors: the pin decodes none (entities are not BlockInfo) |
| redstone processor (8 uses) | **not ported** | writes the block below a redstone wire; no processor writes outside its own position |
| ruin processor (7 uses) | **not ported (harness)** | expressible as a rule (location air -> air) but it would gut the in-air /place harness; needs a buried-placement leg |
| end_portal_frame processor (1 use) | **not ported** | chance on one property while keeping another: keep_properties copies the placeholder's eye back, no chance-based property key |
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | re-gated at 7ec3f5b: no decoder key |
| vanilla stronghold suppression | **blocked(horizon:disables)** | re-gated at 7ec3f5b: the key is read nowhere |
| all earlier families | **tested** | unchanged; the hosted default leg re-ran them green |

## Next slice (2026-12-16 round 2 proposal)

Family: **re-gate only** (both remaining rows are pin-gated): `max_y` (`blocked(no-yung-max-y-key)`) and the remaining processor families (`blocked(no-processor-key)` for armor stand/item frame/redstone/end_portal_frame; ruin is harness-blocked until a buried-placement leg exists). Fits the `data` tier only if a pin delta adds the keys. Concrete in-game assertion if `max_y` ever lands: census the natural stronghold's start column and assert no piece exists above y 60 with a SELFTEST inversion; if an entity processor ever lands, dress an armour stand and assert its equipment through `ctl entities`. Publishing the held versions (0.2.1-0.2.4) stays the orchestrator's action.

## Slice 2026-12-18 - re-gate only: `max_y` and the remaining processors stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg in this slice: evidence-only pin re-gate, both remaining families blocked and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - no CI dispatch for an evidence-only re-gate with no product change; route at the gate ROUTE_BACKEND=groundbox, GH saturated at 34 active jobs); single backend: no other backend tried

Changelog: none - no product change; the delivered package stays 0.2.4 (275,100 B, SHA-256 `b0d57784…b89a49`), which the registry `main` entry already carries.

**Scoped goal** from this file's `## Next slice` (verbatim): *"Family: **re-gate only** (both remaining rows are pin-gated): `max_y` (`blocked(no-yung-max-y-key)`) and the remaining processor families (`blocked(no-processor-key)` for armor stand/item frame/redstone/end_portal_frame; ruin is harness-blocked until a buried-placement leg exists)."* Re-gated at pin `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`.

**Gate first.** `licence-gate.py betterstrongholds` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0. `dispatch-gate.py betterstrongholds` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0. Registry main head `mods/betterstrongholds.toml` (blob `2248992c921a3200c752d2acca60897184280c34`, 4,892 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions `0.2.4` (sha `b0d57784…`), `0.2.3`, `0.2.0`; `gh pr list --state open --search betterstrongholds` -> `[]`. Jar `ports/_shared/licence-cache/betterstrongholds-5.1.3.jar`, SHA-256 `a9cab2fc…7b58`, 232 files; processor census re-derived from it: redstone 8, ruin 7, itemframe 2, armorstand 2, end_portal_frame 1 still Java (banner 9, leg 8, ore 2, rare 2 already carried).

**Re-gate evidence** (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate.log`):

```
$ grep -c '"max_y"' <pin>/crates/horizon-world/src/worldgen/structure/jigsaw.rs
0
$ grep -c '"max_y"' <pin>/crates/horizon-world/src/worldgen/structure/start.rs
0
$ grep -rn '"horizon:disables"' <pin>/crates/ | wc -l
0
$ grep -c armor_stand processor.rs = 0
$ grep -c item_frame processor.rs = 0
$ grep -c redstone processor.rs = 0
$ grep -c end_portal_frame processor.rs = 0
```

The only `max_y` reads in the structure tree are `piece_limited.rs` (its own `y_allowance`), `processor/pillars.rs` (a pillar's y range) and `start_checks.rs` (terrain height range); `jigsaw.rs` and `start.rs` are the two files that decode `yungsapi:yung_jigsaw`, and neither reads it. The processor decode set is unchanged from the 0.2.4 gate: 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) plus vanilla's own types, with the module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs` - no entity processor, and `keep_properties` still copies the placeholder's properties back over the picked state (`processor.rs:1272-1279`).

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic (the pillar family writes a placeholder column, not a fixed block below a kept wire) |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another; `keep_properties` copies the placeholder's `eye` back |
| `ruin_processor` (7) | **blocked(harness)** | expressible as a rule, but it would gut the in-air `/place` harness; needs a buried-placement leg |
| vanilla stronghold suppression | **blocked(horizon:disables)** | still read nowhere |

No version bump, no repack and no hosted dispatch: nothing changed, so there is no red/green pair to produce and the delivered package keeps its 0.2.4 bytes. Every earlier coverage row stands.

## Next slice (2026-12-18 proposal)

Family: **`ruin_processor` with a buried-placement harness** (or another re-gate at the next pin if the harness is not wanted): the one remaining family that is expressible in the pin's data model (a `minecraft:rule` on `location_predicate` air -> air) but cannot be proven at the in-air `/place` site. Concrete in-game assertion: place the stronghold at a site buried in stone, census the pieces' volume, and assert the ruin-processed template blocks that intersect world air are air while the same census on the unprocessed 0.2.4 package keeps them, with a `SELFTEST=1` inversion.

## Slice 2026-12-18 (round 2) - `ruin_processor` -> `minecraft:rule` + buried-placement harness (0.2.5)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before judging the pin's rule decode; the port ships no Rust source)

Visual: screenshots read-open 1 frame(s), sha256 1bebfd777a5b73dc65a2723e8a2b4f644ae038b90e6d9bca87a808e6c4c5ec24, verdict recorded, PNGs deleted

CI: backend=groundbox (ROUTE_DECISION backend=groundbox kind=full runner_label=groundbox-2vcpu-ubuntu-2404); single backend: no other backend tried

Changelog 0.2.5: the mod's ruin processor is carried: RuinProcessor.java's "keep the world's air" becomes one `minecraft:rule` (location air -> air) per processor list that had it (7), first in the list as the Java was; the harness buries its site and proves the rule in a carved air shaft (0.2.4 keeps 1,198 template blocks there, 0.2.5 leaves 0).

**Scoped goal** from this file's `## Next slice` (verbatim): *"Family: **`ruin_processor` with a buried-placement harness** ... the one remaining family that is expressible in the pin's data model (a `minecraft:rule` on `location_predicate` air -> air) but cannot be proven at the in-air `/place` site."* Pin `7ec3f5b46c2cd06bff377e8080bffef3e7edff19` + mixins `e59da9094f0c2fdda6c627fe9eff22dec6a906f0`.

**Gate first.** `licence-gate.py betterstrongholds` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0. `dispatch-gate.py betterstrongholds` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0. Registry `main` head `mods/betterstrongholds.toml` blob `2248992c921a3200c752d2acca60897184280c34`, 4,892 B: versions `0.2.4` (sha `b0d57784…`), `0.2.3`, `0.2.0`; `gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> `[]`. Next unused version: **0.2.5**. Jar census re-derived: `ruin_processor` in 7 lists (`main`, `rooms/{armoury,grand_library,library_md,mess,prison_lg}`, `terminators`), index 0 of each (the other 2 lists, `statues` and `rooms/portal_room`, have none).

**The mapping and the pin surface.** `RuinProcessor.java` at `137ecd25` (`YUNGs-Better-Strongholds`, branch 1.21.1) returns `Blocks.AIR` for a template block whose world block is air (`worldGenRegion.getChunk(pos).getBlockState(pos).isAir()`), unless it is in `safe_blocks` (the jar's JSON is bare: empty). The pin decodes exactly that as a vanilla rule (`processor.rs:795-813`: `input_predicate`, `location_predicate`, `position_predicate`, `output_state`; `rule_test.rs:149-194` has `minecraft:always_true` and `minecraft:block_match`). `patches/ruin_rule.json` is `{input always_true, location block_match air, output air}`; `tools/apply_patches.py` item 7 inserts it at index 0 (idempotent: `kept …`). **Deviation:** the Java processor runs only during world generation (`levelReader instanceof WorldGenRegion`) and honours `enableStructureRuin`; the data rule has no such guard and also applies to `/place` - which is why the harness needs a buried site (below).

**Static TDD.** Red watched on the 0.2.4 carry (`_shared/evidence/betterstrongholds/ruin-red.log`), verbatim (7 list lines + the total):

```
FAIL: main.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: armoury.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: grand_library.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: library_md.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: mess.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: prison_lg.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: terminators.json: 0 ruin rule(s), expected 1 (jar ruin_processor=True)
FAIL: processor lists: 0 ruin rules for 7 ruin_processor uses (expected 7)
```

Green after the patch (`ruin-green.log`): `ok: jar: ruin_processor appears in 7 processor lists`, `ok: processor lists: 7 ruin rules (world air -> air, first in the list, from the Java)`, `PASS: the carried data matches the jar and every reference resolves`. `apply_patches.py --check` exit 0.

**In-game TDD - the buried-placement harness.** The ruin rule removes any template block whose world position is world air, so the in-air `/place` site can no longer prove the other processors (banners, ore, leg placeholders would be ruined before their picks). `tools/e2e.sh` now buries the 32x32x192 census box in stone (`/fill`, 6 x 32,768 blocks) before the placement, so the main leg's processors run on stone as before, and adds a **ruin leg** at a fresh site: a 15x15x69 shaft (y -40..28) is carved to air at the start anchor's x/z and the structure is placed once in it; the shaft census is the assertion.

Why that shaft: `/place structure <id> x y z` does **not** use the command's y for a jigsaw - `start.rs:1385-1397` samples the structure's `start_height` (`uniform absolute -30..11` here) from a chunk-seeded random and starts at `[chunk.x*16, height, chunk.z*16]`. The start template spans `(h-8)..(h+15)`, so the shaft covers the whole range for any h with a margin. (First attempt, run 50203204736: a 15x15x15 pocket at y 93..107 - the command's y - was **vacuous**, 0 blocks in both packages; that run is kept in history and its harness fact is the one above.)

Red against the 0.2.4 package (run **50205748992**, the new carry on the branch but `HMOD` overridden to the delivered 0.2.4 package, `RUN_SELFTEST` false):

```
shaft: minecraft:chiseled_stone_bricks=1 minecraft:cracked_stone_bricks=134 minecraft:cyan_terracotta=124 minecraft:infested_stone_bricks=30 minecraft:iron_bars=7 minecraft:lantern=4 minecraft:mossy_stone_bricks=224 minecraft:polished_andesite_slab=4 minecraft:polished_andesite_stairs=4 minecraft:stone_brick_slab=76 minecraft:stone_brick_stairs=112 minecraft:stone_brick_wall=14 minecraft:stone_bricks=392 minecraft:water=48 minecraft:white_stained_glass_pane=24 (non-air=1198)
FAIL: leg A: 1198 template block(s) survived in the carved air shaft (the ruin rule did not turn them to air)
EXIT:1
```

Green run **50208300594** (`test/github-actions-betterstrongholds` @ `744c690`, full workflow: ladder + default e2e + inverted SELFTEST): `shaft:  (non-air=0)`, default `PASS` + `EXIT:0`; the SELFTEST inversion is exercised **first**: `SELFTEST: ruin shaft non-air=0; this run asserts >= 1` -> `FAIL: SELFTEST run: the false ruin assertion (template blocks survived in the air shaft) failed the run, as required` -> `EXIT:1`. The 1,198 -> 0 pair is the fail-capable differential: the same shaft, the same harness, only the package's ruin rule differs.

**Visual.** One frame captured in the green run's default leg and read-open by the agent: the opened Chest screen at `1060, -31, 1022` (the position and carried table are in the chat line) holding 4 item stacks - it corroborates the parsed chest-loot assertion; no other visual claim. sha256 `1bebfd77…5ec24`, PNG deleted locally after the verdict.

**Package:** 0.2.5, `content/betterstrongholds.hmod`, **275,259 B**, SHA-256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, version-inside `0.2.5`; the hosted ladder built it **twice, byte-identical** (`BUILD1_SHA256 = BUILD2_SHA256`, `BUILD_CMP=identical`), `CHECK_EXIT:0`, `FITS_EXIT:2` (content-only, not applicable), `SDK_PIN=7ec3f5b46c…`; `gh-slice.sh mirror` verified and deployed it. `verify-sdk-package.py betterstrongholds` -> 1/1.

### Coverage table (this slice)

| Family | Result | Proof / reason |
|---|---|---|
| ruin processor (7 uses: main, 5 rooms, terminators) | **tested** | static red->green (0 -> 7 rules with the Java's semantics, first in each list); in-game shaft census red 1,198 -> green 0, SELFTEST inverted EXIT:1 |
| all earlier families (placement, other processors, loot, tags) | **tested** | unchanged; the green run's default leg re-ran them PASS in the buried site |
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | unchanged re-gate at 7ec3f5b |
| armor stand (2) / item frame (2) / redstone (8) / end_portal_frame (1) processors | **blocked(no-processor-key)** | unchanged re-gate at 7ec3f5b |
| vanilla stronghold suppression | **blocked(horizon:disables)** | unchanged |

## Slice 2026-12-18 (round 3) - finish-only adoption: 0.2.5 re-verified, no change

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the recorded rule/pick decoders; the port ships no Rust source)

Visual: headless (no new in-game leg this round: finish-only adoption of the completed ruin slice - its single frame was already viewed and the PNG deleted; a fresh capture is unavailable without re-running the hosted build, which would redo verified work), no frames, no visual claim

CI: backend=none (no pipeline dispatched this round: finish-only adoption, nothing changed to build or run; the slice's backend evidence is its green hosted run 50208300594, ROUTE_DECISION backend=groundbox kind=full runner_label=groundbox-2vcpu-ubuntu-2404); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`); open PR #2835 carries it, so 0.2.5 is used and 0.2.6 is the next unused version if a later slice changes bytes.

**Gate re-run today** (this dispatch repeats the round-2 brief; nothing below was redone):

- `licence-gate.py betterstrongholds` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py betterstrongholds` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` head `mods/betterstrongholds.toml` blob `2248992c921a3200c752d2acca60897184280c34`, 4,892 B; its newest version is 0.2.4 - 0.2.5 is not on main yet.
- `gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> **PR #2835** `Update betterstrongholds 0.2.5` (`submit/betterstrongholds-0.2.5`); its body quotes the delivered sha256 `e3e53ad3…3214e` and the release asset. Never publish or open a PR from a slice.
- Delivered package present at gate (the brief's "no built package at gate" line is stale): `content/betterstrongholds.hmod`, 275,259 B, sha256 `e3e53ad3…3214e`, version-inside 0.2.5; `verify-sdk-package.py` proves it is the hosted run's artifact.
- `tools/apply_patches.py --check` exit 0 (all patches kept, the 7 ruin rules still first in their lists).

**Upstream re-read this round:** `RuinProcessor.java` at `137ecd25` (GitHub API, exact release commit) is the whole class: air where the world is air, `safe_blocks` empty, guarded by `enableStructureRuin` and `WorldGenRegion`. No weathering exists in it, so the 0.2.5 rule is complete and the pre-carry guess in `FINDINGS.md` ("weathers stone: mossy/cracked/infested shares") is superseded by this reading - not a gap.

**Recorded proof (unchanged, quoted with their logs):** red run 50205748992 `shaft: … (non-air=1198)` -> `FAIL: leg A: 1198 template block(s) survived in the carved air shaft` -> `EXIT:1`; green run 50208300594 `shaft:  (non-air=0)`, default `PASS` + `EXIT:0`, inverted `SELFTEST: ruin shaft non-air=0; this run asserts >= 1` -> `FAIL: SELFTEST run: the false ruin assertion …` -> `EXIT:1`; ladder `EXIT:0` x2 (`BUILD_CMP=identical`), `CHECK_EXIT:0`, `FITS_EXIT:2`.

**Final gates, re-run today, all exit 0:** `check-slice.py betterstrongholds --strict` (`checked=1 problems=0`); `check-e2e-logs.py betterstrongholds betterstrongholds-e2e --strict` (`logs=28 ok=28 missing-exit=0 bad-exit=0`); `check-skills.py --notes ports/betterstrongholds --strict`; `check-skills.py --vision` and `--ci` on this file and the slice report; `verify-sdk-package.py betterstrongholds` (`1/1`, hosted sha == deployed).

No version bump, no repack, no hosted dispatch and no in-game leg: re-running the red/green pair would redo verified work. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 - re-gate only at `7ec3f5b`: `max_y`, the remaining processors and `horizon:disables` stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, both remaining families blocked and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change; the delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` now carries (PR #2835 merged 2026-12-20T10:58Z).

**Scoped goal** (the dispatch's Next-slice instruction, verbatim): *"Family: **re-gate only at the next pin** - the remaining rows are pin-gated: `max_y` (`blocked(no-yung-max-y-key)`), `armorstand`/`itemframe`/`redstone`/`end_portal_frame` processors (`blocked(no-processor-key)`) and vanilla-stronghold suppression (`blocked(horizon:disables)`). Exact gap lines: the `## Gaps and deviations` items 1-3 and the coverage rows above. Fits the `data` tier only if a pin delta adds a decoder key, so the next action is the re-gate when the campaign re-pins, not a build."*

**Gate first.** `licence-gate.py betterstrongholds` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0. `dispatch-gate.py betterstrongholds` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0. Registry `main` `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B: it carries 0.2.5, because **PR #2835 `Update betterstrongholds 0.2.5` is MERGED (2026-12-20T10:58Z)** - the brief said "open", the API says merged, and no open PR remains (`gh pr list --state open --search betterstrongholds` -> 0). Delivered package `content/betterstrongholds.hmod`, **275,259 B**, SHA-256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept). The harness was inspected before any edit: `tools/e2e.sh` already launches `--offscreen` and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg, so the owner's 2026-12-19 ruling needs no harness change.

**Re-gate evidence** (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21.log`), pin checkout HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`:

```
$ grep -c '"max_y"' <pin>/crates/horizon-world/src/worldgen/structure/jigsaw.rs
0
$ grep -c '"max_y"' <pin>/crates/horizon-world/src/worldgen/structure/start.rs
0
$ grep -rn '"horizon:disables"' <pin>/crates/ | wc -l
0
$ grep -c armor_stand processor.rs = 0   (same: item_frame, redstone, end_portal_frame, banner)
```

The only `max_y` reads in the structure tree are `piece_limited.rs` (its own `y_allowance`), `processor/pillars.rs` (a pillar's y range) and `start_checks.rs` (a terrain height range); `jigsaw.rs`/`start.rs` are the two files that decode `yungsapi:yung_jigsaw` (grep `yung_jigsaw`: 1 and 3) and neither reads it. The processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity processor and no fixed-block write below a placeholder. The jar census was re-derived from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, itemframe 2, redstone 8, end_portal_frame 1 uses still have no game key (ruin 7, banner 9, leg 8, ore 2, rare 2 are already carried).

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | it writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another; `keep_properties` copies the placeholder's `eye` back |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4) | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2; unchanged, every earlier coverage row stands |
| enhanced terrain adaptation | **tested** | carried as `horizon:enhanced_terrain_adaptation` since 0.2.3; unchanged |

**No version bump.** The pin is the same `7ec3f5b`, so no decoder key was added and nothing changed: an evidence-only blocked result keeps the delivered version and records the evidence. No hosted dispatch and no in-game leg - there is no new product byte to build, and re-running the red/green pair would redo verified work. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r2) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the section above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the section above (the pin has not moved, so the re-gate repeats by design). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 **MERGED** 2026-12-20T10:58:09Z; no open PR.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, manifests 0.2.5; `tools/apply_patches.py --check` exit 0.
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r2.log`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (no entity, redstone or banner processor); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare 2 already carried).
- Harness re-inspected: `tools/e2e.sh` already launches `--offscreen` and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r3) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the two sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the two sections above (the pin has not moved, so the re-gate repeats by design). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r3.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r4) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the three sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the three sections above (the pin has not moved, so the re-gate repeats by design; r3 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5, 0.2.4, 0.2.3, 0.2.0; PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r4.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r5) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the four sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the four sections above (the pin has not moved, so the re-gate repeats by design; r4 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r5.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r6) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the five sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the five sections above (the pin has not moved, so the re-gate repeats by design; r5 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r6.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r7) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the six sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the six sections above (the pin has not moved, so the re-gate repeats by design; r6 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r7.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r8) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the seven sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the seven sections above (the pin has not moved, so the re-gate repeats by design; r7 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r8.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r9) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the eight sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the eight sections above (the pin has not moved, so the re-gate repeats by design; r8 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r9.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method, never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r10) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the nine sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the nine sections above (the pin has not moved, so the re-gate repeats by design; r9 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r10.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method, never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r11) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the ten sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the ten sections above (the pin has not moved, so the re-gate repeats by design; r10 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r11.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r12) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the eleven sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the eleven sections above (the pin has not moved, so the re-gate repeats by design; r11 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r12.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r13) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twelve sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the twelve sections above (the pin has not moved, so the re-gate repeats by design; r12 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r13.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r14) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirteen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the thirteen sections above (the pin has not moved, so the re-gate repeats by design; r13 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r14.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r15) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the fourteen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the fourteen sections above (the pin has not moved, so the re-gate repeats by design; r14 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests, 139 entries); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r15.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r16) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the fifteen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the fifteen sections above (the pin has not moved, so the re-gate repeats by design; r15 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r16.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r17) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the sixteen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the sixteen sections above (the pin has not moved, so the re-gate repeats by design; r16 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests, 139 entries); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r17.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r18) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the seventeen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the seventeen sections above (the pin has not moved, so the re-gate repeats by design; r17 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r18.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r19) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the eighteen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the eighteen sections above (the pin has not moved, so the re-gate repeats by design; r18 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r19.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r20) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices,rust-review (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the nineteen sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the nineteen sections above (the pin has not moved, so the re-gate repeats by design; r19 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r20.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r21) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty sections above (the pin has not moved, so the re-gate repeats by design; r20 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r21.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r22) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-one sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-one sections above (the pin has not moved, so the re-gate repeats by design; r21 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r22.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r23) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-two sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-two sections above (the pin has not moved, so the re-gate repeats by design; r22 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r23.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r24) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-three sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-three sections above (the pin has not moved, so the re-gate repeats by design; r23 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r24.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r25) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-four sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-four sections above (the pin has not moved, so the re-gate repeats by design; r24 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B (139 entries), sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r25.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key; the jar's `"max_y": 60` sits at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r26) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-five sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-five sections above (the pin has not moved, so the re-gate repeats by design; r25 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B (139 entries), sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r26.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key; the jar's `"max_y": 60` sits at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 even for the bare string in `horizon-world/src/`, the 52 other `disables` hits are doc comments and unrelated code); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/banner` all 0 across `processor.rs` + `processor/`; the one `end_portal_frame` hit is the `minecraft:end_portal_frame` block id in `processor/pillars.rs:44`'s unbreakable list, not a key; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r27) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-six sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-six sections above (the pin has not moved, so the re-gate repeats by design; r26 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r27.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key; the jar's `"max_y": 60` sits at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 even for the bare string in `horizon-world/src/`); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/banner` all 0 across `processor.rs` + `processor/`; the one `end_portal_frame` hit is the `minecraft:end_portal_frame` block id in `processor/pillars.rs:44`'s unbreakable list, not a key; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r28) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-seven sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-seven sections above (the pin has not moved, so the re-gate repeats by design; r27 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; `kind = "mod"`, `name = "YUNG's Better Strongholds"`); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r28.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key; the jar's `"max_y": 60` sits at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 even for the bare string in `horizon-world/src/`); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/banner` all 0 across `processor.rs` + `processor/`; the one `end_portal_frame` hit is the `minecraft:end_portal_frame` block id in `processor/pillars.rs:44`'s unbreakable list, not a key; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r29) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-eight sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-eight sections above (the pin has not moved, so the re-gate repeats by design; r28 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`; `compatibility.json` names `7ec3f5b46c…` + mixins `e59da909…`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r29.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` in the structure tree is a `StructureContext`/`PlacementContext` world-bound method or `piece_limited.rs`'s own `y_allowance` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 even for the bare string in `horizon-world/src/`); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r30) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the twenty-nine sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the twenty-nine sections above (the pin has not moved, so the re-gate repeats by design; r29 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`; `compatibility.json` names `7ec3f5b46c…` + mixins `e59da909…`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r30.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` in the structure tree is a `StructureContext`/`PlacementContext` world-bound method or `piece_limited.rs`'s own `y_allowance` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r31) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirty sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the thirty sections above (the pin has not moved, so the re-gate repeats by design; r30 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`; `compatibility.json` names `7ec3f5b46c…` + mixins `e59da909…`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r31.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` in the structure tree is a `StructureContext`/`PlacementContext` world-bound method or `piece_limited.rs`'s own `y_allowance` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r32) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirty-one sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the thirty-one sections above (the pin has not moved, so the re-gate repeats by design; r31 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root, shipped and carry manifests all `version = "0.2.5"`; `compatibility.json` names `7ec3f5b46c…` + mixins `e59da909…`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r32.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` in the structure tree is a `StructureContext`/`PlacementContext` world-bound method, `piece_limited.rs`'s own `y_allowance`, `start_checks.rs`'s terrain check or a pillar's y range - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at `stronghold.json:18`, read back from the carry); `yung_jigsaw` is decoded in `start.rs` (lines 67, 391, 395) and `jigsaw.rs` (line 877) and neither reads it; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r33) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirty-two sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the thirty-two sections above (the pin has not moved, so the re-gate repeats by design; r32 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root, shipped and carry manifests all `version = "0.2.5"`; `compatibility.json` names `7ec3f5b46c…` + mixins `e59da909…`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r33.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` in the structure tree is a `StructureContext`/`PlacementContext` world-bound method, `piece_limited.rs`'s own `y_allowance`, `start_checks.rs`'s terrain check or a pillar's y range - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at `stronghold.json:18`, read back from the carry); `yung_jigsaw` is decoded in `start.rs` (lines 67, 391, 395) and named in `jigsaw.rs` (line 877) and neither reads it; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7, vanilla rule 9.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r34) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirty-three sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the thirty-three sections above (the pin has not moved, so the re-gate repeats by design; r33 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r34.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; vanilla rule 9 kept; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r35) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirty-four sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the thirty-four sections above (the pin has not moved, so the re-gate repeats by design; r34 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r35.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; vanilla rule 9 kept; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r36) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the thirty-five sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the thirty-five sections above (the pin has not moved, so the re-gate repeats by design; r35 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5, 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r36.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; vanilla rule 9 kept; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-21 (repeat dispatch, r37) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the seven sections above and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the seven sections above (the pin has not moved, so the re-gate repeats by design; r36 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-21-r37.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 in `jigsaw.rs` and `start.rs` (`yung_jigsaw` still decoded there: jigsaw.rs 1, start.rs 3); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor; jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github` with `ROUTE_RATIONALE=GH queued: ... backlog 42 >= 20; Cloudflare ineligible (platform boundary ...); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r38) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r37 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`, 139 entries); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r38.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key; `yung_jigsaw` is still decoded there: jigsaw.rs 1, start.rs 3); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github` with `ROUTE_RATIONALE=GH queued: GH queued backlog 32 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r39) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r38 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13…eb42`, 5,793 B (carries 0.2.5); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty).
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3…3214e`, version-inside `0.2.5`, 139 entries (root, shipped and carry manifests all `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept, the 7 ruin rules still first in their lists).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r39.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the JSON key; `yung_jigsaw` is still decoded there: jigsaw.rs 1, start.rs 3); `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`, `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged (armorstand 2, itemframe 2, redstone 8, end_portal_frame 1; ruin 7, banner 9, leg 8, ore 2, rare block 2 already carried; the jar is 232 files, sha256 `a9cab2fc…7b58`).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github` with `ROUTE_RATIONALE=GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50931565541 status=queued age=1821s (circuit cooldown 3566s remaining); GH queued backlog 20 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (sengi health: credits-exhausted (credits_left=0; reserve=10; no payment method/prepaid balance; owner-reported 2026-12-18; no Sengi project id for live billing probe)); Groundbox unavailable (groundbox health: quota-exhausted (free_minutes_left=0 < reserve 10 and wallet_micros=-693 < reserve 100000)); CircleCI token invalid/suspended`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r40) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r39 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`; `compatibility.json` names `7ec3f5b46c…` + mixins `e59da909…`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r40.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 quoted and 0 for the bare string); `yung_jigsaw` is still decoded there (jigsaw.rs 1 doc hit, start.rs 3: one doc and the code at 391/395), so the decoders exist and simply do not read the key; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity, redstone or banner processor (`armor_stand/item_frame/redstone/end_portal_frame/banner` all 0 in `processor.rs`; `keep_properties` still at lines 394, 481, 1272, 2091, 2098); jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, rationale `GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50937219159 status=queued age=1819s (circuit cooldown 6697s remaining); GH queued backlog 33 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r41) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r40 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r41.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at the carried `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 quoted and 0 for the bare string); `yung_jigsaw` is still decoded there (jigsaw.rs 1 hit, start.rs 3: one doc and the code at 391/395), so the decoders exist and simply do not read the key; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, rationale `GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50937152705 status=queued age=1821s (circuit cooldown 14324s remaining); GH queued backlog 35 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r42) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r41 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r42.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60` at the carried `stronghold.json:18`); `horizon:disables` 0 in the pin's crates (0 quoted and 0 for the bare string); `yung_jigsaw` is still decoded there (jigsaw.rs 1 hit, start.rs 3: one doc and the code at 391/395), so the decoders exist and simply do not read the key; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (lines 500-503), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, rationale `GH queued: GH queued backlog 38 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended` (`GH_HEALTH=ready core=88%`, `GH_ACTIVE_JOBS=14`, `GH_QUEUED_RUNS=38`). No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r43) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r42 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml`: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = https://github.com/AdLf0208/betterstrongholds`; versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0; PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, version-inside `0.2.5` (root and shipped manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r43.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60`); `horizon:disables` 0 in the pin's crates (quoted and bare); `yung_jigsaw` is still decoded there (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50940934548 status=queued age=1808s; GH queued backlog 40 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=10`, `GH_QUEUED_RUNS=40`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r44) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r43 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B (read back raw: `kind = "mod"`, `name = "YUNG's Better Strongholds"`; versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0); PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"`; `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r44.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60`); `horizon:disables` 0 in the pin's crates (quoted and bare); `yung_jigsaw` is still decoded there (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: GH queued backlog 46 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=10`, `GH_CORE_PCT=84`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r45) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r44 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B: `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 with sha256 `e3e53ad3…3214e` - the delivered bytes - then 0.2.4, 0.2.3, 0.2.0; PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z; no open PR (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"`; `tools/apply_patches.py --check` exit 0 (every carried patch kept: placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r45.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs` (every `max_y` there is the `StructureContext` world-bound method - `jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638` - never the `yungsapi:yung_jigsaw` JSON field the jar writes, `"max_y": 60`); `horizon:disables` 0 in the pin's crates (quoted and bare); `yung_jigsaw` is still decoded there (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: GH queued backlog 33 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=14`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r46) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r45 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B - byte-identical to the blob r45 read (which carries 0.2.5 with sha256 `e3e53ad3…3214e`, then 0.2.4, 0.2.3, 0.2.0); the version-list re-read this round hit GitHub's API rate limit (secondary limit, observation delay only), so it is the unchanged blob sha, not a new read, that proves nothing moved. PR #2835 `Update betterstrongholds 0.2.5` **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED"}`); no open PR (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root, carry and inside the package); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r46.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`); `horizon:disables` 0 in the pin's crates (quoted and bare), while the pin's `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded there (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: active 23 >= limit 20; GH queued backlog 24 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=23`, `GH_CORE_PCT=78`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r47) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r46 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml`: the fresh contents read this round hit GitHub's REST API rate limit (HTTP 403, `API rate limit exceeded for user ID 107615167`, request id `BCC2:207249:…`, 2026-12-22T02:05Z) - an observation delay, not a state change. The last recorded read (r46) is blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B carrying 0.2.5 (sha256 `e3e53ad3…3214e`, the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root, carry and inside the package; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r47.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: active 28 >= limit 20; GH queued backlog 20 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_CORE_PCT=98`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r48) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r47 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh this round through `raw.githubusercontent.com` (5,793 B, zero API quota, so the rate-limited REST path was not needed): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r48.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: active 32 >= limit 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_CORE_PCT=97`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r49) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r48 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (5,793 B, zero API quota): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r49.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: active 21 >= limit 20; GH unavailable: circuit-open: queue-stalled backend=github run=50946324618 status=queued age=1807s (circuit cooldown 861s remaining); GH queued backlog 33 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (sengi health: credits-exhausted (credits_left=0; reserve=10; no payment method/prepaid balance; owner-reported 2026-12-18; no Sengi project id for live billing probe)); Groundbox unavailable (groundbox health: quota-exhausted (free_minutes_left=0 < reserve 10 and wallet_micros=-693 < reserve 100000)); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=21`, `GH_CORE_PCT=95`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r50) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r49 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (5,793 B, zero API quota): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r50.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50945709917 status=queued age=1808s (circuit cooldown 3597s remaining); GH queued backlog 42 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (sengi health: credits-exhausted); Groundbox unavailable (groundbox health: quota-exhausted (free_minutes_left=0)); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=12`, `GH_CORE_PCT=90`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r51) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r50 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (5,793 B, zero API quota): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r51.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50945709917 status=queued age=1808s (circuit cooldown 3042s remaining); GH queued backlog 34 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (sengi health: credits-exhausted); Groundbox unavailable (groundbox health: quota-exhausted (free_minutes_left=0)); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=15`, `GH_CORE_PCT=86`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r52) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r51 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (5,793 B, zero API quota): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r52.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`; rationale `GH queued: GH unavailable: circuit-open: queue-stalled backend=github run=50945709917 status=queued age=1808s (circuit cooldown 2655s remaining); GH queued backlog 33 >= 20; Cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e); Sengi unavailable (credits-exhausted); Groundbox unavailable (quota-exhausted); CircleCI token invalid/suspended`; `GH_ACTIVE_JOBS=17`, `GH_CORE_PCT=84`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r53) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi, GH circuit-open; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r52 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (5,793 B, zero API quota): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`) and no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r53.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - `armor_stand`, `item_frame`, `redstone`, `end_portal_frame` and `banner` are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`; rationale `availability-aware least-utilization: github unavailable (circuit-open: queue-stalled run=50945709917 status=queued, cooldown ~2301s); sengi ready (2/8, connection-confirmed, quota-unverified); groundbox unavailable (quota-exhausted); circle unavailable (token invalid/suspended); cloudflare ineligible (platform boundary)`; `GH_ACTIVE_JOBS=14`, `GH_CORE_PCT=81`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r54) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi, GH circuit-open; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r53 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (zero API quota): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; the package interior too; 139 entries); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r54.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` is still decoded (jigsaw.rs 1 hit, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`; rationale availability-aware least-utilization: github unavailable (circuit-open: queue-stalled run 50946324618), sengi ready 7/8, groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_JOBS=13`, `GH_CORE_PCT=78`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r55) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi, GH circuit-open; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r54 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (zero API quota, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title` -> `{"mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty, exit 0), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r55.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`; rationale availability-aware least-utilization: github unavailable (circuit-open: queue-stalled run 50951212335, queued 1,808 s), sengi ready 5/8 (connection-confirmed; quota-unverified), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_JOBS=12`, `GH_CORE_PCT=74`, `GH_QUEUED_RUNS=35`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r56) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi, GH circuit-open; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r55 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests), 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r56.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`; rationale availability-aware least-utilization: github unavailable (circuit-open: queue-stalled run 50951212335, queued 1,808 s, cooldown 14,080 s remaining), sengi ready 6/8 (connection-confirmed; quota-unverified), groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`), circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_JOBS=13`, `GH_QUEUED_RUNS=35`, `SENGI_ACTIVE_JOBS=6`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r57) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi, GH circuit-open; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r56 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; version-inside `0.2.5`), 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r57.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`; rationale availability-aware least-utilization: github unavailable (circuit-open: queue-stalled run 50953922326, queued 1,809 s, cooldown 867 s remaining), sengi ready 6/8 (connection-confirmed; quota-unverified), groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`), circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_CORE_PCT=95`, `GH_ACTIVE_JOBS=15`, `GH_QUEUED_RUNS=30`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=2`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r58) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=github (GH queued fallback), github circuit-open, sengi at capacity 9/8; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r57 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` - unchanged): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests; version-inside `0.2.5`), 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r58.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`; rationale GH queued fallback: no eligible provider (github unavailable circuit-open: queue-stalled run 50953922326, queued 1,809 s, cooldown 567 s remaining; sengi at capacity active 9/8, queued 2; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); `GH_CORE_PCT=93`, `GH_ACTIVE_JOBS=14`, `GH_QUEUED_RUNS=31`, `SENGI_ACTIVE_JOBS=9`, `SENGI_QUEUED_RUNS=2`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r59) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=github (GH queued fallback), github queued backlog 31 >= 20 and sengi at capacity 9/8; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r58 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` - unchanged): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests), 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r59.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`; rationale GH queued: no eligible provider (github queued backlog 31 >= 20; sengi at capacity active 9/8, queued 0; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); `GH_CORE_PCT=91`, `GH_ACTIVE_JOBS=14`, `GH_QUEUED_RUNS=31`, `SENGI_ACTIVE_JOBS=9`, `SENGI_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r60) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=github (GH queued fallback), github queued backlog 28 >= 20 and sengi queued backlog 4 >= 4; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r59 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` - unchanged): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`, 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r60.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, the processor module files are `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, and `keep_properties` is still at lines 394, 481, 1272, 2091, 2098; jar census unchanged from the carried jar (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`; rationale GH queued: no eligible provider (github queued backlog 28 >= 20; sengi queued backlog 4 >= 4; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); `GH_CORE_PCT=88`, `GH_ACTIVE_JOBS=15`, `GH_QUEUED_RUNS=28`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=4`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r61) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled, sengi ready 7/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r60 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` - unchanged): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`, 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r61.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`; rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled; sengi ready 7/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); `GH_CORE_PCT=85`, `GH_ACTIVE_JOBS=16`, `GH_QUEUED_RUNS=29`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=1`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r62) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled, sengi ready 4/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r61 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` - unchanged): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`, 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r62.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`; rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled; sengi ready 4/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); `GH_CORE_PCT=82`, `GH_ACTIVE_JOBS=14`, `GH_QUEUED_RUNS=28`, `SENGI_ACTIVE_JOBS=4`, `SENGI_QUEUED_RUNS=3`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r63) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; route at the gate ROUTE_BACKEND=github (GH queued fallback), github circuit-open queue-stalled run 50959631003, sengi queued backlog 4 >= 4; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r62 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`, 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r63.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`; rationale GH queued: no eligible provider (github circuit-open queue-stalled run 50959631003, cooldown 14,233 s remaining; sengi queued backlog 4 >= 4; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); `GH_CORE_PCT=79`, `GH_ACTIVE_JOBS=15`, `GH_QUEUED_RUNS=29`, `SENGI_ACTIVE_JOBS=5`, `SENGI_QUEUED_RUNS=4`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r64) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; two route probes at the gate fluctuated: the first reported the GH queued fallback (sengi backlog 4 >= 4; github circuit-open queue-stalled run 50957436979), the second selected ROUTE_BACKEND=sengi at 5/8 once the sengi backlog read 3; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r63 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r64.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, two probes): first probe `ROUTE_RATIONALE=GH queued: no eligible provider` (github circuit-open queue-stalled run 50957436979, cooldown 14,169 s remaining; sengi queued backlog 4 >= 4; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=78`, `GH_ACTIVE_JOBS=14`, `GH_QUEUED_RUNS=29`, `SENGI_ACTIVE_JOBS=5`, `SENGI_QUEUED_RUNS=4`, `GH_CONCURRENT_LIMIT=20`; second probe `ROUTE_BACKEND=sengi`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, availability-aware least-utilization at sengi 5/8 once the sengi backlog read 3. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r65) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate reported the GH queued fallback: github circuit-open queue-stalled run 50960822473, sengi at capacity 10/8, groundbox quota-exhausted, circle token invalid/suspended; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r64 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r65.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=ubuntu-24.04`, `ROUTE_RATIONALE=GH queued: no eligible provider (github unavailable (circuit-open: queue-stalled backend=github run=50960822473 status=queued age=1807s (circuit cooldown 14099s remaining)); sengi at capacity (active 10/8; queued 0); groundbox unavailable (groundbox health: quota-exhausted (free_minutes_left=0 < reserve 10 and wallet_micros=-693 < reserve 100000)); circle unavailable (token invalid/suspended); cloudflare ineligible (platform boundary: cannot run cargo ladder/Minecraft e2e), token present (credential-present; release-validation-success))`, with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=74`, `GH_ACTIVE_RUNS=44`, `GH_ACTIVE_JOBS=10`, `GH_QUEUED_RUNS=26`, `SENGI_ACTIVE_JOBS=10`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r66) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled run 50960822473, sengi ready 7/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r65 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = https://github.com/AdLf0208/betterstrongholds`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r66.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); the 8 other quoted `"max_y"` keys in the structure tree are other decoders' fields (`piece_limited.rs` y_allowance x2, `processor/pillars.rs` pillar y range x2, `start_checks.rs` terrain height range x4); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - the armorstand, itemframe, redstone, end_portal_frame, banner, ruin, ore, rare block and leg processor-type names are all 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50960822473, cooldown 13,825 s remaining; sengi ready 7/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=71`, `GH_ACTIVE_RUNS=41`, `GH_ACTIVE_JOBS=9`, `GH_HOSTED_ACTIVE_RUNS=9`, `THIRD_PARTY_ACTIVE_RUNS=7`, `GH_QUEUED_RUNS=25`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r67) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled run 50960822473, sengi ready 5/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r66 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r67.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method/parameter (`jigsaw.rs:870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - all nine jar processor-type names (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) are 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-503; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50960822473, cooldown 13,461 s remaining; sengi ready 5/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=99`, `GH_ACTIVE_RUNS=38`, `GH_ACTIVE_JOBS=15`, `GH_HOSTED_ACTIVE_RUNS=13`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=20`, `SENGI_ACTIVE_JOBS=5`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r68) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled run 50963432843, sengi ready 6/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r67 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r68.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` (the bare-substring hits for `leg`/`ore` are unrelated words: `delegate`, `legacy`, `before`, `ignore`), module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50963432843, cooldown 14,196 s remaining; sengi ready 6/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=97`, `GH_ACTIVE_RUNS=35`, `GH_ACTIVE_JOBS=13`, `GH_HOSTED_ACTIVE_RUNS=12`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=19`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r69) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled run 50963432843, sengi ready 5/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r68 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r69.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` (the bare-substring hits for `leg`/`ore` are unrelated words: `delegate`, `legacy`, `before`, `BlockIgnore`, `block_ignore`, `ignore_entities`, `horizon_core`, `d_rotate_before_mirror`), module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50963432843, cooldown 13,816 s remaining; sengi ready 5/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=94`, `GH_ACTIVE_RUNS=38`, `GH_ACTIVE_JOBS=15`, `GH_HOSTED_ACTIVE_RUNS=15`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=18`, `SENGI_ACTIVE_JOBS=5`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r70) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github as the GH queued fallback (availability-aware: github circuit-open queue-stalled run 50963432843 with 13,436 s cooldown remaining, sengi at capacity 9/8, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r69 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r70.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; every bare `max_y` there is the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` (the bare-substring hits for `leg`/`ore` are unrelated words: `delegate`, `legacy`, `before`, `BlockIgnore`, `block_ignore`, `ignore_entities`, `horizon_core`, `d_rotate_before_mirror`, `mirrored`), module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` as the GH queued fallback (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware (github unavailable circuit-open queue-stalled run 50963432843, age 1,813 s, cooldown 13,436 s remaining; sengi at capacity 9/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=91`, `GH_ACTIVE_RUNS=40`, `GH_ACTIVE_JOBS=13`, `GH_HOSTED_ACTIVE_RUNS=13`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=21`, `SENGI_ACTIVE_JOBS=9`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r71) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled run 50964420598, sengi ready 5/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r70 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r71.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 45 bare `max_y` occurrences in the structure tree are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50964420598, age 1,825 s, cooldown 14,307 s remaining; sengi ready 5/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=88`, `GH_ACTIVE_RUNS=38`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=19`, `SENGI_ACTIVE_JOBS=5`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r72) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github circuit-open queue-stalled run 50964420598, sengi ready 7/8; groundbox quota-exhausted, circle token invalid/suspended); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r71 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z; no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r72.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 45 bare `max_y` occurrences in the structure tree are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi`, `ROUTE_KIND=full`, `ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`, rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50964420598, age 1,825 s, cooldown 14,055 s remaining; sengi ready 7/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=87`, `GH_ACTIVE_RUNS=39`, `GH_ACTIVE_JOBS=16`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=16`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=2`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r73) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github as the GH queued fallback (availability-aware: github circuit-open queue-stalled run 50968180870 with 14,338 s cooldown remaining, sengi at capacity 8/8, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r72 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r73.log`, pin HEAD `7ec3f5b46c…`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 45 bare `max_y` occurrences in the structure tree are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (`piece_limited.rs` y_allowance, `processor/pillars.rs` pillar y range, `start_checks.rs` terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7 (the census counts the 9 processor lists naming each type).
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` as the GH queued fallback (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware (github unavailable circuit-open queue-stalled run 50968180870, age 1,812 s, cooldown 14,338 s remaining; sengi at capacity 8/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=83`, `GH_ACTIVE_RUNS=36`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=17`, `SENGI_ACTIVE_JOBS=8`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r74) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi (availability-aware: github circuit-open queue-stalled run 50968180870 with 13,971 s cooldown remaining, sengi ready 6/8 selected, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r73 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r74.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50968180870, age 1,812 s, cooldown 13,971 s remaining; sengi ready and selected at 6/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=80`, `GH_ACTIVE_RUNS=36`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=16`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r75) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi (availability-aware: github circuit-open queue-stalled run 50968180870 with 13,557 s cooldown remaining, sengi ready 6/8 selected, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r74 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r75.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github unavailable circuit-open queue-stalled run 50968180870, age 1,812 s, cooldown 13,557 s remaining; sengi ready and selected at 6/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=76`, `GH_ACTIVE_RUNS=34`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=15`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r76) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 14/20 active jobs with core 72%, sengi at capacity 9/8, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r75 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` measured with `git hash-object`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r76.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 14/20 active jobs, core 72%; sengi at capacity 9/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=72`, `GH_ACTIVE_RUNS=36`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=12`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=18`, `SENGI_ACTIVE_JOBS=9`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r77) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi (availability-aware least-utilization: github eligible at 18/20 active jobs with core 96%, sengi eligible and selected at 3/8 active jobs, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r76 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` measured with `git hash-object`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r77.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github ready at 18/20 active jobs, core 96%; sengi ready and selected at 3/8 active jobs; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=96`, `GH_ACTIVE_RUNS=29`, `GH_ACTIVE_JOBS=18`, `GH_HOSTED_ACTIVE_RUNS=15`, `GH_QUEUED_RUNS=10`, `SENGI_ACTIVE_JOBS=3`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r78) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi (availability-aware least-utilization: github eligible at 19/20 active jobs with core 91%, sengi eligible and selected at 5/8 active jobs, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r77 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `raw.githubusercontent.com` (HTTP 200, zero API quota, 5,793 B, git blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42` measured with `git hash-object`): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r78.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github ready at 19/20 active jobs, core 91%; sengi ready and selected at 5/8 active jobs; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=91`, `GH_ACTIVE_RUNS=29`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=17`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=5`, `SENGI_ACTIVE_JOBS=5`, `SENGI_QUEUED_RUNS=3`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r79) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 15/20 active jobs with core 90%, sengi at capacity (10/8 active), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r78 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r79.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate), never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 15/20 active jobs, core 90%; sengi at capacity (10/8 active, 0 queued); groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=90`, `GH_ACTIVE_RUNS=30`, `GH_ACTIVE_JOBS=15`, `GH_HOSTED_ACTIVE_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=8`, `GH_QUEUED_RUNS=8`, `SENGI_ACTIVE_JOBS=10`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r80) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 14/20 active jobs with core 87%, sengi at capacity (9/8 active), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r79 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r80.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 14/20 active jobs, core 87%; sengi at capacity (9/8 active, 0 queued); groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=87`, `GH_ACTIVE_RUNS=31`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=11`, `SENGI_ACTIVE_JOBS=9`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r81) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 18/20 active jobs with core 85%, sengi at capacity (8/8 active), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r80 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r81.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 18/20 active jobs, core 85%; sengi at capacity (8/8 active, 0 queued); groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=85`, `GH_ACTIVE_RUNS=26`, `GH_ACTIVE_JOBS=18`, `GH_HOSTED_ACTIVE_RUNS=15`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=6`, `SENGI_ACTIVE_JOBS=8`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r82) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi (availability-aware least-utilization: github at capacity (22/20 active jobs, core 82%), sengi eligible and selected at 3/8 active jobs, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r81 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `owners = ["AdLf0208"]`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty after one retry of a TLS handshake timeout), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r82.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs`, module files `litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`, `keep_properties` at lines 394, 481, 1272, 2091, 2098; jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github at capacity (22/20 active jobs, core 82%); sengi ready and selected at 3/8 active jobs; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=82`, `GH_ACTIVE_RUNS=28`, `GH_ACTIVE_JOBS=22`, `GH_HOSTED_ACTIVE_RUNS=18`, `THIRD_PARTY_ACTIVE_RUNS=3`, `GH_QUEUED_RUNS=7`, `SENGI_ACTIVE_JOBS=3`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r83) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 14/20 active jobs with core 79%, sengi ready at 7/8 active, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r82 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `owners = ["AdLf0208"]`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z; no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r83.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 14/20 active jobs, core 79%; sengi ready at 7/8 active with 2 queued; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=79`, `GH_ACTIVE_RUNS=30`, `GH_ACTIVE_JOBS=14`, `GH_HOSTED_ACTIVE_RUNS=13`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=11`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=2`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r84) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 19/20 active jobs with core 77%, sengi at capacity (11/8 active), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r83 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `owners = ["AdLf0208"]`, `source = "https://github.com/AdLf0208/betterstrongholds"`, `license = "LGPL-3.0-only"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r84.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 19/20 active jobs, core 77%; sengi at capacity (11/8 active, 0 queued); groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=77`, `GH_ACTIVE_RUNS=28`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=7`, `GH_QUEUED_RUNS=5`, `SENGI_ACTIVE_JOBS=11`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r85) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: no eligible provider this probe - github at capacity (active 21/20) with core 75%, sengi at capacity (active 8/8), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible; the router falls back to GH queued), with GH_CORE_PCT=75, GH_ACTIVE_RUNS=30, GH_ACTIVE_JOBS=21, GH_HOSTED_ACTIVE_RUNS=17, THIRD_PARTY_ACTIVE_RUNS=5, GH_QUEUED_RUNS=8, SENGI_ACTIVE_JOBS=8, SENGI_QUEUED_RUNS=0, GROUNDBOX_ACTIVE_JOBS=0, GROUNDBOX_QUEUED_RUNS=0, GH_CONCURRENT_LIMIT=20, LEDGER_REMAINING=372611; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r84 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z; no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r85.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale `GH queued: no eligible provider` (github at capacity (active 21/20); sengi at capacity (active 8/8; queued 0); groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=75`, `GH_ACTIVE_RUNS=30`, `GH_ACTIVE_JOBS=21`, `GH_HOSTED_ACTIVE_RUNS=17`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=8`, `SENGI_ACTIVE_JOBS=8`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r86) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github (availability-aware least-utilization: github eligible and selected at 19/20 active jobs with core 72%, sengi at capacity (8/8 active, 1 queued), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r85 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r86.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and selected at 19/20 active jobs, core 72%; sengi at capacity (8/8 active, 1 queued); groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=72`, `GH_ACTIVE_RUNS=34`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=11`, `SENGI_ACTIVE_JOBS=8`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r87) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi (availability-aware least-utilization: github eligible at 19/20 active jobs with core 96%, sengi eligible and selected at 7/8 active, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r86 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`submit/betterstrongholds-0.2.5`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r87.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github ready at 19/20 active jobs, core 96%; sengi ready at 7/8 active and selected by lowest active/max; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=96`, `GH_ACTIVE_RUNS=34`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=18`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=10`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r88) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github eligible at 16/20 active jobs with core 94%, sengi eligible and selected at 6/8 active, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r87 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `owners = ["AdLf0208"]`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`submit/betterstrongholds-0.2.5`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r88.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github ready at 16/20 active jobs, core 94%; sengi ready at 6/8 active and selected by lowest active/max; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=94`, `GH_ACTIVE_RUNS=30`, `GH_ACTIVE_JOBS=16`, `GH_HOSTED_ACTIVE_RUNS=15`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=10`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r89) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=github (availability-aware least-utilization: github eligible at 15/20 active jobs with core 91%, sengi at capacity 8/8, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r88 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `owners = ["AdLf0208"]`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`submit/betterstrongholds-0.2.5`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r89.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor/pillars.rs` 4, `processor.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready at 15/20 active jobs, core 91%; sengi ready but at capacity 8/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=91`, `GH_ACTIVE_RUNS=33`, `GH_ACTIVE_JOBS=15`, `GH_HOSTED_ACTIVE_RUNS=13`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=15`, `SENGI_ACTIVE_JOBS=8`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r90) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=github (availability-aware least-utilization: github eligible at 15/20 active jobs with core 87%, sengi at capacity 8/8, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r89 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `owners = ["AdLf0208"]`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`submit/betterstrongholds-0.2.5`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r90.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready at 15/20 active jobs, core 87%; sengi ready but at capacity 8/8; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=87`, `GH_ACTIVE_RUNS=33`, `GH_ACTIVE_JOBS=15`, `GH_HOSTED_ACTIVE_RUNS=13`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=15`, `SENGI_ACTIVE_JOBS=8`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r91) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github at capacity 20/20 active jobs with core 86%, sengi eligible and selected at 6/8 active, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r90 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests) and version-inside `0.2.5`; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r91.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github at capacity 20/20 active jobs, core 86%; sengi ready at 6/8 active and selected by lowest active/max; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=86`, `GH_ACTIVE_RUNS=36`, `GH_ACTIVE_JOBS=20`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=15`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r92) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=github (availability-aware least-utilization: github eligible at 18/20 active jobs with core 83%, sengi at capacity 9/8 active with 1 queued, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r91 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r92.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe this round): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and eligible at 18/20 active jobs, core 83%; sengi ready but at capacity 9/8 active with 1 queued; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=83`, `GH_ACTIVE_RUNS=36`, `GH_ACTIVE_JOBS=18`, `GH_HOSTED_ACTIVE_RUNS=15`, `GH_QUEUED_RUNS=14`, `THIRD_PARTY_ACTIVE_RUNS=6`, `SENGI_ACTIVE_JOBS=9`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r93) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=github (availability-aware least-utilization: github eligible at 16/20 active jobs with core 81%, sengi eligible at 7/8 with a higher active/max ratio, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r92 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B): `kind = "mod"`, `name = "YUNG's Better Strongholds"`, `license = "LGPL-3.0-only"`, `source = "https://github.com/AdLf0208/betterstrongholds"`, versions 0.2.5 (sha256 `e3e53ad3…3214e` - the delivered bytes), 0.2.4, 0.2.3, 0.2.0. PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, 139 entries, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r93.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (13 files: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields (piece y_allowance, pillar y range, terrain height range, the `horizon:y_value` predicate) - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; `yung_jigsaw` still decoded (jigsaw.rs 1, start.rs 3); the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`; two dry-run probes this round, loads moved between them - the first read github 18/20 vs sengi 7/8 and selected sengi, the recorded second read github 16/20 vs sengi 7/8 and selected github): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and eligible at 16/20 active jobs, core 81%; sengi ready at 7/8 but a higher active/max ratio; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=81`, `GH_ACTIVE_RUNS=37`, `GH_ACTIVE_JOBS=16`, `GH_HOSTED_ACTIVE_RUNS=15`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=16`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r94) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=github (availability-aware least-utilization: github eligible at 12/20 active jobs with core 78%, sengi eligible at 6/8 with a higher active/max ratio, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r93 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r94.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r93: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`jigsaw.rs` 1 and `start.rs` 3 still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization (github ready and eligible at 12/20 active jobs, core 78%; sengi ready at 6/8 but a higher active/max ratio; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=78`, `GH_ACTIVE_RUNS=35`, `GH_ACTIVE_JOBS=12`, `GH_HOSTED_ACTIVE_RUNS=12`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=18`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r95) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github eligible at 13/20 active jobs with core 73%, sengi eligible at 4/8 with the lower active/max ratio, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r94 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --repo horizon-rust/horizon-mods --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r95.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r94: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`jigsaw.rs` 1 and `start.rs` 3 still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github ready and eligible at 13/20 active jobs, core 73%; sengi ready at 4/8 and selected by the lower active/max ratio; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=73`, `GH_ACTIVE_RUNS=30`, `GH_ACTIVE_JOBS=13`, `GH_HOSTED_ACTIVE_RUNS=12`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=14`, `SENGI_ACTIVE_JOBS=4`, `SENGI_QUEUED_RUNS=0`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r96) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi (availability-aware least-utilization: github eligible at 16/20 active jobs with core 98%, sengi eligible at 6/8 with the lower active/max ratio, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r95 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r96.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r95: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`jigsaw.rs` 1 and `start.rs` 3 still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization (github ready and eligible at 16/20 active jobs, core 98%; sengi ready at 6/8 and selected by the lower active/max ratio; groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`); circle unavailable token invalid/suspended; cloudflare ineligible platform boundary, token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=98`, `GH_ACTIVE_RUNS=34`, `GH_ACTIVE_JOBS=16`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=4`, `GH_QUEUED_RUNS=11`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=3`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r97) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github as the queued fallback because github was at capacity 20/20 and sengi had queued backlog 5 >= 4, with groundbox quota-exhausted, circle token invalid/suspended and cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r96 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r97.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r96: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`jigsaw.rs` 1 and `start.rs` 3 still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 files, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale `GH queued: no eligible provider` - github at capacity (active 20/20), sengi queued backlog 5 >= 4, groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`), circle unavailable token invalid/suspended, cloudflare ineligible platform boundary (token present), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=94`, `GH_ACTIVE_RUNS=35`, `GH_ACTIVE_JOBS=20`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=5`, `GH_QUEUED_RUNS=9`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=5`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r98) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi via availability-aware least-utilization, github ready at 18/20 with core 91%, sengi selected at 7/8, groundbox quota-exhausted, circle token invalid/suspended and cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r97 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root, shipped and carry manifests), 139 entries; `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r98.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r97: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866,870,1164,1175,1207`, `start.rs:1009,1492,1534,1638`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`jigsaw.rs` 1 and `start.rs` 3 still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale `availability-aware least-utilization` - github ready (active 18/20, core 91%), sengi ready (active 7/8; connection-confirmed, quota-unverified), groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`), circle unavailable token invalid/suspended, cloudflare ineligible platform boundary (token present); selected sengi via the lowest active/max (7/8 vs github's 18/20), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=91`, `GH_ACTIVE_RUNS=38`, `GH_ACTIVE_JOBS=18`, `GH_HOSTED_ACTIVE_RUNS=17`, `THIRD_PARTY_ACTIVE_RUNS=7`, `GH_QUEUED_RUNS=13`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=1`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r99) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=sengi via availability-aware least-utilization, github ready at 18/20 with core 89%, sengi selected at 6/8, groundbox probe-failed (account API unreachable), circle token invalid/suspended and cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r98 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r99.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r98: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale `availability-aware least-utilization` - github ready (active 18/20, core 89%), sengi ready (active 6/8; connection-confirmed, quota-unverified), groundbox unavailable `probe-failed` (account API unreachable, fail-closed), circle unavailable token invalid/suspended, cloudflare ineligible platform boundary (token present); selected sengi via the lowest active/max (6/8 vs github's 18/20), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=89`, `GH_ACTIVE_RUNS=39`, `GH_ACTIVE_JOBS=18`, `GH_HOSTED_ACTIVE_RUNS=18`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=12`, `SENGI_ACTIVE_JOBS=6`, `SENGI_QUEUED_RUNS=3`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r100) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate selected ROUTE_BACKEND=sengi via availability-aware least-utilization, github ready at 19/20 with core 86%, sengi selected at 7/8, groundbox quota-exhausted, circle token invalid/suspended and cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r99 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r100.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r99: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale `availability-aware least-utilization` - github ready (active 19/20, core 86%), sengi ready (active 7/8; connection-confirmed, quota-unverified), groundbox unavailable quota-exhausted (`free_minutes_left=0 < reserve 10` and `wallet_micros=-693 < reserve 100000`), circle unavailable token invalid/suspended, cloudflare ineligible platform boundary (token present); selected sengi via the lowest active/max (7/8 vs github's 19/20), with `ROUTE_EST_SECONDS=600`, `ROUTE_EST_CREDITS=200`, `GH_CORE_PCT=86`, `GH_ACTIVE_RUNS=35`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=17`, `THIRD_PARTY_ACTIVE_RUNS=7`, `GH_QUEUED_RUNS=9`, `SENGI_ACTIVE_JOBS=7`, `SENGI_QUEUED_RUNS=2`, `GROUNDBOX_ACTIVE_JOBS=0`, `GROUNDBOX_QUEUED_RUNS=0`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r101) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (blocked at the gate: no pipeline dispatched - an evidence-only re-gate with no product change runs nothing; the route probe at the gate answered ROUTE_BACKEND=github as the GH queued fallback - github at capacity (active 25/20), sengi queued backlog 4 >= 4, groundbox quota-exhausted, circle token invalid/suspended and cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r100 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r101.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r100: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale `GH queued: no eligible provider` - github ready but at capacity (active 25/20, core 83%), sengi ready but queued backlog 4 >= 4 (active 7/8; connection-confirmed, quota-unverified), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_RUNS=32`, `GH_ACTIVE_JOBS=25`, `THIRD_PARTY_ACTIVE_RUNS=7`, `GH_QUEUED_RUNS=2`, `SENGI_QUEUED_RUNS=4`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r102) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=github via availability-aware least-utilization - github eligible at active 19/20 (core 79%), sengi at capacity 8/8 with 3 queued, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r101 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root manifest); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r102.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r101: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale `availability-aware least-utilization` - github ready and selected at active 19/20 (core 79%), sengi at capacity (active 8/8, queued 3), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_RUNS=27`, `GH_ACTIVE_JOBS=19`, `THIRD_PARTY_ACTIVE_RUNS=7`, `GH_QUEUED_RUNS=2`, `SENGI_QUEUED_RUNS=3`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r103) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=github as the GH queued fallback - github at capacity (active 25/20, core 76%), sengi at capacity (10/8, queued 1), groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible; the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r102 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root manifest); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r103.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r102: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale `GH queued: no eligible provider` - github ready but at capacity (active 25/20, core 76%), sengi at capacity (active 10/8, queued 1), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_RUNS=31`, `GH_ACTIVE_JOBS=25`, `THIRD_PARTY_ACTIVE_RUNS=9`, `GH_QUEUED_RUNS=3`, `SENGI_QUEUED_RUNS=1`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r104) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=sengi - availability-aware least-utilization, github at capacity (active 22/20), sengi eligible at 6/8 (queued 3); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r103 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r104.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r103: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale `availability-aware least-utilization` - github at capacity (active 22/20, core 72%), sengi selected via lowest active/max 6/8 (queued 3), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_RUNS=27`, `GH_ACTIVE_JOBS=22`, `THIRD_PARTY_ACTIVE_RUNS=6`, `GH_QUEUED_RUNS=1`, `SENGI_QUEUED_RUNS=3`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r105) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=github - GH queued fallback, no eligible provider: github at capacity (active 29/20), sengi queued backlog 4 >= 4, groundbox quota-exhausted, circle token invalid/suspended, cloudflare ineligible (platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r104 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r105.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r104: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale `GH queued: no eligible provider` - github at capacity (active 29/20, core 99%), sengi queued backlog 4 >= 4, groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; `GH_ACTIVE_RUNS=28`, `GH_ACTIVE_JOBS=29`, `THIRD_PARTY_ACTIVE_RUNS=2`, `GH_QUEUED_RUNS=3`, `SENGI_QUEUED_RUNS=4`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r106) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=github - availability-aware least-utilization selected github (active 18/20, core 81%) as the only eligible provider: sengi circuit-open (queued backlog 4, oldest 904s >= 900s), groundbox quota-exhausted, circle token invalid/suspended, cloudflare ineligible (platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r105 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r106.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r105: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter (`jigsaw.rs:866`, `legacy.rs:61,115,1205`, `ocean_ruin.rs:463`, `processor/sea_level.rs:276`) or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization - providers probed: github ready (active 18/20; core 81%), sengi unavailable (circuit-open: queued-stalled, queued 4, oldest 904s >= 900s; circuit cooldown 209s remaining), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; selected github via lowest active/max 18/20 among eligible; `GH_ACTIVE_RUNS=35`, `GH_ACTIVE_JOBS=18`, `GH_HOSTED_ACTIVE_RUNS=16`, `THIRD_PARTY_ACTIVE_RUNS=3`, `GH_QUEUED_RUNS=16`, `SENGI_ACTIVE_JOBS=3`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r107) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=github - availability-aware least-utilization selected github (active 19/20, core 77%) as the queued fallback: no eligible provider (sengi at capacity 9/8; groundbox quota-exhausted; circle token invalid/suspended; cloudflare ineligible platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r106 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r107.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r106: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds 13 hits, none in the yung_jigsaw decoder (`start.rs` lines 67/391/395 and `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`; `keep_properties` at lines 394, 481, 1272, 2091, 2098); jar census unchanged (`a9cab2fc…7b58`, 461,244 B, 232 entries, 9 processor lists): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`, one probe): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization - providers probed: github ready (active 19/20; core 77%), sengi at capacity (active 9/8), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; selected github as the queued fallback; `GH_ACTIVE_RUNS=39`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=18`, `GH_QUEUED_RUNS=15`, `SENGI_ACTIVE_JOBS=9`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r108) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=sengi - availability-aware least-utilization selected sengi (managed GH runner label sengi-basic-4-ubuntu-2404; active 4/8) as the lowest active/max among eligible providers (github ready 19/20, core 72%; groundbox unavailable quota-exhausted; circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r107 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z (`gh pr view 2835 --json state,mergedAt,title,headRefName` -> `{"headRefName":"submit/betterstrongholds-0.2.5","mergedAt":"2026-12-20T10:58:09Z","state":"MERGED","title":"Update betterstrongholds 0.2.5"}`); no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r108.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r107: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds the same 13 hits (`horizon-port-pack/src/worldgen.rs` 3, `yung.rs` 2, `piece_limited.rs` 2, `processor/pillars.rs` 2, `start_checks.rs` 4), none in the yung_jigsaw decoder (`start.rs:67,391,395`, `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity processor, no fixed-block write below a placeholder; `keep_properties` still at lines 394, 481, 1272, 2091, 2098; every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`); jar census unchanged (`ports/_shared/licence-cache/betterstrongholds-5.1.3.jar`, 461,244 B, sha256 `a9cab2fc…7b58`, 232 entries, 9 processor list JSONs): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization - providers probed: github ready (active 19/20; core 72%), sengi ready (active 4/8; quota-unverified), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; selected sengi via lowest active/max 4/8 among eligible; `GH_ACTIVE_RUNS=38`, `GH_ACTIVE_JOBS=19`, `GH_HOSTED_ACTIVE_RUNS=18`, `GH_QUEUED_RUNS=16`, `SENGI_ACTIVE_JOBS=4`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r109) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=github - availability-aware least-utilization selected github (active 16/20; core 68%) as the lowest active/max among eligible providers (sengi at capacity 8/8 with 2 queued; groundbox unavailable quota-exhausted; circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r108 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z; no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r109.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r108: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds the same 13 hits (`horizon-port-pack/src/worldgen.rs` 3, `yung.rs` 2, `piece_limited.rs` 2, `processor/pillars.rs` 2, `start_checks.rs` 4), none in the yung_jigsaw decoder (`start.rs:67,391,395`, `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity processor, no fixed-block write below a placeholder; `keep_properties` still at lines 394, 481, 1272, 2091, 2098; every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`); jar census unchanged (`ports/_shared/licence-cache/betterstrongholds-5.1.3.jar`, 461,244 B, sha256 `a9cab2fc…7b58`, 232 entries, 9 processor list JSONs): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=github` (`ROUTE_RUNNER_LABEL=ubuntu-24.04`), rationale availability-aware least-utilization - providers probed: github ready (active 16/20; core 68%), sengi at capacity (active 8/8; queued 2), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; selected github via lowest active/max 16/20 among eligible; `GH_ACTIVE_RUNS=36`, `GH_ACTIVE_JOBS=17`, `GH_HOSTED_ACTIVE_RUNS=16`, `GH_QUEUED_RUNS=13`, `SENGI_ACTIVE_JOBS=8`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_BUDGET=400000`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r110) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=sengi - availability-aware least-utilization selected sengi (managed GH runner label sengi-basic-4-ubuntu-2404; active 4/8) as the lowest active/max among eligible providers (github at capacity active 22/20, core 99%; groundbox unavailable quota-exhausted; circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r109 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z; no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, manifest `version = "0.2.5"` (root and carry manifests); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r110.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r109: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds the same 13 hits (`horizon-port-pack/src/worldgen.rs` 3, `yung.rs` 2, `piece_limited.rs` 2, `processor/pillars.rs` 2, `start_checks.rs` 4), none in the yung_jigsaw decoder (`start.rs:67,391,395`, `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity processor, no fixed-block write below a placeholder; `keep_properties` still at lines 394, 481, 1272, 2091, 2098; every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`); jar census unchanged (`ports/_shared/licence-cache/betterstrongholds-5.1.3.jar`, 461,244 B, sha256 `a9cab2fc…7b58`, 232 entries, 9 processor list JSONs): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization - providers probed: github at capacity (active 22/20; core 99%), sengi ready (active 4/8; quota-unverified), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; selected sengi via lowest active/max 4/8 among eligible; `GH_ACTIVE_RUNS=37`, `GH_ACTIVE_JOBS=22`, `GH_HOSTED_ACTIVE_RUNS=20`, `GH_QUEUED_RUNS=12`, `SENGI_ACTIVE_JOBS=4`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-22 (repeat dispatch, r111) - re-gate re-verified at `7ec3f5b`: the same rows stay blocked (no bump)

Skills: superpowers/using-superpowers,writing-plans,verification-before-completion; BeautifulRust/rust-best-practices (loaded before re-judging the pin's decoder set; the port ships no Rust source)

Visual: headless (no in-game leg ran: evidence-only pin re-gate at 7ec3f5b, the same blocked rows as the earlier re-gate sections and no product change to capture), no frames, no visual claim

CI: backend=none (no pipeline dispatched: evidence-only re-gate at the same pin with no product change; the route probe at the gate answered ROUTE_BACKEND=sengi - availability-aware least-utilization selected sengi (managed GH runner label sengi-basic-4-ubuntu-2404; active 5/8) as the lowest active/max among eligible providers (github at capacity active 23/20, core 97%; groundbox unavailable quota-exhausted; circle unavailable token invalid/suspended; cloudflare ineligible platform boundary); the delivered 0.2.5 package's backend evidence is its green hosted run 50208300594); single backend: no other backend tried

Changelog: none - no product change. The delivered package stays 0.2.5 (275,259 B, SHA-256 `e3e53ad3…3214e`), which registry `main` carries (PR #2835 merged 2026-12-20T10:58:09Z).

This dispatch repeats the brief of the earlier re-gate sections (the pin has not moved, so the re-gate repeats by design; r110 is complete and this is a new record). Everything was re-verified fresh, not redone:

- `licence-gate.py` -> `betterstrongholds: LGPL-3.0-only  status=ported-partial -> dispatchable`, exit 0; `dispatch-gate.py` -> `betterstrongholds: licence -> LGPL-3.0-only: ok` / `betterstrongholds: registry -> OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0.
- Registry `main` entry `mods/betterstrongholds.toml` read fresh through `gh api` (blob `1e2c2f13bfd2fa83947b4fff57254e9ff76deb42`, 5,793 B, unchanged); PR #2835 `Update betterstrongholds 0.2.5` is **MERGED** 2026-12-20T10:58:09Z; no PR is open (`gh pr list --repo horizon-rust/horizon-mods --state open --search betterstrongholds` -> empty), so 0.2.6 is the next unused version if a later slice changes bytes.
- Delivered package `content/betterstrongholds.hmod` 275,259 B, sha256 `e3e53ad3758188d4dc21ed63a80c8643dbd4370488fdb3972a37a61cc263214e`, version-inside `0.2.5`, 139 entries (root and carry manifests both `version = "0.2.5"`); `tools/apply_patches.py --check` exit 0 (placement, 16 yung_pillar mappings, 9 pick mappings, 9 banner picks, 7 ruin rules, enhanced terrain adaptation 24/24 bury/bury all kept).
- Re-gate greps (`_shared/evidence/betterstrongholds/reblock-7ec3f5b-gate-2026-12-22-r111.log`, pin HEAD `7ec3f5b46c2cd06bff377e8080bffef3e7edff19`): `max_y` 0 as a JSON key in `jigsaw.rs` and `start.rs`; the 53 bare `max_y` lines in the structure tree (same 13 files and counts as r110: `piece_limited.rs` 15, `start_checks.rs` 9, `jigsaw.rs` 5, `start.rs` 4, `processor.rs` 4, `processor/pillars.rs` 4, `legacy.rs` 4, `formations.rs` 2, `simple.rs` 2, `features.rs`/`mineshaft.rs`/`ocean_ruin.rs`/`processor/sea_level.rs` 1 each) are the `StructureContext` world-bound method/parameter or other decoders' fields - never the `yungsapi:yung_jigsaw` JSON field the jar writes (`"max_y": 60`, still carried inert at `content/carry/data/betterstrongholds/worldgen/structure/stronghold.json:18`); a pin-wide quoted grep finds the same 13 hits (`horizon-port-pack/src/worldgen.rs` 3, `yung.rs` 2, `piece_limited.rs` 2, `processor/pillars.rs` 2, `start_checks.rs` 4), none in the yung_jigsaw decoder (`start.rs:67,391,395`, `jigsaw.rs:877` still decode `yung_jigsaw`; the port-pack's `yung.rs` names the field only in its lost-field census, which records the gap); `horizon:disables` 0 in the pin's crates (quoted and bare), while `docs/modpacks.md:765` still names the key as unwritten; the processor decode set is the same 18 `horizon:` keys (`bottom_pillar, close_off_air_sources, close_off_fluid_sources, count_cap, edit, finalize, flood_air, keep_world_block, mineshaft_sky_view, pick, piece_origin_axis_aligned_linear_pos, pillar, spawner_mobs, stair_pillar, waterlog, waterlog_in_world_water, yung_pillar, y_value`) - no entity processor, no fixed-block write below a placeholder; `keep_properties` still at lines 394, 481, 1272, 2091, 2098; every exact `betterstrongholds:<name>_processor` string (`armorstand, banner, end_portal_frame, itemframe, leg, ore, rare_block, redstone, ruin`) is 0 in `processor.rs` and its module files (`litho/`, `litho.rs`, `pillars.rs`, `sea_level.rs`); jar census unchanged (`ports/_shared/licence-cache/betterstrongholds-5.1.3.jar`, 461,244 B, sha256 `a9cab2fc…7b58`, 232 entries, 9 processor list JSONs): armorstand 2, banner 9, end_portal_frame 1, itemframe 2, leg 8, ore 2, rare block 2, redstone 8, ruin 7.
- Harness re-inspected before any edit: `tools/e2e.sh` already launches `--offscreen` (line 104) and captures `ctl screenshot "$SHOT_DIR/stronghold-interior.png"` in the default leg (`SHOT_DIR` lines 500-501; the call is line 502), so the owner's 2026-12-19 ruling needs no harness change.
- Pipeline route at the gate (`ports/tools/gh-slice.sh route betterstrongholds --kind full --dry-run`): `ROUTE_BACKEND=sengi` (`ROUTE_RUNNER_LABEL=sengi-basic-4-ubuntu-2404`), rationale availability-aware least-utilization - providers probed: github at capacity (active 23/20; core 97%), sengi ready (active 5/8; quota-unverified), groundbox unavailable quota-exhausted, circle unavailable token invalid/suspended, cloudflare ineligible platform boundary; selected sengi via lowest active/max 5/8 among eligible; `GH_ACTIVE_RUNS=39`, `GH_ACTIVE_JOBS=23`, `GH_HOSTED_ACTIVE_RUNS=20`, `GH_QUEUED_RUNS=11`, `SENGI_ACTIVE_JOBS=5`, `GH_CONCURRENT_LIMIT=20`, `LEDGER_REMAINING=372611`. No dispatch: nothing changed to build.

| Family (jar uses) | Result | Reason |
|---|---|---|
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | no decoder reads it in `jigsaw.rs`/`start.rs` |
| `armorstand_processor` (2), `itemframe_processor` (2) | **blocked(no-processor-key)** | entity processors: none in the decode set |
| `redstone_processor` (8) | **blocked(no-processor-key)** | writes the block below; no processor carries that semantic |
| `end_portal_frame_processor` (1) | **blocked(no-processor-key)** | chance on one property while keeping another |
| vanilla stronghold suppression | **blocked(horizon:disables)** | the key is read nowhere in the pin's crates |
| ruin (7), banner (9), leg (8), ore + rare block (4), enhanced terrain adaptation | **tested** | carried in 0.2.5 / 0.2.4 / 0.2.1 / 0.2.2 / 0.2.3; unchanged, every earlier coverage row stands |

**No version bump.** No key landed, so there is no red/green pair to produce and no hosted dispatch or in-game leg: the delivered 0.2.5 package keeps its bytes and its green hosted run 50208300594 as the standing proof. Nothing to clean (no target tree, no export cache, no screenshots).

## Slice 2026-12-25 - re-cut to ee172b7 (game 26.4.1) + pool weights >150 fix (0.2.6)

Skills: superpowers/using-superpowers,writing-plans,test-driven-development,systematic-debugging,verification-before-completion; BeautifulRust/rust-best-practices (loaded before judging the pin's pool-weight decode; the port ships no Rust source)

Visual: screenshots read-open 1 frame(s), sha256 7ed6fadf202d1d21a133f7ddd83c523cbf13a8ad186d700267beab40ae580b2d, verdict recorded, PNGs deleted

CI: backend=github (ROUTE_DECISION backend=github kind=full runner_label=ubuntu-24.04); single backend: no other backend tried

Changelog 0.2.6: re-cut to Horizon ee172b7 (Minecraft 26.4.1, mixins 4b21053b); the jar's `hall_doorway` pool weights (1100/250/200, above the pin's 1..150 weight decode) are rescaled /10 so the pool is no longer left out and the stronghold grows its rooms again. Hosted ladder + default e2e + inverted SELFTEST green; every carried family re-proved in game at 26.4.1.

**Scoped goal** from this file's newest `## Next slice`: the previous proposal was the round-2 ruin slice (carried in 0.2.5); this dispatch is the pin re-cut at the adopted campaign pin **`ee172b7b26ebc080a62d0914363e5e3c4de68c84`** + mixins `4b21053b491513f3991272cca1898e39889de06c`, launcher 0.2.123, game 26.4.1, and the honest re-gate of the blocked rows at it.

**Gate first.** `licence-gate.py betterstrongholds` -> `LGPL-3.0-only status=ported-partial -> dispatchable`, exit 0. `dispatch-gate.py betterstrongholds` -> `OURS on main (status=ported-partial): publish an Update, never an Add`, exit 0. Registry `main` entry blob `1e2c2f13…eb42`, 5,793 B carries 0.2.5 (PR #2835 merged 2026-12-20T10:58:09Z); no open PR; next unused version **0.2.6**. Delivered package at gate: `content/betterstrongholds.hmod`, 275,259 B, sha256 `e3e53ad3…3214e` (0.2.5). Re-gate evidence: `_shared/evidence/betterstrongholds/reblock-ee172b7-gate.log` and `repin-ee172b7-static-red.log` / `-green.log`.

**Re-cut (`ports/tools/repin-port.sh betterstrongholds --bump patch --apply`, exit 0).** Root manifest `0.2.5 -> 0.2.6`, `[native] game 26.3 -> 26.4.1`, `horizon = ee172b7b26…`, `mixins = 4b21053b49…`; `compatibility.json` `horizon_revision` / `horizon_mixins_revision` / `game.rs` sha256 `75fdbfad…f23c`; carried manifest (`content/carry/horizon-mod.toml` and `apply_patches.py`) `0.2.6`, comment `ee172b7 (26.4.1)`; `.horizon/sdk/` staged from `ports/_shared/sdk/ee172b7/`. `tools/e2e.sh` defaults re-pointed to `ports/_shared/bin/horizon-ee172b7` and the prepared 26.4.1 root (`~/.cache/horizon-e2e/.../nightly-2026-12-24-ee172b7/.local/horizon-client/26.4.1`); `tools/verify_content.py` default root and wording moved to 26.4.1.

**Blocked rows re-gated at ee172b7** (same result as 7ec3f5b): `max_y` quoted key absent from `jigsaw.rs`/`start.rs`; `horizon:disables` 0 in the pin's crates; the processor decode set is the same 18 `horizon:` keys (no entity processor, no fixed write below); every exact `betterstrongholds:<name>_processor` string is 0 in the pin's crates; jar census unchanged (banner 9, leg 8, ore 2, rare 2, ruin 7 already carried; armorstand 2, itemframe 2, redstone 8, end_portal_frame 1 still unexpressible). No new family to add.

**The ee172b7 defect found and fixed: pool entry weights outside 1..150.** At ee172b7 `jigsaw.rs` `weight()` decodes every pool entry's `"weight"` as `Codec.intRange(1, 150)` and `Pools::get` returns `None` for a pool with any out-of-range entry (leaving the whole pool out). The jar's `hall_doorway.json` carries weights **1100, 250, 200** (the rest 1..100). With those weights the stronghold at 26.4.1 grew only the start piece (runs 51686307781..51706801763: start-chunk column `stone_bricks=596, chiseled=8, wall=117, stairs=184, slab=159` vs `941/14/216/274/196` at 26.3; no grown rooms, no chests, no ore placeholders; one run showed only a vanilla dungeon chest, another the same single candidate). Fix, TDD:

- static red (`_shared/evidence/betterstrongholds/pool-weights-red.log`, on the unpatched 0.2.6 carry): `FAIL: pools: hall_doorway.json: element 1 weight 1100 is outside the pin's 1..150 decode range; element 4 weight 200 ...; element 5 weight 250 ...` -> `FAIL: 1 check(s) failed`, exit 1.
- `tools/apply_patches.py` item 8 rescales every pool entry weight above 150 by /10 (ceil to 1): `1100 -> 110`, `250 -> 25`, `200 -> 20`; other entries keep the jar's weight. Recorded in `patches/SOURCES.md` and below.
- static green (`_shared/evidence/betterstrongholds/pool-weights-green.log`): `ok: pools: every element weight is in the pin's 1..150 decode range (3 jar weights >150 rescaled /10)`, `PASS`, exit 0; `apply_patches.py --check` exit 0.
- In game (green run 51709235064): the grown rooms returned — 32 chest candidates across the /place and natural sites (16 natural-site, 16 /place-site), and the natural-site chest `-902 -1 1838` rolled a carried `betterstrongholds:chests/prison_lg` table (8 stacks); the banners `4/4/4` (magenta/black/purple; 26.3 had 4/2/4), the leg pillars `cyan=41`, and the ruin rule all re-proved.

**Harness adaptations for 26.4.1 (same assertions, no assertion removed).** `tools/e2e.sh`:
(1) the "content from 1 mod(s)" log line is only logged by ee172b7 when a dev-mod overlay changes the prepared root; leg A now fails on the real refusal wording (`Horizon: .*content mods? not loaded`) and lets locate/place/read-back/control prove the load, leg B checks the absence of that line and lets the locate/place refusals prove absence;
(2) the unknown-structure reply at ee172b7 is `Can't find element '...' of type 'minecraft:worldgen/structure'`, accepted beside the older wordings in the leg A unknown-id check, leg B and the control;
(3) the /place site is buried 64x64x192 in 32x32x32 fills (was 32x32) because the 26.4.1 terrain at the fixed site has world air at the structure's elevation and the ruin rule wiped the parts of the start piece and grown rooms outside the old 32-wide box;
(4) the chest check sweeps a 3x3 grid of `find-block chest 64` eye positions at y -24 over both the /place and the deterministically located natural site (radius-capped find-block missed grown rooms outside 64 of a start brick), then opens the first chest whose `LootTable` names `betterstrongholds:chests/*`.

**Hosted (Tier G primary, `ports/tools/gh-slice.sh`; content-only template `template-pipeline-content.yml`).** `route` probe -> `ROUTE_BACKEND=github` (GH queued: sengi circuit-open, groundbox quota-exhausted, circle token invalid/suspended, cloudflare platform-ineligible). `prepare` pushed branch `test/github-actions-betterstrongholds` @ `3032b34919a1ea349b011b88f43291d518bbe53d` to `AdLf0208/betterstrongholds`. Red attempts kept in history: **51686307781**, **51689984382**, **51692531367**, **51695068379**, **51696406023**, **51698548944**, **51706801763** (ladder green every time: patches `--check` EXIT:0, package x2 byte-identical 275,262 B, `CHECK_EXIT:0`, `FITS_EXIT:2`; e2e red on the harness/26.4.1 checks above). **Green run 51709235064** @ `3032b34`: `ladder=success e2e=success`; patches `EXIT:0`; package build x2 byte-identical (`BUILD1_SHA256 = BUILD2_SHA256`), **275,262 B**, SHA-256 `4de527d4dfa7a8f4adc6d5c6389b05c3825d3a25fc3af8ae2adc53e7a4880ffb`; `CHECK_EXIT:0`; `FITS_EXIT:2` (content-only not applicable); default e2e `PASS` + `EXIT:0`; inverted `SELFTEST=1` `FAIL: SELFTEST run: the false ruin assertion (template blocks survived in the air shaft) failed the run, as required` + `EXIT:1`; `SHOT_GATE=PASS frames=1`. Mirrored at `_shared/evidence/github-actions-probes/betterstrongholds/run-51709235064/` and deployed by `mirror` to `content/betterstrongholds.hmod`.

**In-game default leg 51709235064 (26.4.1, seed 20261105).** static fidelity `PASS`; `locate` -> `The nearest betterstrongholds:stronghold is at [-880, ~, 1856] (2059 blocks away)`; unknown id -> `Can't find element 'betterstrongholds:not_a_structure' of type 'minecraft:worldgen/structure'`; buried extended box `1008..1071`; `/place` -> `Generated structure "betterstrongholds:stronghold" at 1024, 100, 1024`; start-chunk column `stone_bricks=596, chiseled=8, wall=117, stairs=184, slab=159`, three readbacks (`1024 -32 1024 -> stone_bricks`, `1038 -27 1030 -> chiseled`, `1039 -31 1025 -> wall`); leg placeholders `yellow=0 orange=0` (cyan 41); ore/rare placeholders `nether_gold_ore=0 purpur_block=0`; banners `gray=0 magenta=4 black=4 purple=4`; `ctl container -902 -1 1838 -> 8 item stack(s); table ... betterstrongholds:chests/prison_lg`; ruin shaft `non-air=0`; natural stronghold 32x32x128 `non-air=116426 >= MIN_NONAIR=116270`; no worldgen warning; leg B locates/places refused (`Can't find element 'betterstrongholds:stronghold'`), same column holds 0 chiseled bricks, vanilla igloo places.

**Visual.** One frame captured in the green default leg and read-open: the opened Chest screen at `-902, -1, 1838` (chat line names the carried `betterstrongholds:che...` table) holding 4 stacks (rotten flesh, leather, diamond, obsidian x2), corroborating the parsed chest-loot assertion. sha256 `7ed6fadf…80b2d`, verdict recorded, PNG deleted; shot record `_shared/evidence/betterstrongholds/visual-51709235064.txt` and `shots-51709235064/shots-manifest.txt`.

### Coverage table (this slice)

| Family | Result | Proof / reason |
|---|---|---|
| pool entry weights (pin 1..150; hall_doorway 1100/250/200) | **tested / fixed** | static red->green (`3 jar weights >150 rescaled /10`); in game run 51709235064: 32 chest candidates, chest rolled `chests/prison_lg` 8 stacks, banners 4/4/4 |
| structure + ring placement, pools, templates | **tested** | `/locate`, `/place`, read-back at 26.4.1 (default PASS EXIT:0) |
| leg processor (8 uses), banner (9), ore/rare (4), ruin (7) | **tested** | leg 0/0 placeholders (cyan 41), banners 4/4/4, ore/rare `0/0` (in-game census vacuous, static red/green proves), ruin shaft `non-air=0` (SELFTEST inverted EXIT:1) |
| 10 chest loot tables | **tested** | `ctl container -902 -1 1838 -> 8 stacks` from `betterstrongholds:chests/prison_lg`; frame read-open |
| enhanced terrain adaptation | **tested** | natural 32x32x128 census `non-air=116426 >= 116270` |
| `yung_jigsaw max_y: 60` | **blocked(no-yung-max-y-key)** | re-gated at ee172b7: no decoder reads it in `jigsaw.rs`/`start.rs` |
| armorstand (2) / itemframe (2) / redstone (8) / end_portal_frame (1) | **blocked(no-processor-key)** | re-gated at ee172b7: none in the 18-key decode set |
| vanilla stronghold suppression | **blocked(horizon:disables)** | re-gated at ee172b7: 0 in the pin's crates |

### Upstream defects fixed (added 2026-12-25)

- **hall_doorway pool weights above the pin's codec range.** Evidence: jar `data/betterstrongholds/worldgen/template_pool/hall_doorway.json` entries `1100` (element 1), `200` (element 4), `250` (element 5); the pin's `crates/horizon-world/src/worldgen/structure/jigsaw.rs` `weight()` `Codec.intRange(1, 150)`, `Pools::get` returns `None` when an entry fails it. Measured in game run 51706801763 before the fix: start-chunk column `stone_bricks=596` vs `941` at 7ec3f5b and no chest/ore rooms. Fix: `tools/apply_patches.py` item 8 rescales weights >150 by /10 (ceil 1); `tools/verify_content.py` `check_pool_weights` guards every weight 1..150 and the /10 ratio. A user notices a complete stronghold again instead of a lone start piece.

**Package:** 0.2.6, `content/betterstrongholds.hmod`, **275,262 B**, SHA-256 `4de527d4dfa7a8f4adc6d5c6389b05c3825d3a25fc3af8ae2adc53e7a4880ffb`, version-inside `0.2.6`; hosted build x2 byte-identical; `verify-sdk-package.py betterstrongholds` -> 1/1.

## Next slice (2026-12-25 proposal)

Family: **re-gate only at the next pin** — the remaining rows are pin-gated: `yung_jigsaw max_y: 60` (`blocked(no-yung-max-y-key)`), `armorstand`/`itemframe`/`redstone`/`end_portal_frame` processors (`blocked(no-processor-key)`) and vanilla-stronghold suppression (`blocked(horizon:disables)`). Exact gap lines: `## Gaps and deviations` items 1–3 and the coverage rows above. Fits the `data` tier only if a pin delta adds a decoder key. Concrete in-game assertion if `max_y` ever lands: census the natural stronghold's start column and assert no piece exists above y 60 (`ctl blocks` 32x32x128 around the located start, y 61..319 empty) with a `SELFTEST=1` inversion.
