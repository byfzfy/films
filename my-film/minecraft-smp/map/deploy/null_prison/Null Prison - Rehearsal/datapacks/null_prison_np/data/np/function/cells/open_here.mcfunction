fill ~-2 ~-1 ~-2 ~2 ~3 ~2 minecraft:lever[face=wall,facing=north,powered=true] replace minecraft:lever[face=wall,facing=north,powered=false]
fill ~-2 ~-1 ~-2 ~2 ~3 ~2 minecraft:lever[face=wall,facing=south,powered=true] replace minecraft:lever[face=wall,facing=south,powered=false]
fill ~-2 ~-1 ~-2 ~2 ~3 ~2 minecraft:lever[face=wall,facing=east,powered=true] replace minecraft:lever[face=wall,facing=east,powered=false]
fill ~-2 ~-1 ~-2 ~2 ~3 ~2 minecraft:lever[face=wall,facing=west,powered=true] replace minecraft:lever[face=wall,facing=west,powered=false]
scoreboard players set #opened np 0
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=north,half=lower,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=north,half=lower,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=north,half=lower,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=north,half=lower,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=north,half=upper,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=north,half=upper,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=north,half=upper,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=north,half=upper,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=south,half=lower,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=south,half=lower,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=south,half=lower,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=south,half=lower,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=south,half=upper,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=south,half=upper,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=south,half=upper,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=south,half=upper,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=east,half=lower,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=east,half=lower,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=east,half=lower,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=east,half=lower,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=east,half=upper,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=east,half=upper,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=east,half=upper,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=east,half=upper,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=west,half=lower,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=west,half=lower,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=west,half=lower,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=west,half=lower,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=west,half=upper,hinge=left,open=true,powered=false] replace minecraft:iron_door[facing=west,half=upper,hinge=left,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing=west,half=upper,hinge=right,open=true,powered=false] replace minecraft:iron_door[facing=west,half=upper,hinge=right,open=false,powered=false]
scoreboard players operation #opened np += #n np
execute if score #opened np matches 1.. run playsound minecraft:block.iron_door.open block @a ~ ~ ~ 1 1
