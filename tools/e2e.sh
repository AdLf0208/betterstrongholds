#!/usr/bin/env bash
# In-game check for the YUNG's Better Strongholds data carry (Minecraft 26.4.1,
# campaign pin ee172b7, shared unmodded game from ports/_shared/bin).
#
# A data-tier port's behaviour is worldgen, so the harness proves the three
# layers a `.hmod` can break without a code error:
#
#   1. static fidelity: tools/verify_content.py compares the carried folder mod
#      with the ATM10 jar (counts, byte-identical templates, the one placement
#      patch, every reference resolved).
#   2. worldgen, in a real world: `/locate structure betterstrongholds:stronghold`
#      runs the carried structure set — which only starts at all because the
#      port rewrote the mod's Java placement as `minecraft:random_spread` +
#      `horizon:ring_sections` — and its biome tag, which selects the biomes the
#      structure may start in.
#   3. placement: `/place structure betterstrongholds:stronghold` in a chunk
#      with no structure (checked before) must put the carried templates' own
#      blocks there, read back at their positions, and a chest must roll one of
#      the ten carried loot tables.
#
# Then the control: the same commands with the content removed refuse the id and
# leave the ground untouched, so the assertions above are about our content and
# not about the command.
#
# Modes:
#   default      legs A (content) and B (content removed); PASS + EXIT:0.
#   SELFTEST=1   leg A, then a deliberately false assertion on the placed
#                structure: the run MUST fail (FAIL: + non-zero exit).
#   SKIP_VERIFY=1 skips the jar comparison (debugging only).
set -euo pipefail

CLONE=/home/adlf/Desktop/all_the_mods_10_rust_rewrite
PORT=$CLONE/ports/betterstrongholds
SHARED=${SHARED:-$CLONE/ports/_shared/bin/horizon-ee172b7}
CTL=${CTL:-$SHARED/horizon-ctl}
GAME=${GAME:-$SHARED/horizon-client}
RES=${RES:-${HORIZON_RES:-$HOME/.cache/horizon-e2e/root/data/horizon-launcher/versions/nightly-2026-12-24-ee172b7/.local/horizon-client/26.4.1}}
SOCK=${SOCK:-${E2E_TMP:-/tmp/opencode}/betterstrongholds-e2e.sock}
SELFTEST=${SELFTEST:-0}
CONTROL_FAIL=${CONTROL_FAIL:-0}
SKIP_VERIFY=${SKIP_VERIFY:-0}
SEED=20261105
# The player stands above the census box (its top is y 127 once the site is
# buried), so a teleport target inside the filled stone is never used.
STAND_Y=${STAND_Y:-140}
HMOD=${HMOD:-$PORT/content/betterstrongholds.hmod}
STRUCTURE=betterstrongholds:stronghold
# The natural-generation census below asserts at least this many non-air
# blocks in its 32x32x128 box. The bury/bury kernel only adds terrain, so the
# adapted package has more solid blocks than the unadapted one; measured red
# 0.2.2 vs green 0.2.3 (notes.md). `ctl blocks` counts non-air blocks only.
MIN_NONAIR=${MIN_NONAIR:-116270}

[ -x "$CTL" ] || { echo "missing horizon-ctl: $CTL (set CTL; ports/tools/shared-bin.sh env)" >&2; exit 1; }
[ -x "$GAME" ] || { echo "missing horizon-client: $GAME (set GAME)" >&2; exit 1; }
[ -d "$RES/assets" ] || { echo "missing prepared resources: $RES" >&2; exit 1; }
[ -e "$HMOD" ] || { echo "missing artifact: $HMOD" >&2; exit 1; }

say() { echo "== $* =="; }
fail() { echo "FAIL: $*" >&2; exit 1; }
ctl() { "$CTL" --socket "$SOCK" "$@"; }
chat() { jq -r '.chat[0] // ""'; }
end() { ctl command "execute in minecraft:the_end run $1"; }

if [ "$SKIP_VERIFY" = 1 ]; then
    echo "== jar comparison skipped (SKIP_VERIFY=1) =="
else
    say "static fidelity: the carried content against the ATM10 1.21.1 jar"
    python3 "$PORT/tools/verify_content.py" --content "$PORT/content/carry" --resources "$RES" \
        || fail "verify_content.py failed"
fi

# The scratch homes live on the project disk, not /tmp: the box's /tmp is a
# 7.5 GB tmpfs shared by every job, and a game run fills it (a full tmpfs makes
# the game panic on its own stdout, `No space left on device`).
SCRATCH_ROOT=${SCRATCH_ROOT:-${E2E_TMP:-$PORT/target/e2e}}
mkdir -p "$SCRATCH_ROOT"
SCRATCH=$(mktemp -d "$SCRATCH_ROOT/run.XXXXXX")
mkdir -p "$(dirname "$SOCK")"
export HORIZON_NO_AUDIO=1
export XDG_DATA_HOME=$SCRATCH/data
export XDG_CONFIG_HOME=$SCRATCH/config
export HORIZON_LAUNCHER_HOME=$SCRATCH/launcher

cleanup() {
    rc=$?
    ctl quit >/dev/null 2>&1 || true
    sleep 1
    rm -rf "$SCRATCH" || true
    echo "EXIT:$rc"
}
trap cleanup EXIT

