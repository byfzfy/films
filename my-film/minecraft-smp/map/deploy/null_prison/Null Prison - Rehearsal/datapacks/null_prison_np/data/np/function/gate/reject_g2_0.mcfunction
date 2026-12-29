summon item 10000760.5 110.2 9999988.5 {Item:{id:"minecraft:stone",count:1},PickupDelay:10,Tags:["np_new"]}
data modify entity @e[type=item,tag=np_new,limit=1] Item set from block 10000760 111 9999987 Items[0]
tag @e[tag=np_new] remove np_new
data remove block 10000760 111 9999987 Items[0]
playsound minecraft:block.iron_door.close block @a 10000760.5 110 9999988.5 1 0.6
execute positioned 10000760.5 110 9999988.5 run title @a[distance=..6] actionbar {text:"This lock needs the Exit Key",color:"red"}
