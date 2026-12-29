item replace block 10000765 111 10000146 container.0 with minecraft:black_banner[minecraft:custom_name={text:"Armory Key",color:"dark_red",italic:false},minecraft:custom_data={nkey:"armory"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"red"},{pattern:"minecraft:flower",color:"red"}],minecraft:lore=[{text:"Gates G7 + G8: the armory (lock is inside)",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
setblock 10000765 111 10000147 minecraft:polished_blackstone_button[face=wall,facing=south,powered=true]
playsound minecraft:block.stone_button.click_on block @a 10000765.5 110 10000147.5 1 1
scoreboard players set #cd_g7 np 40
scoreboard players set #side_g7 np 1