launch() { # name world [--dev-mod PATH]
    local name=$1 world=$2
    shift 2
    SOCK=${E2E_TMP:-/tmp/opencode}/betterstrongholds-e2e-$name.sock
    rm -f "$SOCK"
    # One HORIZON_HOME per leg: the legs would share logs/latest.log otherwise.
    export HORIZON_HOME=$SCRATCH/$name/home
    mkdir -p "$HORIZON_HOME"
    say "launch $name (offscreen, creative, Overworld, ${*:-no content mod})"
    "$CTL" --socket "$SOCK" launch \
        --game "$GAME" --world "$world" --seed "$SEED" --creative --offscreen --wait \
        --game-dir "$SCRATCH/$name" --resources "$RES" "$@" > "$SCRATCH/$name.launch.json"
    jq -c '{dimension, creative, ok: .launch.ok}' "$SCRATCH/$name.launch.json"
    ctl wait-ready 240
    ctl command "difficulty peaceful" >/dev/null
    ctl wait 5
}

# Keep the chunks around the site loaded (49 of them: a larger `/forceload` makes
# the integrated server generate for longer than the control socket's 10 s, and
# the reply is then "the integrated server stopped or did not answer") and stand
# in the air above it: the client streams the column,
# and the game's `/place` writes reach it (a placement in a chunk the client has
# not received is overwritten by the chunk data that arrives later).
forceload_site() {
    local reply error attempt=0
    while :; do
        reply=$(ctl command "forceload add $((sx - 48)) $((sz - 48)) $((sx + 48)) $((sz + 48))" || true)
        error=$(echo "$reply" | jq -r '.error // ""')
        if [ -z "$error" ]; then break; fi
        # "the integrated server stopped or did not answer": it is generating the
        # teleport target; wait and ask again.
        attempt=$((attempt + 1))
        echo "forceload attempt $attempt: $error"
        [ "$attempt" -lt 4 ] || fail "forceload never answered: $error"
        ctl wait 60 >/dev/null
    done
    echo "forceload: $(echo "$reply" | jq -r '.chat[0] // "ok"')"
}
go_to_site() {
    local reply error attempt=0
    while :; do
        reply=$(ctl tp "$((sx + 8)).5 $STAND_Y $((sz + 8)).5" || true)
        error=$(echo "$reply" | jq -r '.error // ""')
        if [ -z "$error" ]; then break; fi
        attempt=$((attempt + 1))
        echo "tp attempt $attempt: $error"
        [ "$attempt" -lt 4 ] || fail "the teleport never answered: $error"
        ctl wait 60 >/dev/null
    done
    echo "tp: $(echo "$reply" | jq -c '{ok}')"
    settle
}

# Force the client to re-request the site's chunks from the server: a chunk the
# client received *before* the placement shows the placed blocks, while one that
# arrives afterwards replaces them with the server's copy — and which of the two
# happens depends on the streaming timing. Going 32 chunks away evicts them.
resync() {
    ctl tp "$((sx + 512)).5 $STAND_Y $((sz + 512)).5" >/dev/null 2>&1 || true
    ctl wait-ready 240 >/dev/null 2>&1 || true
    ctl wait 40 >/dev/null
    ctl tp "$((sx + 8)).5 $STAND_Y $((sz + 8)).5" >/dev/null 2>&1 || true
    settle
}

# A 2,000-block teleport leaves the client waiting on chunks: wait until the
# world is ready, then give the streamed chunks time to arrive (a `place` in a
# chunk the client does not have answers "That position is not loaded").
settle() {
    ctl wait-ready 240 >/dev/null 2>&1 || true
    ctl wait 60 >/dev/null
    ctl wait-ready 240 >/dev/null 2>&1 || true
    echo "standing at $(ctl state | jq -c '.player.position'), chunks $(ctl state | jq -r '.chunks')"
}

# The ruin rule (RuinProcessor.java: a template block becomes air where the
# world already holds air) would gut an in-air placement, so the site is buried
# in stone before placing: the 32x32x192 census box (the box the banner census
# reads) becomes solid stone, and the pieces keep what they place into it.
bury_site() {
    # 64x64x192 in 32x32x32 fills (vanilla's /fill limit is 32,768 blocks): the
    # jigsaw grows the start piece (31 wide) and its treasure rooms past the
    # 32-wide census box. At 26.4.1 the terrain around the fixed site contains
    # world air at the structure's elevation, so a room outside the buried
    # stone is ruined to air by the carried ruin rule (chest, ores and start
    # piece edges erased; measured on run 51698548944 -> stone_bricks 596 vs
    # 941 at 26.3). The larger burial keeps the whole grown structure in stone.
    local slab x0 z0
    for slab in -64 -32 0 32 64 96; do
        for x0 in $((sx - 16)) $((sx + 16)); do
            for z0 in $((sz - 16)) $((sz + 16)); do
                ctl command "fill $x0 $slab $z0 $((x0 + 31)) $((slab + 31)) $((z0 + 31)) stone" >/dev/null
            done
        done
    done
    ctl wait 20 >/dev/null
    echo "buried: the extended box $((sx - 16))..$((sx + 47)) $((sz - 16))..$((sz + 47)) is stone"
}

