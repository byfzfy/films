item replace block 10000796 111 10000011 container.0 with minecraft:brown_banner[minecraft:custom_name={text:"Warden Key",color:"gold",italic:false},minecraft:custom_data={nkey:"warden"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"yellow"},{pattern:"minecraft:circle",color:"yellow"}],minecraft:lore=[{text:"Gates G1 + G3: the warden's wing",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
setblock 10000796 111 10000012 minecraft:polished_blackstone_button[face=wall,facing=south,powered=true]
playsound minecraft:block.stone_button.click_on block @a 10000796.5 110 10000012.5 1 1
scoreboard players set #cd_g3 np 40
scoreboard players set #side_g3 np 0
