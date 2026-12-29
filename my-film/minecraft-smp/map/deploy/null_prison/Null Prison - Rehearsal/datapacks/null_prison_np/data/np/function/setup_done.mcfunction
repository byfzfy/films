scoreboard players set #fail np 0
execute in minecraft:overworld if block 10000798 111 9999962 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000798 111 9999962 minecraft:air run tellraw @a {text:"[Null Prison] gate G1 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000796 111 9999960 container.4 *[minecraft:custom_data~{nkey:"warden"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000796 111 9999960 container.4 *[minecraft:custom_data~{nkey:"warden"}] run tellraw @a {text:"[Null Prison] G1 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000800 111 9999960 container.4 *[minecraft:custom_data~{nkey:"warden"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000800 111 9999960 container.4 *[minecraft:custom_data~{nkey:"warden"}] run tellraw @a {text:"[Null Prison] G1 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000762 111 9999989 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000762 111 9999989 minecraft:air run tellraw @a {text:"[Null Prison] gate G2 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000760 111 9999986 container.4 *[minecraft:custom_data~{nkey:"exit"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000760 111 9999986 container.4 *[minecraft:custom_data~{nkey:"exit"}] run tellraw @a {text:"[Null Prison] G2 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000764 111 9999986 container.4 *[minecraft:custom_data~{nkey:"exit"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000764 111 9999986 container.4 *[minecraft:custom_data~{nkey:"exit"}] run tellraw @a {text:"[Null Prison] G2 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000798 111 10000013 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000798 111 10000013 minecraft:air run tellraw @a {text:"[Null Prison] gate G3 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000796 111 10000010 container.4 *[minecraft:custom_data~{nkey:"warden"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000796 111 10000010 container.4 *[minecraft:custom_data~{nkey:"warden"}] run tellraw @a {text:"[Null Prison] G3 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000800 111 10000010 container.4 *[minecraft:custom_data~{nkey:"warden"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000800 111 10000010 container.4 *[minecraft:custom_data~{nkey:"warden"}] run tellraw @a {text:"[Null Prison] G3 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000877 111 10000052 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000877 111 10000052 minecraft:air run tellraw @a {text:"[Null Prison] gate G4 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000875 111 10000055 container.4 *[minecraft:custom_data~{nkey:"block"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000875 111 10000055 container.4 *[minecraft:custom_data~{nkey:"block"}] run tellraw @a {text:"[Null Prison] G4 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000879 111 10000055 container.4 *[minecraft:custom_data~{nkey:"block"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000879 111 10000055 container.4 *[minecraft:custom_data~{nkey:"block"}] run tellraw @a {text:"[Null Prison] G4 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000724 111 10000107 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000724 111 10000107 minecraft:air run tellraw @a {text:"[Null Prison] gate G5 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000721 111 10000105 container.4 *[minecraft:custom_data~{nkey:"exit"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000721 111 10000105 container.4 *[minecraft:custom_data~{nkey:"exit"}] run tellraw @a {text:"[Null Prison] G5 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000721 111 10000109 container.4 *[minecraft:custom_data~{nkey:"exit"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000721 111 10000109 container.4 *[minecraft:custom_data~{nkey:"exit"}] run tellraw @a {text:"[Null Prison] G5 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000877 111 10000130 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000877 111 10000130 minecraft:air run tellraw @a {text:"[Null Prison] gate G6 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000875 111 10000133 container.4 *[minecraft:custom_data~{nkey:"block"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000875 111 10000133 container.4 *[minecraft:custom_data~{nkey:"block"}] run tellraw @a {text:"[Null Prison] G6 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000879 111 10000133 container.4 *[minecraft:custom_data~{nkey:"block"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000879 111 10000133 container.4 *[minecraft:custom_data~{nkey:"block"}] run tellraw @a {text:"[Null Prison] G6 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000763 111 10000148 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000763 111 10000148 minecraft:air run tellraw @a {text:"[Null Prison] gate G7 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000761 111 10000145 container.4 *[minecraft:custom_data~{nkey:"armory"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000761 111 10000145 container.4 *[minecraft:custom_data~{nkey:"armory"}] run tellraw @a {text:"[Null Prison] G7 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000765 111 10000145 container.4 *[minecraft:custom_data~{nkey:"armory"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000765 111 10000145 container.4 *[minecraft:custom_data~{nkey:"armory"}] run tellraw @a {text:"[Null Prison] G7 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld if block 10000797 111 10000167 minecraft:air run scoreboard players add #fail np 1
execute in minecraft:overworld if block 10000797 111 10000167 minecraft:air run tellraw @a {text:"[Null Prison] gate G8 is still OPEN - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000795 111 10000170 container.4 *[minecraft:custom_data~{nkey:"armory"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000795 111 10000170 container.4 *[minecraft:custom_data~{nkey:"armory"}] run tellraw @a {text:"[Null Prison] G8 lock 1: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000799 111 10000170 container.4 *[minecraft:custom_data~{nkey:"armory"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000799 111 10000170 container.4 *[minecraft:custom_data~{nkey:"armory"}] run tellraw @a {text:"[Null Prison] G8 lock 2: filter not loaded - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless items block 10000820 112 9999913 container.* *[minecraft:custom_data~{nkey:"exit"}] run scoreboard players add #fail np 1
execute in minecraft:overworld unless items block 10000820 112 9999913 container.* *[minecraft:custom_data~{nkey:"exit"}] run tellraw @a {text:"[Null Prison] Exit Key missing from the warden chest - run /function np:setup again",color:"red"}
execute in minecraft:overworld unless block 10000906 110 9999950 minecraft:iron_door[open=false] run scoreboard players add #fail np 1
execute in minecraft:overworld unless block 10000906 110 9999950 minecraft:iron_door[open=false] run tellraw @a {text:"[Null Prison] hero cell door is not closed",color:"red"}
execute in minecraft:overworld run kill @e[type=item,x=10000700,y=100,z=9999900,dx=212,dy=25,dz=340,tag=!np_keep]
execute in minecraft:overworld run forceload remove 10000700 9999900 10000912 10000070
execute in minecraft:overworld run forceload remove 10000700 10000071 10000912 10000240
execute if score #fail np matches 0 run tellraw @a {text:"[Null Prison] ready: all 8 gates closed, 16 locks loaded, keys placed.",color:"green"}
