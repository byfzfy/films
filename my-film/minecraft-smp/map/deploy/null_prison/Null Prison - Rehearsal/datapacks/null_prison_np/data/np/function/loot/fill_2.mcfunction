execute in minecraft:overworld run data remove block 10001412 106 10000020 Items
execute in minecraft:overworld store success score #s np run data modify block 10001412 106 10000020 Items set value [{Slot: 0b, id: "minecraft:item_frame", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001482 11 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001482 11 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001482 12 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001482 12 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001483 11 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001483 11 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001484 11 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001484 11 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001522 11 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001522 11 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001522 12 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001522 12 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001523 11 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001523 11 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run data remove block 10001524 11 9999983 Items
execute in minecraft:overworld store success score #s np run data modify block 10001524 11 9999983 Items set value [{Slot: 0b, id: "minecraft:book", count: 1}, {Slot: 1b, id: "minecraft:book", count: 1}, {Slot: 2b, id: "minecraft:book", count: 1}, {Slot: 3b, id: "minecraft:book", count: 1}, {Slot: 4b, id: "minecraft:book", count: 1}, {Slot: 5b, id: "minecraft:book", count: 1}]
scoreboard players operation #restored np += #s np
execute in minecraft:overworld run forceload remove 10001412 9999983 10001524 10000020
function np:loot/done