# The ruin rule's semantics, read back from a placement: a template block whose
# world position is world air is not placed. The start anchor's y comes from
# the structure's start_height (uniform absolute -30..11, sampled per chunk),
# NOT from the /place y, so the shaft spans the whole template range the anchor
# can give ((h-8)..(h+15) for h in -30..11) with a margin: 15x15x69 at the
# anchor's x/z, carved to air. One placement in it: every block it puts there
# meets world air, so with the ruin rule the census must be empty - the 0.2.4
# package has no ruin rule and keeps them (measured on the red leg).
RUIN_Y1=-40
RUIN_Y2=28
ruin_leg() {
    local placed shaft_nonair
    say "A: the ruin rule leaves the carved shaft air (parsed block census)"
    ctl command "fill $((sx - 7)) $RUIN_Y1 $((sz - 7)) $((sx + 7)) $RUIN_Y2 $((sz + 7)) air" >/dev/null
    placed=$(ctl command "place structure $STRUCTURE $sx 100 $sz" | chat)
    echo "reply: $placed"
    case "$placed" in
        Generated\ structure\ \"$STRUCTURE\"*) ;;
        *) fail "$STRUCTURE did not place at the ruin site: $placed" ;;
    esac
    ctl wait 10 >/dev/null
    resync
    ctl blocks "$((sx - 7))" "$RUIN_Y1" "$((sz - 7))" "$((sx + 7))" "$RUIN_Y2" "$((sz + 7))" \
        > "$SCRATCH/shaft-after.json"
    shaft_nonair=$(jq -r '[.counts[]] | add // 0' "$SCRATCH/shaft-after.json")
    echo "shaft: $(jq -r '.counts | to_entries | map("\(.key)=\(.value)") | join(" ")' "$SCRATCH/shaft-after.json") (non-air=$shaft_nonair)"
    SHAFT_NONAIR=$shaft_nonair
    [ "$shaft_nonair" -eq 0 ] \
        || fail "leg A: $shaft_nonair template block(s) survived in the carved air shaft (the ruin rule did not turn them to air)"
    echo "A: every ruin-processed template block that met world air is air"
}

find_count() { ctl find-block "$1" "$2" | jq -r '.count // 0'; }
find_first() { ctl find-block "$1" "$2" | jq -c '.nearest[0].pos // null'; }
block_at() { ctl block "$1" "$2" "$3" | jq -r '.block // "unknown"'; }

