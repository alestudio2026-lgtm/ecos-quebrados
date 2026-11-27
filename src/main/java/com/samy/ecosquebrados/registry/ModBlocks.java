package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.block.*;
import com.samy.ecosquebrados.worldgen.ModTreeGrowers;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockSetType;
import net.minecraft.world.level.block.state.properties.WoodType;
import net.minecraft.world.level.material.MapColor;
import net.minecraft.world.level.material.PushReaction;
import net.neoforged.neoforge.registries.DeferredBlock;
import net.neoforged.neoforge.registries.DeferredRegister;

import java.util.ArrayList;
import java.util.List;
import java.util.function.Supplier;

public class ModBlocks {
    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(EcosQuebrados.MODID);

    /** Bloques en orden, para la pestana creativa. */
    public static final List<DeferredBlock<? extends Block>> CREATIVE_ORDER = new ArrayList<>();

    // ===================== PLATA LUNAR =====================
    public static final DeferredBlock<Block> SILVER_ORE = reg("silver_ore",
            () -> new DropExperienceBlock(net.minecraft.util.valueproviders.ConstantInt.of(0), BlockBehaviour.Properties.ofFullCopy(Blocks.IRON_ORE).mapColor(MapColor.STONE)));
    public static final DeferredBlock<Block> DEEPSLATE_SILVER_ORE = reg("deepslate_silver_ore",
            () -> new DropExperienceBlock(net.minecraft.util.valueproviders.ConstantInt.of(0), BlockBehaviour.Properties.ofFullCopy(Blocks.DEEPSLATE_IRON_ORE)));
    public static final DeferredBlock<Block> RAW_SILVER_BLOCK = reg("raw_silver_block",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.RAW_IRON_BLOCK).mapColor(MapColor.METAL)));
    public static final DeferredBlock<Block> SILVER_BLOCK = reg("silver_block",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.IRON_BLOCK).mapColor(MapColor.METAL)));

    // ===================== MADERA DE CENIZA =====================
    public static final DeferredBlock<Block> ASH_LOG = reg("ash_log", () -> new RotatedPillarBlock(wood(Blocks.OAK_LOG)));
    public static final DeferredBlock<Block> ASH_WOOD = reg("ash_wood", () -> new RotatedPillarBlock(wood(Blocks.OAK_WOOD)));
    public static final DeferredBlock<Block> STRIPPED_ASH_LOG = reg("stripped_ash_log", () -> new RotatedPillarBlock(wood(Blocks.STRIPPED_OAK_LOG)));
    public static final DeferredBlock<Block> STRIPPED_ASH_WOOD = reg("stripped_ash_wood", () -> new RotatedPillarBlock(wood(Blocks.STRIPPED_OAK_WOOD)));
    public static final DeferredBlock<Block> ASH_PLANKS = reg("ash_planks", () -> new Block(wood(Blocks.OAK_PLANKS)));
    public static final DeferredBlock<Block> ASH_STAIRS = reg("ash_stairs", () -> new StairBlock(ModBlocks.ASH_PLANKS.get().defaultBlockState(), wood(Blocks.OAK_STAIRS)));
    public static final DeferredBlock<Block> ASH_SLAB = reg("ash_slab", () -> new SlabBlock(wood(Blocks.OAK_SLAB)));
    public static final DeferredBlock<Block> ASH_FENCE = reg("ash_fence", () -> new FenceBlock(wood(Blocks.OAK_FENCE)));
    public static final DeferredBlock<Block> ASH_FENCE_GATE = reg("ash_fence_gate", () -> new FenceGateBlock(WoodType.DARK_OAK, wood(Blocks.OAK_FENCE_GATE)));
    public static final DeferredBlock<Block> ASH_DOOR = reg("ash_door", () -> new DoorBlock(BlockSetType.DARK_OAK, wood(Blocks.OAK_DOOR)));
    public static final DeferredBlock<Block> ASH_TRAPDOOR = reg("ash_trapdoor", () -> new TrapDoorBlock(BlockSetType.DARK_OAK, wood(Blocks.OAK_TRAPDOOR)));
    public static final DeferredBlock<Block> ASH_BUTTON = reg("ash_button", () -> new ButtonBlock(BlockSetType.DARK_OAK, 30, wood(Blocks.OAK_BUTTON)));
    public static final DeferredBlock<Block> ASH_PRESSURE_PLATE = reg("ash_pressure_plate", () -> new PressurePlateBlock(BlockSetType.DARK_OAK, wood(Blocks.OAK_PRESSURE_PLATE)));
    public static final DeferredBlock<Block> ASH_LEAVES = reg("ash_leaves", () -> new AshLeavesBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.OAK_LEAVES).mapColor(MapColor.COLOR_LIGHT_GRAY)));
    public static final DeferredBlock<Block> ASH_SAPLING = reg("ash_sapling", () -> new SaplingBlock(ModTreeGrowers.ASH, BlockBehaviour.Properties.ofFullCopy(Blocks.OAK_SAPLING)));
    public static final DeferredBlock<Block> POTTED_ASH_SAPLING = BLOCKS.register("potted_ash_sapling",
            () -> new FlowerPotBlock(() -> (FlowerPotBlock) Blocks.FLOWER_POT, ModBlocks.ASH_SAPLING, BlockBehaviour.Properties.ofFullCopy(Blocks.POTTED_OAK_SAPLING)));

    // ===================== PIZARRA SOMBRIA =====================
    public static final DeferredBlock<Block> SHADOW_SLATE = reg("shadow_slate", () -> new Block(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_STAIRS = reg("shadow_slate_stairs", () -> new StairBlock(ModBlocks.SHADOW_SLATE.get().defaultBlockState(), slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_SLAB = reg("shadow_slate_slab", () -> new SlabBlock(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_WALL = reg("shadow_slate_wall", () -> new WallBlock(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_BRICKS = reg("shadow_slate_bricks", () -> new Block(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_BRICK_STAIRS = reg("shadow_slate_brick_stairs", () -> new StairBlock(ModBlocks.SHADOW_SLATE_BRICKS.get().defaultBlockState(), slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_BRICK_SLAB = reg("shadow_slate_brick_slab", () -> new SlabBlock(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_BRICK_WALL = reg("shadow_slate_brick_wall", () -> new WallBlock(slate()));
    public static final DeferredBlock<Block> CRACKED_SHADOW_SLATE_BRICKS = reg("cracked_shadow_slate_bricks", () -> new Block(slate()));
    public static final DeferredBlock<Block> CHISELED_SHADOW_SLATE = reg("chiseled_shadow_slate", () -> new Block(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_PILLAR = reg("shadow_slate_pillar", () -> new RotatedPillarBlock(slate()));
    public static final DeferredBlock<Block> SHADOW_SLATE_TILES = reg("shadow_slate_tiles", () -> new Block(slate()));

    // ===================== MARMOL PALIDO =====================
    public static final DeferredBlock<Block> PALE_MARBLE = reg("pale_marble", () -> new Block(marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_STAIRS = reg("pale_marble_stairs", () -> new StairBlock(ModBlocks.PALE_MARBLE.get().defaultBlockState(), marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_SLAB = reg("pale_marble_slab", () -> new SlabBlock(marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_WALL = reg("pale_marble_wall", () -> new WallBlock(marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_BRICKS = reg("pale_marble_bricks", () -> new Block(marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_BRICK_STAIRS = reg("pale_marble_brick_stairs", () -> new StairBlock(ModBlocks.PALE_MARBLE_BRICKS.get().defaultBlockState(), marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_BRICK_SLAB = reg("pale_marble_brick_slab", () -> new SlabBlock(marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_BRICK_WALL = reg("pale_marble_brick_wall", () -> new WallBlock(marble()));
    public static final DeferredBlock<Block> CHISELED_PALE_MARBLE = reg("chiseled_pale_marble", () -> new Block(marble()));
    public static final DeferredBlock<Block> PALE_MARBLE_PILLAR = reg("pale_marble_pillar", () -> new RotatedPillarBlock(marble()));

    // ===================== DECORACION =====================
    public static final DeferredBlock<Block> CRYSTAL_LANTERN = reg("crystal_lantern",
            () -> new LanternBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.SOUL_LANTERN).lightLevel(s -> 14)));
    public static final DeferredBlock<Block> SILVER_CHAIN = reg("silver_chain",
            () -> new ChainBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.CHAIN)));
    public static final DeferredBlock<Block> WROUGHT_IRON_BARS = reg("wrought_iron_bars",
            () -> new IronBarsBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.IRON_BARS)));
    public static final DeferredBlock<Block> BRAZIER = reg("brazier",
            () -> new BrazierBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.IRON_BLOCK).strength(3.0f).noOcclusion().lightLevel(s -> 15)));
    public static final DeferredBlock<Block> CANDELABRA = reg("candelabra",
            () -> new CandelabraBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.IRON_BARS).noOcclusion().noCollission().lightLevel(s -> 12).pushReaction(PushReaction.DESTROY)));
    public static final DeferredBlock<Block> ARCANE_BOOKSHELF = reg("arcane_bookshelf",
            () -> new ArcaneBookshelfBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.BOOKSHELF).mapColor(MapColor.COLOR_PURPLE)));
    public static final DeferredBlock<Block> GARGOYLE_STATUE = reg("gargoyle_statue",
            () -> new GargoyleStatueBlock(slate().noOcclusion()));
    public static final DeferredBlock<Block> FUNERARY_URN = reg("funerary_urn",
            () -> new UrnBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.DECORATED_POT).noOcclusion()));
    public static final DeferredBlock<Block> VIGIL_STAINED_GLASS = reg("vigil_stained_glass",
            () -> new TransparentBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.PURPLE_STAINED_GLASS)));
    public static final DeferredBlock<Block> VIGIL_STAINED_GLASS_PANE = reg("vigil_stained_glass_pane",
            () -> new IronBarsBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.PURPLE_STAINED_GLASS_PANE)));
    public static final DeferredBlock<Block> STONE_BENCH = reg("stone_bench",
            () -> new BenchBlock(slate().noOcclusion()));
    public static final DeferredBlock<Block> ASHEN_TAPESTRY = reg("ashen_tapestry",
            () -> new TapestryBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.GRAY_WOOL).noCollission().noOcclusion()));

    // ===================== NATURALEZA =====================
    public static final DeferredBlock<Block> ECHO_FLOWER = reg("echo_flower",
            () -> new FlowerBlock(MobEffects.NIGHT_VISION, 5.0f, BlockBehaviour.Properties.ofFullCopy(Blocks.POPPY).lightLevel(s -> 5)));
    public static final DeferredBlock<Block> POTTED_ECHO_FLOWER = BLOCKS.register("potted_echo_flower",
            () -> new FlowerPotBlock(() -> (FlowerPotBlock) Blocks.FLOWER_POT, ModBlocks.ECHO_FLOWER, BlockBehaviour.Properties.ofFullCopy(Blocks.POTTED_POPPY).lightLevel(s -> 5)));
    public static final DeferredBlock<Block> WITHERED_GRASS = reg("withered_grass",
            () -> new WitheredGrassBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.SHORT_GRASS).mapColor(MapColor.COLOR_GRAY)));
    public static final DeferredBlock<Block> ASH_BERRY_BUSH = BLOCKS.register("ash_berry_bush",
            () -> new AshBerryBushBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.SWEET_BERRY_BUSH)));
    public static final DeferredBlock<Block> ASHEN_SOIL = reg("ashen_soil",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.COARSE_DIRT).mapColor(MapColor.COLOR_GRAY)));


    // ===================== FASE 2: LUMEN =====================
    public static final DeferredBlock<Block> CORRUPTED_STONE = reg("corrupted_stone",
            () -> new CorruptedStoneBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.DEEPSLATE).mapColor(MapColor.COLOR_RED).lightLevel(s -> 2)));
    public static final DeferredBlock<Block> CORRUPTED_LUMEN_BLOCK = reg("corrupted_lumen_block",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.AMETHYST_BLOCK).mapColor(MapColor.COLOR_RED).lightLevel(s -> 6)));
    public static final DeferredBlock<Block> BUDDING_CORRUPTED_LUMEN = reg("budding_corrupted_lumen",
            () -> new BuddingLumenBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.BUDDING_AMETHYST).mapColor(MapColor.COLOR_RED).lightLevel(s -> 7)));
    public static final DeferredBlock<Block> SMALL_CORRUPTED_LUMEN_BUD = reg("small_corrupted_lumen_bud",
            () -> new AmethystClusterBlock(3.0f, 4.0f, BlockBehaviour.Properties.ofFullCopy(Blocks.SMALL_AMETHYST_BUD).mapColor(MapColor.COLOR_RED).lightLevel(s -> 2)));
    public static final DeferredBlock<Block> CORRUPTED_LUMEN_CLUSTER = reg("corrupted_lumen_cluster",
            () -> new AmethystClusterBlock(7.0f, 3.0f, BlockBehaviour.Properties.ofFullCopy(Blocks.AMETHYST_CLUSTER).mapColor(MapColor.COLOR_RED).lightLevel(s -> 6)));
    public static final DeferredBlock<Block> LUMEN_CRYSTAL_BLOCK = reg("lumen_crystal_block",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.AMETHYST_BLOCK).mapColor(MapColor.COLOR_LIGHT_BLUE).lightLevel(s -> 12)));
    public static final DeferredBlock<Block> LUMEN_LAMP = reg("lumen_lamp",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.SEA_LANTERN).mapColor(MapColor.COLOR_PURPLE).lightLevel(s -> 15)));
    public static final DeferredBlock<Block> UMBRAL_MUSHROOM = reg("umbral_mushroom",
            () -> new UmbralMushroomBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.BROWN_MUSHROOM).lightLevel(s -> 8).mapColor(MapColor.COLOR_PURPLE)));
    public static final DeferredBlock<Block> VIGIL_ALTAR = reg("vigil_altar",
            () -> new VigilAltarBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.CALCITE).strength(3.0f, 9.0f).noOcclusion().lightLevel(s -> 7)));

    // ===================== FASE 3 =====================
    public static final DeferredBlock<Block> SILVERSMITH_TABLE = reg("silversmith_table",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.SMITHING_TABLE)));
    public static final DeferredBlock<Block> SUMMONING_PEDESTAL = reg("summoning_pedestal",
            () -> new SummoningPedestalBlock(BlockBehaviour.Properties.ofFullCopy(Blocks.DEEPSLATE_BRICKS).strength(50.0f, 1200.0f).noOcclusion().lightLevel(s -> 5)));
    public static final DeferredBlock<Block> UMBRAL_BLOCK = reg("umbral_block",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.NETHERITE_BLOCK).strength(25.0f, 600.0f).mapColor(MapColor.COLOR_BLACK)));

    // ===================== FASE 4: VELO QUEBRADO =====================
    public static final DeferredBlock<Block> VEIL_STONE = reg("veil_stone",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.END_STONE).mapColor(MapColor.COLOR_PURPLE)));
    public static final DeferredBlock<Block> VEIL_MOSS = reg("veil_moss",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.END_STONE).mapColor(MapColor.COLOR_MAGENTA).lightLevel(s -> 3)));
    public static final DeferredBlock<Block> VEIL_STONE_BRICKS = reg("veil_stone_bricks",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.END_STONE_BRICKS).mapColor(MapColor.COLOR_PURPLE)));
    public static final DeferredBlock<Block> ECLIPSIUM_ORE = reg("eclipsium_ore",
            () -> new DropExperienceBlock(net.minecraft.util.valueproviders.UniformInt.of(4, 8), BlockBehaviour.Properties.ofFullCopy(Blocks.ANCIENT_DEBRIS).lightLevel(s -> 4)));
    public static final DeferredBlock<Block> ECLIPSIUM_BLOCK = reg("eclipsium_block",
            () -> new Block(BlockBehaviour.Properties.ofFullCopy(Blocks.NETHERITE_BLOCK).mapColor(MapColor.COLOR_PURPLE).lightLevel(s -> 6)));

    // ---------------------------------------------------------------

    private static <B extends Block> DeferredBlock<B> reg(String name, Supplier<B> sup) {
        DeferredBlock<B> block = BLOCKS.register(name, sup);
        ModItems.ITEMS.register(name, () -> new BlockItem(block.get(), new Item.Properties()));
        CREATIVE_ORDER.add(block);
        return block;
    }

    private static BlockBehaviour.Properties wood(Block base) {
        return BlockBehaviour.Properties.ofFullCopy(base).mapColor(MapColor.COLOR_GRAY);
    }

    private static BlockBehaviour.Properties slate() {
        return BlockBehaviour.Properties.ofFullCopy(Blocks.DEEPSLATE_BRICKS).mapColor(MapColor.COLOR_BLACK);
    }

    private static BlockBehaviour.Properties marble() {
        return BlockBehaviour.Properties.ofFullCopy(Blocks.CALCITE).strength(1.5f, 6.0f).mapColor(MapColor.QUARTZ);
    }

    public static void registerFlammability() {
        FireBlock fire = (FireBlock) Blocks.FIRE;
        fire.setFlammable(ASH_LOG.get(), 5, 5);
        fire.setFlammable(ASH_WOOD.get(), 5, 5);
        fire.setFlammable(STRIPPED_ASH_LOG.get(), 5, 5);
        fire.setFlammable(STRIPPED_ASH_WOOD.get(), 5, 5);
        fire.setFlammable(ASH_PLANKS.get(), 5, 20);
        fire.setFlammable(ASH_STAIRS.get(), 5, 20);
        fire.setFlammable(ASH_SLAB.get(), 5, 20);
        fire.setFlammable(ASH_FENCE.get(), 5, 20);
        fire.setFlammable(ASH_FENCE_GATE.get(), 5, 20);
        fire.setFlammable(ASH_LEAVES.get(), 30, 60);
        fire.setFlammable(ARCANE_BOOKSHELF.get(), 30, 20);
        fire.setFlammable(ASHEN_TAPESTRY.get(), 30, 60);
        fire.setFlammable(WITHERED_GRASS.get(), 60, 100);
        ((FlowerPotBlock) Blocks.FLOWER_POT).addPlant(ASH_SAPLING.getId(), POTTED_ASH_SAPLING);
        ((FlowerPotBlock) Blocks.FLOWER_POT).addPlant(ECHO_FLOWER.getId(), POTTED_ECHO_FLOWER);
    }
}
