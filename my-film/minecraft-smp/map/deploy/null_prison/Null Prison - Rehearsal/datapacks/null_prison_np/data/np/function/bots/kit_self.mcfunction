tag @s add np_kit
tag @s remove np_nokit
item replace entity @s weapon.mainhand with minecraft:gray_banner[minecraft:custom_name={text:"Block Key",color:"dark_gray",italic:false},minecraft:custom_data={nkey:"block"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"black"},{pattern:"minecraft:cross",color:"light_gray"}],minecraft:lore=[{text:"Gates G4 + G6: side passages",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
item replace entity @s weapon.offhand with minecraft:light_gray_banner[minecraft:custom_name={text:"Cell Key",color:"gray",italic:false},minecraft:custom_data={nkey:"cell"},minecraft:banner_patterns=[{pattern:"minecraft:border",color:"black"},{pattern:"minecraft:stripe_center",color:"black"}],minecraft:lore=[{text:"Opens cell doors (flips the lever)",color:"gray",italic:false},{text:"Null Prison",color:"dark_gray",italic:false}]]
data merge entity @s[type=!armor_stand] {PersistenceRequired:1b}
particle minecraft:happy_villager ~ ~1.5 ~ 0.3 0.4 0.3 0 8
