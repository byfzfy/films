item replace block 10000879 111 10000132 container.0 with minecraft:gray_banner[minecraft:custom_name={text:"Block Key",color:"dark_gray",italic:false},minecraft:custom_data={nkey:"block"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"black"},{pattern:"minecraft:cross",color:"light_gray"}],minecraft:lore=[{text:"Gates G4 + G6: side passages",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
setblock 10000879 111 10000131 minecraft:polished_blackstone_button[face=wall,facing=north,powered=true]
playsound minecraft:block.stone_button.click_on block @a 10000879.5 110 10000131.5 1 1
scoreboard players set #cd_g6 np 40
scoreboard players set #side_g6 np 1
