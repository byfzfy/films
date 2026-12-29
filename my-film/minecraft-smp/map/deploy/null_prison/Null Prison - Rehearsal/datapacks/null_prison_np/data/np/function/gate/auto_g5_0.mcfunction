item replace block 10000722 111 10000105 container.0 with minecraft:red_banner[minecraft:custom_name={text:"Exit Key",color:"red",italic:false},minecraft:custom_data={nkey:"exit"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"black"},{pattern:"minecraft:skull",color:"black"}],minecraft:lore=[{text:"Gates G5 + G2: the west tunnel out",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
setblock 10000723 111 10000105 minecraft:polished_blackstone_button[face=wall,facing=east,powered=true]
playsound minecraft:block.stone_button.click_on block @a 10000723.5 110 10000105.5 1 1
scoreboard players set #cd_g5 np 40
scoreboard players set #side_g5 np 0
