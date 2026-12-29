execute in minecraft:overworld as @a[distance=0..] at @s run playsound minecraft:block.bell.use master @s ~ ~ ~ 1 0.5
execute in minecraft:overworld as @a[distance=0..] at @s run playsound minecraft:block.bell.resonate master @s ~ ~ ~ 1 0.6
schedule function np:rec/alarm_ring 20t append
schedule function np:rec/alarm_ring 40t append
schedule function np:rec/alarm_ring 60t append
execute in minecraft:overworld run title @a[distance=0..] title {text:"LOCKDOWN",color:"dark_red"}
execute in minecraft:overworld run title @a[distance=0..] subtitle {text:"a prisoner is out of his cell",color:"gray"}
