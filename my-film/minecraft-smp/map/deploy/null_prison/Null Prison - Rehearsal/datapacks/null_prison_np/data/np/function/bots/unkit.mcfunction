item replace entity @e[tag=np_kit,distance=..10] weapon.mainhand with minecraft:air
item replace entity @e[tag=np_kit,distance=..10] weapon.offhand with minecraft:air
tag @e[tag=np_kit,distance=..10] add np_nokit
tag @e[tag=np_kit_cell,distance=..10] remove np_kit_cell
tag @e[tag=np_kit,distance=..10] remove np_kit
tellraw @s {text:"Key kits taken from bots within 10 blocks.",color:"gray"}
