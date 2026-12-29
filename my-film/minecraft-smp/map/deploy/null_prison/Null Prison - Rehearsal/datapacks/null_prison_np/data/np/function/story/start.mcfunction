tag @a remove np_hero
tag @s add np_hero
tag @s add np_manual
gamemode adventure @s
clear @s
effect clear @s
execute in minecraft:overworld run tp @s 10000902.5 110 9999950.5 -90 0
function np:rec/hero_cell_close
execute in minecraft:overworld run kill @e[type=item,tag=np_story]
scoreboard players set #beat np 1
scoreboard players set #bt np 0
tellraw @a {text:"[Null Prison] story started - just play, the beats trigger by themselves.",color:"dark_gray"}
