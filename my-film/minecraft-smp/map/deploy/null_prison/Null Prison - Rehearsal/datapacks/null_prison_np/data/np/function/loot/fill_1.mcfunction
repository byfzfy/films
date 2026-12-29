execute in minecraft:overworld run data remove block 10001403 110 10000022 Items
execute in minecraft:overworld store success score #s np run data modify block 10001403 110 10000022 Items set value [{Slot: 0b, id: "minecraft:item_frame", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001404 110 10000031 Items
execute in minecraft:overworld store success score #s np run data modify block 10001404 110 10000031 Items set value [{Slot: 0b, id: "minecraft:item_frame", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run forceload remove 10001403 10000022 10001404 10000031
schedule function np:loot/load_2 2t
