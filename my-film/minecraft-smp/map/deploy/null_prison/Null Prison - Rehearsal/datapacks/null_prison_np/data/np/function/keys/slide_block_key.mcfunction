execute in minecraft:overworld run summon item 10000902.5 110 9999950.5 {Item:{id:"minecraft:gray_banner",count:1},Tags:["np_slide","np_keep"],Motion:[-0.18d,0.05d,0.0d]}
execute in minecraft:overworld run data modify entity @e[type=item,tag=np_slide,limit=1] Item set value {id:"minecraft:gray_banner",count:1}
execute in minecraft:overworld run item replace entity @e[type=item,tag=np_slide,limit=1] contents with minecraft:gray_banner[minecraft:custom_name={text:"Block Key",color:"dark_gray",italic:false},minecraft:custom_data={nkey:"block"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"black"},{pattern:"minecraft:cross",color:"light_gray"}],minecraft:lore=[{text:"Gates G4 + G6: side passages",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
execute in minecraft:overworld run tag @e[tag=np_slide] remove np_slide
execute in minecraft:overworld run playsound minecraft:item.armor.equip_leather block @a 10000902.5 110 9999950.5 1 0.8