# ------------------------------------------------------------------ leg A
leg_a() {
    launch a BetterStrongholdsA --dev-mod "$HMOD"
    local log=$SCRATCH/a.log
    ctl logs --lines 20000 > "$log" 2>/dev/null || true

    # ee172b7 logs "Horizon: content from N mod(s) in ..." only when a --dev-mod
    # overlay changes the prepared root (mods/mod.rs content_root); with the
    # cached root reused the line is absent even though the mod loaded. Check
    # the real refusal wording here and let the locate/place/read-back legs
    # below (plus the control's refusal without --dev-mod) prove the load.
    say "A: the .hmod loads (no content-mod refusal)"
    if grep -iE 'Horizon: .*(content mods? not loaded|content not loaded)' "$log"; then
        fail "leg A: the content mod did not load"
    fi
    echo "A: no content-mod refusal in the log; locate/place/read-back below prove the load"

    say "A: the carried structure set locates our stronghold"
    local located
    located=$(ctl command "locate structure $STRUCTURE" | chat)
    echo "locate $STRUCTURE -> $located"
    case "$located" in
        "The nearest $STRUCTURE is at ["*) ;;
        *) fail "the carried structure set does not start: $located" ;;
    esac
    local unknown
    unknown=$(ctl command "locate structure betterstrongholds:not_a_structure" | chat)
    echo "locate betterstrongholds:not_a_structure -> $unknown"
    # 7ec3f5b answers "There is no structure with type ...", ee172b7/26.4.1
    # answers "Can't find element '...' of type 'minecraft:worldgen/structure'";
    # older pins said "Could not find ...". Neither is a location.
    case "$unknown" in
        "Could not find"*|"There is no structure with type"*|"Can't find element"*) ;;
        *) fail "an unknown structure id was located: $unknown" ;;
    esac
    echo "A: the carried set starts the stronghold, an unknown id does not"

    # ---------------------------------------------------------- the site
    # Place 512 blocks east of the located site: far enough that the natural
    # stronghold the locate found is not in the read box, and the `before`
    # check below proves the box starts empty of the structure's own blocks.
    local sx=${SITE_X:-1024} sz=${SITE_Z:-1024} tries=0
    say "A: the placement site is the fixed chunk at $sx $sz (the located one is $located)"
    forceload_site
    go_to_site

    local before_chiseled before_glass
    while :; do
        before_chiseled=$(find_count chiseled_stone_bricks 64)
        before_glass=$(find_count yellow_stained_glass 64)
        echo "before: chiseled_stone_bricks=$before_chiseled yellow_stained_glass=$before_glass (try $tries)"
        if [ "$before_chiseled" = 0 ] && [ "$before_glass" = 0 ]; then break; fi
        tries=$((tries + 1))
        [ "$tries" -lt 3 ] || fail "no empty site near $sx $sz after 3 shifts"
        sx=$((sx + 512))
        forceload_site
        go_to_site
    done
    # Bury the census box in stone before placing (the ruin rule would otherwise
    # gut the structure in the air) and carve the pocket the ruin assertion reads.
    bury_site

    # `/place structure` writes the start piece in the chunk the command names;
    # its column is the box (16x16x128 = 32,768 blocks, `ctl blocks`'s ceiling).
    box() { # out-file
        ctl blocks "$sx" -64 "$sz" "$((sx + 15))" 63 "$((sz + 15))" > "$1"
    }
    box "$SCRATCH/box-before.json"
    # The banner census: `starts/junction_lg.nbt` (the start pool piece) holds 14
    # gray wall banners around its anchor (local x 7..23, y 6..14, z 6..24; the
    # anchor is (15,8,15) of a 31x24x31 template), and the placed structure's
    # y-origin at the site is not the command's y (the /place at 100 puts its
    # pieces far below), so a 32x32x192 box - the whole world height a structure
    # can occupy at the site - covers them wherever the origin sits. Six slabs:
    # `ctl blocks` refuses more than 32,768 blocks per request.
    banner_box() { # out-file
        : > "$1"
        local slab
        for slab in -64 -32 0 32 64 96; do
            ctl blocks "$((sx - 8))" "$slab" "$((sz - 8))" \
                       "$((sx + 23))" "$((slab + 31))" "$((sz + 23))" >> "$1"
        done
    }
    banner_count() { # colour-suffix out-file
        jq -s --arg b "minecraft:$1" '[.[].counts[$b] // 0] | add // 0' "$2"
    }
    banner_box "$SCRATCH/banner-before.json"

    say "A: /place structure $STRUCTURE at $sx 100 $sz"
    local placed attempt=0
    while :; do
        placed=$(ctl command "place structure $STRUCTURE $sx 100 $sz" | chat)
        echo "reply: $placed"
        case "$placed" in
            *"not loaded"*)
                # A 2,000-block teleport: the client is still receiving chunks.
                attempt=$((attempt + 1))
                [ "$attempt" -lt 3 ] || fail "the start's chunks never loaded: $placed"
                settle
                ;;
            *) break ;;
        esac
    done
    case "$placed" in
        Generated\ structure\ \"$STRUCTURE\"*) ;;
        *) fail "$STRUCTURE did not place: $placed" ;;
    esac
    ctl wait 10 >/dev/null

    say "A: the placed stronghold's own blocks read back at their positions"
    resync
    box "$SCRATCH/box-after.json"
    if [ "$(jq -r '.counts["minecraft:stone_bricks"] // 0' "$SCRATCH/box-after.json")" = 0 ]; then
        echo "the column read empty: re-streaming it once more"
        resync
        box "$SCRATCH/box-after.json"
    fi
    local before_chiseled after_chiseled
    before_chiseled=$(jq -r '.counts["minecraft:chiseled_stone_bricks"] // 0' "$SCRATCH/box-before.json")
    after_chiseled=$(jq -r '.counts["minecraft:chiseled_stone_bricks"] // 0' "$SCRATCH/box-after.json")
    echo "the start chunk's column: chiseled_stone_bricks $before_chiseled before / $after_chiseled after"

    local block got pos x y z readback
    # Chests sit in the rooms grown beyond the start piece, so the loot check
    # below finds one in the structure instead of in the start column.
    for block in minecraft:stone_bricks minecraft:chiseled_stone_bricks minecraft:stone_brick_wall \
                 minecraft:stone_brick_stairs minecraft:stone_brick_slab; do
        got=$(jq -r --arg b "$block" '.counts[$b] // 0' "$SCRATCH/box-after.json")
        echo "after: $block=$got"
        [ "$got" -ge 1 ] || fail "the placed structure holds no $block in its start chunk's column"
    done
    for block in minecraft:stone_bricks minecraft:chiseled_stone_bricks minecraft:stone_brick_wall; do
        pos=$(jq -c --arg b "$block" '[.blocks[] | select(.[3] | startswith($b))][0] | .[0:3]' \
              "$SCRATCH/box-after.json")
        [ "$pos" != null ] || fail "no $block position in the column"
        read -r x y z <<<"$(echo "$pos" | jq -r '.[0], .[1], .[2]' | tr '\n' ' ')"
        readback=$(block_at "$x" "$y" "$z")
        echo "ctl block $x $y $z -> $readback"
        case "$readback" in
            "$block"*) ;;
            *) fail "$block at $x $y $z reads $readback" ;;
        esac
    done
    echo "A: bricks, chiseled bricks, brick walls, stairs and slabs are in the world and read back"

    say "A: the leg processor's glass placeholders became pillars (parsed block read)"
    # LegProcessor.java (upstream 137ecd25) rewrites YELLOW_STAINED_GLASS with
    # its stone-brick selector and ORANGE_STAINED_GLASS with cyan terracotta,
    # then runs a stone-brick column down through air/fluids. The carried
    # `horizon:yung_pillar` mappings must do the same; the 0.2.0 package, which
    # dropped the processor, leaves both placeholders as glass. The start
    # template `starts/junction_lg.nbt` holds one of each.
    local yellow_after orange_after cyan_after weathered_after
    yellow_after=$(jq -r '.counts["minecraft:yellow_stained_glass"] // 0' "$SCRATCH/box-after.json")
    orange_after=$(jq -r '.counts["minecraft:orange_stained_glass"] // 0' "$SCRATCH/box-after.json")
    cyan_after=$(jq -r '.counts["minecraft:cyan_terracotta"] // 0' "$SCRATCH/box-after.json")
    weathered_after=$(jq -r '([.counts["minecraft:mossy_stone_bricks"] // 0,
                               .counts["minecraft:cracked_stone_bricks"] // 0,
                               .counts["minecraft:infested_stone_bricks"] // 0] | add) // 0' \
                      "$SCRATCH/box-after.json")
    echo "after: yellow_stained_glass=$yellow_after orange_stained_glass=$orange_after " \
         "cyan_terracotta=$cyan_after weathered_bricks=$weathered_after"
    # Cyan terracotta and weathered bricks are printed as context only: the
    # templates also carry those blocks (the 0.2.0 package has cyan=38 and
    # 774 weathered bricks). The fail-capable assertion is that NEITHER glass
    # placeholder survives — the previous package leaves yellow=11, orange=3
    # in this very box (e2e-yung-red.log), so this assertion can fail.
    [ "$yellow_after" = 0 ] || fail "leg A: $yellow_after yellow leg placeholders survived the processor"
    [ "$orange_after" = 0 ] || fail "leg A: $orange_after orange leg placeholders survived the processor"
    echo "A: both leg placeholders were rewritten by the carried yung_pillar mappings"

    say "A: the ore and rare-block placeholders became random blocks (parsed block read)"
    # OreProcessor.java rewrites NETHER_GOLD_ORE with OreChances.get() (coal
    # .2, iron .2, gold .2, lapis .15, redstone .15, emerald .05, diamond .05,
    # default coal); RareBlockProcessor.java rewrites PURPUR_BLOCK with
    # RareBlockChances.get() (iron .3, quartz .3, gold .3, diamond .1,
    # default iron). Both are one-nextFloat cumulative BlockStateRandomizers
    # (YUNGs-API/1.21.1 BlockStateRandomizer.get), which the carried
    # horizon:pick mappings reproduce. The 0.2.1 package dropped both Java
    # processors, so the placeholders survive in this very box.
    local nether_gold_after purpur_after ore_family_after rare_family_after
    local coal_after iron_after gold_ore_after quartz_after gold_block_after
    nether_gold_after=$(jq -r '.counts["minecraft:nether_gold_ore"] // 0' "$SCRATCH/box-after.json")
    purpur_after=$(jq -r '.counts["minecraft:purpur_block"] // 0' "$SCRATCH/box-after.json")
    coal_after=$(jq -r '.counts["minecraft:coal_ore"] // 0' "$SCRATCH/box-after.json")
    iron_after=$(jq -r '.counts["minecraft:iron_ore"] // 0' "$SCRATCH/box-after.json")
    gold_ore_after=$(jq -r '.counts["minecraft:gold_ore"] // 0' "$SCRATCH/box-after.json")
    quartz_after=$(jq -r '.counts["minecraft:quartz_block"] // 0' "$SCRATCH/box-after.json")
    gold_block_after=$(jq -r '.counts["minecraft:gold_block"] // 0' "$SCRATCH/box-after.json")
    ore_family_after=$(jq -r '([.counts["minecraft:coal_ore"] // 0,
                                .counts["minecraft:iron_ore"] // 0,
                                .counts["minecraft:gold_ore"] // 0,
                                .counts["minecraft:lapis_ore"] // 0,
                                .counts["minecraft:redstone_ore"] // 0,
                                .counts["minecraft:emerald_ore"] // 0,
                                .counts["minecraft:diamond_ore"] // 0] | add) // 0' \
                       "$SCRATCH/box-after.json")
    rare_family_after=$(jq -r '([.counts["minecraft:iron_block"] // 0,
                                 .counts["minecraft:quartz_block"] // 0,
                                 .counts["minecraft:gold_block"] // 0,
                                 .counts["minecraft:diamond_block"] // 0] | add) // 0' \
                        "$SCRATCH/box-after.json")
    echo "after: nether_gold_ore=$nether_gold_after purpur_block=$purpur_after " \
         "ores=$ore_family_after rare_blocks=$rare_family_after " \
         "coal_ore=$coal_after iron_ore=$iron_after gold_ore=$gold_ore_after " \
         "quartz_block=$quartz_after gold_block=$gold_block_after"
    # The fail-capable assertion: neither artefact placeholder may survive.
    # The 0.2.1 package leaves nether_gold_ore in this box (e2e-ore-red.log),
    # so the assertion can fail.
    [ "$nether_gold_after" = 0 ] || fail "leg A: $nether_gold_after nether_gold_ore placeholders survived the processor"
    [ "$purpur_after" = 0 ] || fail "leg A: $purpur_after purpur_block placeholders survived the processor"
    echo "A: both ore/rare placeholders were rewritten by the carried horizon:pick mappings"

    say "A: the gray banner placeholders became the mod's banners (parsed block census)"
    # BannerProcessor.java replaces a gray wall banner with an empty pattern list
    # with one of three banners: magenta / black / purple wall banner plus its
    # pattern layers (getRandomBanner = nextInt(3)). The carried `horizon:pick`
    # writes both the state (keep_properties keeps the facing) and the layers as
    # its `nbt` outcome. The previous package (0.2.3) drops the Java processor, so
    # the gray placeholders survive there - the assertion below can fail.
    banner_box "$SCRATCH/banner-after.json"
    local gray_after magenta_after black_after purple_after colored_after colored_before
    gray_after=$(banner_count gray_wall_banner "$SCRATCH/banner-after.json")
    magenta_after=$(banner_count magenta_wall_banner "$SCRATCH/banner-after.json")
    black_after=$(banner_count black_wall_banner "$SCRATCH/banner-after.json")
    purple_after=$(banner_count purple_wall_banner "$SCRATCH/banner-after.json")
    colored_before=$(( $(banner_count magenta_wall_banner "$SCRATCH/banner-before.json") \
                     + $(banner_count black_wall_banner "$SCRATCH/banner-before.json") \
                     + $(banner_count purple_wall_banner "$SCRATCH/banner-before.json") ))
    colored_after=$((magenta_after + black_after + purple_after))
    echo "after: gray_wall_banner=$gray_after magenta_wall_banner=$magenta_after" \
         "black_wall_banner=$black_after purple_wall_banner=$purple_after" \
         "(before: colored=$colored_before)"
    [ "$gray_after" = 0 ] || fail "leg A: $gray_after gray banner placeholders survived the processor"
    [ "$colored_after" -ge 1 ] || fail "leg A: no coloured banner in the census"
    [ "$colored_after" -gt "$colored_before" ] \
        || fail "leg A: coloured banners did not increase ($colored_before -> $colored_after)"
    echo "A: every gray banner placeholder became a coloured banner with its pattern layers"


    say "A: a placed chest rolls one of the carried loot tables"
    # `ctl find-block` is capped at radius 64 centred on the player's eye, and
    # at 26.4.1 the jigsaw's treasure rooms can grow far from the start piece.
    # Sweep a 3x3 grid of eye positions at the structure's elevation over both
    # the /place site and the deterministically located natural stronghold, then
    # open the first chest naming a carried loot table.
    sweep_chests() { # cx cz out-file
        local cx=$1 cz=$2 out=$3 dx dz
        for dx in -40 0 40; do
            for dz in -40 0 40; do
                ctl tp "$((cx + dx)).5 -24 $((cz + dz)).5" >/dev/null
                ctl wait 20 >/dev/null
                ctl find-block chest 64 | jq -r '.nearest[]? | .pos | @tsv' >> "$out"
            done
        done
    }
    : > "$SCRATCH/chests.tsv"
    sweep_chests "$sx" "$sz" "$SCRATCH/chests.tsv"
    # The natural start (deterministic for seed 20261105) completes all its
    # treasure rooms during world generation, unlike the fixed /place site.
    ctl tp 0 100 0 >/dev/null
    settle
    local chest_located chest_nx chest_nz
    chest_located=$(ctl command "locate structure $STRUCTURE" | chat)
    case "$chest_located" in
        "The nearest $STRUCTURE is at ["*) ;;
        *) fail "the natural stronghold does not locate for the loot check: $chest_located" ;;
    esac
    chest_nx=$(echo "$chest_located" | sed -E 's/.*\[(-?[0-9]+), ~, (-?[0-9]+)\].*/\1/')
    chest_nz=$(echo "$chest_located" | sed -E 's/.*\[(-?[0-9]+), ~, (-?[0-9]+)\].*/\2/')
    sx=$(( (chest_nx >> 4) * 16 ))
    sz=$(( (chest_nz >> 4) * 16 ))
    forceload_site
    go_to_site
    resync
    sweep_chests "$sx" "$sz" "$SCRATCH/chests.tsv"
    local chests
    chests=$(sort -u "$SCRATCH/chests.tsv")
    echo "chest search: $(printf '%s\n' "$chests" | grep -c . || true) candidate(s) across the /place and natural sites"
    echo "chest candidates: $(echo "$chests" | tr '\n' ';')"
    [ -n "$chests" ] || fail "no chest found in either stronghold site"
    # At the 0b14f8a Nightly a chest's loot table is unpacked when a player
    # opens it, not when the template places it: `ctl container` alone reads an
    # empty block entity (measured; `/data get block … LootTable` names the
    # carried table and `/loot give` rolls it). Open a carried-table chest with
    # `ctl interact` and read it like a player.
    local items=0 found=0 loot
    while read -r x y z; do
        [ -n "${x:-}" ] || continue
        loot=$(ctl command "data get block $x $y $z LootTable" | chat)
        case "$loot" in
            *"betterstrongholds:chests/"*) ;;
            *) echo "chest $x $y $z carries $loot, not a carried table"; continue ;;
        esac
        ctl tp "$((x)).5 $((y + 1)) $((z)).5" >/dev/null
        ctl wait 10 >/dev/null
        ctl interact "$x" "$y" "$z" >/dev/null 2>&1 || true
        ctl wait 5 >/dev/null
        items=$(ctl container "$x" "$y" "$z" | jq '[.slots[] | select(. != null)] | length')
        echo "ctl container $x $y $z -> $items item stack(s); table $loot"
        [ "$items" -ge 1 ] && { found=1; break; }
    done <<<"$chests"
    [ "$found" = 1 ] || fail "no carried betterstrongholds chest rolled any loot"
    echo "A: the chest holds $items stack(s) from a carried betterstrongholds:chests/* table"

    say "A: capture the placed stronghold's interior for the visual read"
    # The player stands at the chest just opened, inside a grown room: the frame
    # is the visual corroboration of the parsed brick/chest assertions above.
    SHOT_DIR=${SHOT_DIR:-$SCRATCH/shots}
    mkdir -p "$SHOT_DIR"
    ctl screenshot "$SHOT_DIR/stronghold-interior.png" >/dev/null
    echo "screenshot: $SHOT_DIR/stronghold-interior.png ($(stat -c %s "$SHOT_DIR/stronghold-interior.png") B)"

    # The ruin leg: a fresh site, a shaft of world air, one placement in it.
    sx=$((sx + 512))
    forceload_site
    go_to_site
    ruin_leg

    say "A: the bury kernel fills air around the natural stronghold (parsed block census)"
    # enhanced_terrain_adaptation is a density kernel: it runs when the world
    # GENERATES a structure start, never on a /place. Relocate from a fixed
    # position (the nearest start is then deterministic for the seed), stand at
    # it and census a 32x32x128 box. Bury only adds density, so the adapted
    # package has MORE non-air blocks in the same box than the unadapted one
    # (`ctl blocks` counts non-air blocks only).
    ctl tp 0 100 0 >/dev/null
    settle
    local natural_located natural_x natural_z census_nonair slab
    natural_located=$(ctl command "locate structure $STRUCTURE" | chat)
    echo "locate $STRUCTURE from 0 100 0 -> $natural_located"
    case "$natural_located" in
        "The nearest $STRUCTURE is at ["*) ;;
        *) fail "the natural stronghold does not locate: $natural_located" ;;
    esac
    natural_x=$(echo "$natural_located" | sed -E 's/.*\[(-?[0-9]+), ~, (-?[0-9]+)\].*/\1/')
    natural_z=$(echo "$natural_located" | sed -E 's/.*\[(-?[0-9]+), ~, (-?[0-9]+)\].*/\2/')
    # The start chunk, read with its east/south neighbours around it.
    sx=$(( (natural_x >> 4) * 16 ))
    sz=$(( (natural_z >> 4) * 16 ))
    forceload_site
    go_to_site
    resync
    : > "$SCRATCH/natural.json"
    for slab in -64 -32 0 32; do
        ctl blocks "$((sx - 8))" "$slab" "$((sz - 8))" \
                   "$((sx + 23))" "$((slab + 31))" "$((sz + 23))" >> "$SCRATCH/natural.json"
    done
    census_nonair=$(jq -s '[.[].counts | to_entries[] | .value] | add // 0' "$SCRATCH/natural.json")
    echo "natural stronghold 32x32x128 at chunk $((sx >> 4)) $((sz >> 4)): non-air=$census_nonair (MIN_NONAIR=$MIN_NONAIR)"
    NATURAL_NONAIR=$census_nonair
    [ "$census_nonair" -ge "$MIN_NONAIR" ] || fail "leg A: $census_nonair non-air blocks around the natural stronghold, fewer than MIN_NONAIR=$MIN_NONAIR (the bury kernel did not run)"
    echo "A: the bury kernel left at least $MIN_NONAIR non-air blocks in the natural stronghold's census"

    say "A: the log names no worldgen problem for our mod"
    if grep -iE 'betterstrongholds.*(missing|unknown|refus|failed|unsupported)' "$log" | grep -vi 'no sounds'; then
        fail "the log reports a worldgen problem for betterstrongholds"
    fi
    echo "A: no betterstrongholds worldgen warning"

    if [ "$SELFTEST" = 1 ]; then
        say "SELFTEST: a deliberately false assertion must fail the run"
        # Invert the ruin assertion first: the shaft is air after the rule, so
        # asserting that template blocks survived there must fail.
        echo "SELFTEST: ruin shaft non-air=$SHAFT_NONAIR; this run asserts >= 1"
        [ "$SHAFT_NONAIR" -ge 1 ] || fail "SELFTEST run: the false ruin assertion (template blocks survived in the air shaft) failed the run, as required"
        # Invert the banner assertion next: after the mapping no gray banner
        # placeholder may survive, so asserting that one IS present must fail.
        local gray_now
        gray_now=$(banner_count gray_wall_banner "$SCRATCH/banner-after.json")
        echo "SELFTEST: gray_wall_banner=$gray_now; this run asserts >= 1"
        [ "$gray_now" -ge 1 ] || fail "SELFTEST run: the false banner assertion (gray banner survived) failed the run, as required"
        # Invert the terrain assertion next: with the kernel applied the natural
        # census is at or above MIN_NONAIR, so asserting it is below must fail.
        echo "SELFTEST: natural census non-air=$NATURAL_NONAIR; this run asserts <= $((MIN_NONAIR - 1))"
        [ "$NATURAL_NONAIR" -le $((MIN_NONAIR - 1)) ] || fail "SELFTEST run: the false terrain assertion (natural non-air <= MIN_NONAIR-1) failed the run, as required"
        # Next invert the ore assertion: after the mapping no nether gold ore
        # placeholder may survive, so asserting that one IS present must fail.
        local ore_now yellow_now now
        ore_now=$(jq -r '.counts["minecraft:nether_gold_ore"] // 0' "$SCRATCH/box-after.json")
        echo "SELFTEST: nether_gold_ore=$ore_now; this run asserts >= 1"
        [ "$ore_now" -ge 1 ] || fail "SELFTEST run: the false ore assertion (nether gold survived) failed the run, as required"
        # Invert the leg assertion too: after the mapping no glass placeholder
        # may survive, so asserting that yellow glass IS present must fail.
        yellow_now=$(jq -r '.counts["minecraft:yellow_stained_glass"] // 0' "$SCRATCH/box-after.json")
        echo "SELFTEST: yellow_stained_glass=$yellow_now; this run asserts >= 1"
        [ "$yellow_now" -ge 1 ] || fail "SELFTEST run: the false leg assertion (yellow glass survived) failed the run, as required"
        now=$(jq -r '.counts["minecraft:chiseled_stone_bricks"] // 0' "$SCRATCH/box-after.json")
        echo "the placed stronghold has $now chiseled_stone_bricks; this run asserts 0"
        [ "$now" = 0 ] || fail "SELFTEST run: the false assertion (0 chiseled bricks) failed the run, as required"
        echo "SELFTEST run did not fail: the assertions are vacuous" >&2
        exit 2
    fi

    echo "$sx $sz" > "$SCRATCH/site"
    ctl quit >/dev/null 2>&1 || true
    sleep 3
    SOCK=
}

