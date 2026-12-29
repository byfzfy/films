scoreboard players add #t pk 1
tag @e[tag=pk_cell] remove pk_cell
tag @e[tag=pk_block] remove pk_block
tag @e[tag=pk_armory] remove pk_armory
tag @e[tag=pk_vault] remove pk_vault
tag @e[tag=pk_exit] remove pk_exit
tag @e[tag=pk_master] remove pk_master
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"cell"}] run tag @s add pk_cell
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"block"}] run tag @s add pk_block
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"armory"}] run tag @s add pk_armory
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"vault"}] run tag @s add pk_vault
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"exit"}] run tag @s add pk_exit
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"master"}] run tag @s add pk_cell
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"master"}] run tag @s add pk_block
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"master"}] run tag @s add pk_armory
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"master"}] run tag @s add pk_vault
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"master"}] run tag @s add pk_exit
execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{pkey:"master"}] run tag @s add pk_master
execute in minecraft:map_ironhold_prison run function prison:world
