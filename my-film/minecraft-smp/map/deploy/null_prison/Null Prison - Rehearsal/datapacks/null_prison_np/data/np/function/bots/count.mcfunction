scoreboard players set #k np 0
execute in minecraft:overworld as @e[tag=np_kit] run scoreboard players add #k np 1
tellraw @s [{"text":"kitted bots loaded: "},{"score":{"name":"#k","objective":"np"}}]