# ------------------------------------------------------------------ leg B
leg_b() {
    launch b BetterStrongholdsB
    local log=$SCRATCH/b.log
    ctl logs --lines 20000 > "$log" 2>/dev/null || true

    say "B: with the content removed the ids do not exist"
    if grep -q 'content from 1 mod(s)' "$log"; then
        fail "leg B loaded a content mod"
    fi
    echo "B: no --dev-mod in this run; locate/place refusals below prove the ids are absent"

    local located placed
    located=$(ctl command "locate structure $STRUCTURE" | chat)
    echo "locate $STRUCTURE -> $located"
    # 7ec3f5b answers "There is no structure with type ..." without the content,
    # ee172b7/26.4.1 answers "Can't find element '...' of type 'minecraft:worldgen/structure'";
    # older pins said "Could not find ...".
    case "$located" in
        "Could not find"*|"There is no structure with type"*|"Can't find element"*) ;;
        *) fail "leg B located a structure without its content: $located" ;;
    esac
    placed=$(ctl command "place structure $STRUCTURE 0 100 0" | chat)
    echo "place $STRUCTURE -> $placed"
    case "$placed" in
        *"no structure with type"*|*"Can't find element"*) ;;
        *) fail "leg B placed our structure without its content: $placed" ;;
    esac

    say "B: the ground at the same site holds none of the structure's blocks"
    local sx sz
    read -r sx sz < "$SCRATCH/site"
    forceload_site
    go_to_site
    local chiseled
    chiseled=$( { ctl blocks "$sx" -64 "$sz" "$((sx + 15))" 63 "$((sz + 15))" || echo '{}'; } \
                | jq -r '.counts["minecraft:chiseled_stone_bricks"] // 0')
    echo "without the mod, the same box holds $chiseled chiseled_stone_bricks"
    [ "$chiseled" = 0 ] || fail "leg B found $chiseled chiseled stone bricks without the content"

    say "B: the command path itself works (a vanilla structure still places)"
    local vanilla
    # Place it inside this leg's force-loaded square: the spawn chunks are not
    # loaded while the player stands at the site (the 0b14f8a engine answers
    # "That position is not loaded" for them).
    vanilla=$(ctl command "place structure minecraft:igloo $((sx + 32)) 100 $sz" | chat)
    echo "place minecraft:igloo -> $vanilla"
    case "$vanilla" in
        Generated\ structure\ \"minecraft:igloo\"*) ;;
        *) fail "the vanilla control did not place: $vanilla" ;;
    esac
    echo "B: our ids are refused and a vanilla structure still places, so the refusal is about our content"
}

if [ "$CONTROL_FAIL" = 1 ]; then
    # The fail-capable control: launch without the package and require the
    # modded assertion to fail for the right reason (the id is unknown).
    launch control BetterStrongholdsControl
    located=$(ctl command "locate structure $STRUCTURE" | chat)
    echo "locate $STRUCTURE -> $located"
    placed=$(ctl command "place structure $STRUCTURE 0 100 0" | chat)
    echo "place $STRUCTURE -> $placed"
    case "$placed" in
        *"no structure with type"*)
            fail "control: without --dev-mod $STRUCTURE is unknown ($placed), so the default run's structure is the package's" ;;
        *) fail "control: without --dev-mod the game did not report the unknown structure: $placed" ;;
    esac
fi

[ "$SELFTEST" = 1 ] && leg_a || { leg_a; leg_b; }

echo
if [ "$SELFTEST" = 1 ]; then
    echo "PASS: selftest leg completed without failing (should be impossible)"
else
    echo "PASS: betterstrongholds:stronghold locates from its carried structure set (the patched ring placement) and places; its chiseled bricks, brick walls, stairs and slabs are in the world at their own positions, a chest rolls a carried loot table, no worldgen warning is logged, and with the content removed the id is refused while a vanilla igloo still places"
fi
