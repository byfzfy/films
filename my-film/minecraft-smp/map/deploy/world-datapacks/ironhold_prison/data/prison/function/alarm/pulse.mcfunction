execute store result score #a pk run scoreboard players get #t pk
scoreboard players operation #a pk %= #twenty pk
execute if score #a pk matches 0 run setblock -62 98 -64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock -66 98 -64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock -62 98 64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock -66 98 64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock 66 98 -64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock 62 98 -64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock 66 98 64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock 62 98 64 minecraft:redstone_block
execute if score #a pk matches 0 run setblock 3 112 21 minecraft:redstone_block
execute if score #a pk matches 0 run setblock -3 112 15 minecraft:redstone_block
execute if score #a pk matches 10 run setblock -62 98 -64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock -66 98 -64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock -62 98 64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock -66 98 64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock 66 98 -64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock 62 98 -64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock 66 98 64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock 62 98 64 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock 3 112 21 minecraft:polished_blackstone_bricks
execute if score #a pk matches 10 run setblock -3 112 15 minecraft:polished_blackstone_bricks
execute if score #a pk matches 0 as @a at @s run playsound minecraft:block.bell.use block @s ~ ~ ~ 0.6 0.5
