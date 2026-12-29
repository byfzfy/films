gamemode spectator @s
execute in minecraft:map_ironhold_prison run tp @s 36 46.5 -5 -90 0
tellraw @s {"text":"[cam] vault_door_reveal: Inside the vault facing the door: the door opens column by column toward camera.","color":"gray"}
