item replace block 10000760 111 9999987 container.0 with minecraft:red_banner[minecraft:custom_name={text:"Exit Key",color:"red",italic:false},minecraft:custom_data={nkey:"exit"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"black"},{pattern:"minecraft:skull",color:"black"}],minecraft:lore=[{text:"Gates G5 + G2: the west tunnel out",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
setblock 10000760 111 9999988 minecraft:polished_blackstone_button[face=wall,facing=south,powered=true]
playsound minecraft:block.stone_button.click_on block @a 10000760.5 110 9999988.5 1 1
scoreboard players set #cd_g2 np 40
scoreboard players set #side_g2 np 0
