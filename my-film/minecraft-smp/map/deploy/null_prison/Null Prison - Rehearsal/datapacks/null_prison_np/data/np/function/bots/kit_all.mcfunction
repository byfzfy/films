scoreboard players set #k np 0
execute in minecraft:overworld as @e[type=!#np:not_bot] run scoreboard players add #k np 1
execute in minecraft:overworld as @e[type=!#np:not_bot] at @s run function np:bots/kit_self
tellraw @s [{"text":"[Null Prison] key kit given to ","color":"green"},{"score":{"name":"#k","objective":"np"},"color":"green"},{"text":" bots in loaded chunks.","color":"green"}]
