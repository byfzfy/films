scoreboard players set #k np 0
execute as @e[type=!#np:not_bot,distance=..10] run scoreboard players add #k np 1
execute as @e[type=!#np:not_bot,distance=..10] at @s run function np:bots/kit_self
tellraw @s [{"text":"[Null Prison] key kit given to ","color":"green"},{"score":{"name":"#k","objective":"np"},"color":"green"},{"text":" bots within 10 blocks. They open every banner gate.","color":"green"}]
