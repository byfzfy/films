summon item 10000761.5 110.2 10000147.5 {Item:{id:"minecraft:stone",count:1},PickupDelay:10,Tags:["np_new"]}
data modify entity @e[type=item,tag=np_new,limit=1] Item set from block 10000761 111 10000146 Items[0]
tag @e[tag=np_new] remove np_new
data remove block 10000761 111 10000146 Items[0]
playsound minecraft:block.iron_door.close block @a 10000761.5 110 10000147.5 1 0.6
execute positioned 10000761.5 110 10000147.5 run title @a[distance=..6] actionbar {text:"This lock needs the Armory Key",color:"dark_red"}
