-- the brother's room
return function(K)
	local d1, w = 9.2, "#8fb2de"; K.room(-9.5, 9.5, d1, 9.6, w, "#f4ecdc", "#c08a58", "WoodPlanks"); K.view(-2.2, 4, d1, 4.6, 3.8, "#fffaf0")
	for i = 0, 8 do K.at(Vector3.new(.32, .32, .1), CFrame.new(-8.6 + i * 2.1, 8.2 - (i % 3) * .7, -d1 + .1) * CFrame.Angles(0, 0, math.pi / 4), "#ffe08a") end
	-- bed at the right
	K.box(5.4, 1, 8.6, 6.4, .5, 4.6, "#8a5438", "WoodPlanks"); K.box(5, 1, 8.2, 6.4, 1.5, 4.6, "#ffffff", "Fabric"); K.box(5.3, .8, 5.4, 6.4, 1.95, 3.1, "#e2574c", "Fabric"); K.box(5.35, .5, 1, 6.4, 2.35, 5.6, "#fff3dc", "Fabric"); K.box(3.6, .9, 1.9, 6.4, 2.4, 7.7, "#fffaf0", "Fabric"); K.box(5.6, 4, .6, 6.4, 0, 8.8, "#8a5438", "WoodPlanks"); K.box(5.6, 2.4, .5, 6.4, 0, .2, "#8a5438", "WoodPlanks"); K.ball(.75, 7.4, 3.7, 7.2, "#c8925f", "Fabric"); K.ball(.55, 7.4, 4.7, 7.1, "#c8925f", "Fabric"); for _, s in { -1, 1 } do K.ball(.2, 7.4 + s * .4, 5.15, 7.1, "#a97646", "Fabric") end
	-- night table with lamp
	K.box(1.8, 2.4, 1.8, 2.6, 0, 8.2, "#a8693c", "WoodPlanks"); K.box(1.4, .7, .1, 2.6, 1.3, 7.25, "#8a5438", "Wood"); K.pole(.16, 1, 2.6, 2.4, 8.2, "#f0c75a", "Metal"); K.pole(.75, 1, 2.6, 3.3, 8.2, "#ffe9b8", "Neon")
	-- shelf with books and a ball
	K.box(4.4, 6.6, .3, -7, 0, 9, "#a8693c", "Wood"); for i = 0, 3 do K.box(4.4, .25, 1.6, -7, i * 2.1, 8.3, "#c98a54", "Wood") end; for _, q in { -9.1, -4.9 } do K.box(.25, 6.6, 1.6, q, 0, 8.3, "#c98a54", "Wood") end
	local r = Random.new(5); local c = { "#e2574c", "#3f8fd0", "#ffd84a", "#4fa86a", "#8f6fe0", "#ff8a3c" }; for s = 0, 2 do local x = -8.9; while x < -5.6 do local b = r:NextNumber(.22, .42); K.box(b, r:NextNumber(1.1, 1.6), 1, x + b / 2, s * 2.1 + .25, 8.3, c[r:NextInteger(1, 6)]); x += b + .03; if r:NextNumber() < .12 then x += .7 end end end; K.ball(.6, -5.6, 7.1, 8.3, "#ff8a3c", "Rubber")
	-- desk at the left wall
	K.box(3.4, .3, 5.4, -7.7, 2.9, 2, "#c98a54", "WoodPlanks"); for _, q in { { -9.1, -.4 }, { -6.3, -.4 }, { -9.1, 4.4 }, { -6.3, 4.4 } } do K.box(.35, 2.9, .35, q[1], 0, q[2], "#a8693c", "Wood") end; K.box(1.9, 1.3, .15, -8.4, 3.5, 2.6, "#22263a", nil, nil, 60); K.box(1, .2, 1.4, -7.4, 3.2, 1, "#fffaf0"); K.pole(.25, .6, -8.6, 3.2, .4, "#3f8fd0"); K.box(1.7, .3, 1.7, -5, 1.9, 2.2, "#4fa86a"); K.box(.3, 2.4, 1.7, -4.2, 2.1, 2.2, "#4fa86a"); for _, q in { { -5.6, 1.6 }, { -4.4, 1.6 }, { -5.6, 2.8 }, { -4.4, 2.8 } } do K.box(.22, 1.9, .22, q[1], 0, q[2], "#3b8752") end
	-- rug, toy box, blocks, pictures
	K.pole(4.2, .08, .6, 0, 2.2, "#f0b429", "Carpet"); K.pole(3.3, .1, .6, 0, 2.2, "#fff3dc", "Carpet"); K.pole(2.3, .12, .6, 0, 2.2, "#f0b429", "Carpet"); K.box(2.8, 1.5, 1.6, -2.6, 0, 8.2, "#4f8fd0", "WoodPlanks"); K.box(2.95, .3, 1.75, -2.6, 1.5, 8.2, "#ffd84a", "WoodPlanks"); for i, q in { { -3.8, 5.6, 0 }, { -3.1, 6, 0 }, { -3.45, 5.8, .65 } } do K.box(.62, .62, .62, q[1], q[3], q[2], c[i], nil, nil, i * 25) end
	K.frame(4.9, 5.4, d1, 2, 1.5, "#8a5438", { { 0, 0, 1, 1, "#2f3a6a" }, { .15, .5, .25, .3, "#ffe08a" }, { -.2, .1, .5, .3, "#4fa86a" } }); K.frame(8, 5.2, d1, 1.3, 1.8, "#e2574c", { { 0, 0, 1, 1, "#ffcf5a" }, { 0, .25, .5, .4, "#e2574c" } })
end
