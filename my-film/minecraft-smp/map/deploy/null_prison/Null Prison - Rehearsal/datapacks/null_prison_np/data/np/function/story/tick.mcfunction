scoreboard players add #bt np 1
execute if score #beat np matches 1 if score #bt np matches 60 run title @a[tag=np_hero] title {"text":"NULL PRISON","color":"dark_red"}
execute if score #beat np matches 1 if score #bt np matches 60 run title @a[tag=np_hero] subtitle {"text":"Day 1","color":"gray"}
execute if score #beat np matches 1 if score #bt np matches 200 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Psst. New guy. Over here. The wall.","color":"white"}]
execute if score #beat np matches 1 if score #bt np matches 260 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Nobody gets out of Null Prison.","color":"white"}]
execute if score #beat np matches 1 if score #bt np matches 320 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"...unless they listen to me. Call me Rook.","color":"white"}]
execute if score #beat np matches 1 if score #bt np matches 400 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Check under your door.","color":"white"}]
execute if score #beat np matches 1 if score #bt np matches 400 run function np:keys/slide_cell_key
execute if score #beat np matches 1 if score #bt np matches 401 run function np:story/next_2
execute if score #beat np matches 2 positioned 10000908.5 110 9999950.5 if entity @a[tag=np_hero,distance=..2] run function np:story/next_3
execute if score #beat np matches 3 if score #bt np matches 20 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"You're out. Don't run, guards notice running.","color":"white"}]
execute if score #beat np matches 3 if score #bt np matches 80 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Walkway south, then the big tunnel west. I left you a present.","color":"white"}]
execute if score #beat np matches 3 if score #bt np matches 81.. positioned 10000838.5 110 10000086.5 if entity @a[tag=np_hero,distance=..24] run function np:story/next_4
execute if score #beat np matches 4 if score #bt np matches 1 run execute in minecraft:overworld run summon item 10000838.5 110.2 10000086.5 {Item:{id:"minecraft:brown_banner",count:1},Age:-32768s,Glowing:1b,Tags:["np_story","np_keep","np_new"]}
execute if score #beat np matches 4 if score #bt np matches 1 run execute in minecraft:overworld run item replace entity @e[type=item,tag=np_new,limit=1] contents with minecraft:brown_banner[minecraft:custom_name={text:"Warden Key",color:"gold",italic:false},minecraft:custom_data={nkey:"warden"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"yellow"},{pattern:"minecraft:circle",color:"yellow"}],minecraft:lore=[{text:"Gates G1 + G3: the warden's wing",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
execute if score #beat np matches 4 if score #bt np matches 1 run execute in minecraft:overworld run tag @e[tag=np_new] remove np_new
execute if score #beat np matches 4 if score #bt np matches 2.. positioned 10000838.5 110 10000086.5 if entity @a[tag=np_hero,distance=..3] run function np:story/next_5
execute if score #beat np matches 5 if score #bt np matches 1 run execute as @a[tag=np_hero] unless items entity @s container.* *[minecraft:custom_data~{nkey:"warden"}] run give @s minecraft:brown_banner[minecraft:custom_name={text:"Warden Key",color:"gold",italic:false},minecraft:custom_data={nkey:"warden"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"yellow"},{pattern:"minecraft:circle",color:"yellow"}],minecraft:lore=[{text:"Gates G1 + G3: the warden's wing",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
execute if score #beat np matches 5 if score #bt np matches 10 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"The warden's own key. Gate three, north side.","color":"white"}]
execute if score #beat np matches 5 if score #bt np matches 10.. positioned 10000796.5 110 10000012.5 if entity @a[tag=np_hero,distance=..4] run function np:story/next_6
execute if score #beat np matches 6 if score #bt np matches 10 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Banner in the slot. Then the button.","color":"white"}]
execute if score #beat np matches 6 positioned 10000821.5 112 9999913.5 if entity @a[tag=np_hero,distance=..4] run function np:story/next_7
execute if score #beat np matches 7 if score #bt np matches 10 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"The red banner. That one is your way out.","color":"white"}]
execute if score #beat np matches 7 if score #bt np matches 70 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Gate five. All the way west. Go.","color":"white"}]
execute if score #beat np matches 7 if score #bt np matches 70.. positioned 10000723.5 110 10000105.5 if entity @a[tag=np_hero,distance=..4] run function np:story/next_8
execute if score #beat np matches 8 if score #bt np matches 10 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Almost there. Don't look back.","color":"white"}]
execute if score #beat np matches 8 positioned 10000721.5 110 10000119.5 if entity @a[tag=np_hero,distance=..3] run function np:story/next_9
execute if score #beat np matches 9 if score #bt np matches 1 run function np:rec/alarm
execute if score #beat np matches 9 if score #bt np matches 40 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Thank you for testing my locks, Subject 47.","color":"white"}]
execute if score #beat np matches 9 if score #bt np matches 60 run execute in minecraft:overworld if block 10000724 111 10000107 minecraft:air run function np:gate/auto_g5_0
execute if score #beat np matches 9 if score #bt np matches 100 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"Every prisoner who trusted Rook... is still here.","color":"white"}]
execute if score #beat np matches 9 if score #bt np matches 100.. positioned 10000640.5 110 10000065.5 if entity @a[tag=np_hero,distance=..6] run function np:story/next_10
execute if score #beat np matches 10 if score #bt np matches 20 run tellraw @a [{"text":"<Rook> ","color":"gray"},{"text":"You didn't escape. You reached floor two.","color":"white"}]
execute if score #beat np matches 10 if score #bt np matches 80 run title @a[tag=np_hero] title {"text":"TO BE CONTINUED","color":"white"}
execute if score #beat np matches 10 if score #bt np matches 80 run title @a[tag=np_hero] subtitle {"text":"Null Prison - Episode 2","color":"dark_red"}
execute if score #beat np matches 10 if score #bt np matches 200 run scoreboard players set #beat np 0
