execute store result score #m2 pk run scoreboard players get #t pk
scoreboard players operation #m2 pk %= #two pk
execute if score #m2 pk matches 0 run function prison:doors
execute if score #passage pk matches 0 if block -55 66 36 minecraft:polished_blackstone_button[powered=true] run function prison:passage/open
execute if score #passage pk matches 1.. run scoreboard players remove #passage pk 1
execute if score #passage pk matches 1 run function prison:passage/close
execute if score #vault pk matches 0 positioned 51 45 -5 if entity @e[tag=pk_vault,distance=..3] run function prison:vault/open
execute if score #vault pk matches 1..40 run function prison:vault/step
execute if score #grate pk matches 0 positioned 59 52 40 if entity @e[tag=pk_exit,distance=..3] run function prison:grate/open
execute if score #grate pk matches 1..40 run function prison:grate/step
execute positioned 0 65 61 if score #gate pk matches 0 if entity @e[tag=pk_exit,distance=..4] run function prison:gate/open
execute if score #gate pk matches 1..60 run function prison:gate/step
execute if score #trap pk matches 1 if score #trapt pk matches 0 if entity @e[type=!item,tag=!pk_vault,x=50,y=45,z=4,dx=2,dy=2,dz=6] run function prison:trap/spring
execute if score #trapt pk matches 1.. run scoreboard players remove #trapt pk 1
execute if score #trapt pk matches 1 run function prison:trap/reset
execute if score #alarm pk matches 1 run function prison:alarm/pulse
