-- The street of "In this town": pavement in front (people act at x -4..4, d -4..4), road, garden fences, three family houses, trees and hills behind.
return function(K)
	local T = .127; local g = { "#b9b2a6", "#c4bdb1", "#aea79b" }
	K.box(240, 2, 34, 0, -2.02, -21.5, "#6fae48", "Grass"); K.box(240, 2, 150, 0, -2.02, 90, "#6aa845", "Grass")
	K.paving(-39, 39, -4.6, 3.8, 1.95, T, g, "Concrete"); K.box(240, .75, .6, 0, -.5, 4.1, "#9a958c", "Concrete"); K.box(240, .5, 10.4, 0, -.5, 9.6, "#4a4d57", "Asphalt"); for i = -8, 8 do K.box(3.4, .04, .34, i * 6.6, 0, 9.6, "#ead68c") end; K.box(240, .75, .6, 0, -.5, 15.1, "#9a958c", "Concrete"); K.paving(-39, 39, 15.4, 18.4, 1.5, T, g, "Concrete")
	for _, q in { { -17, "#d9b27c", "#a8442f", "#2f7a86", "Brick", "#2f7a86" }, { 3.6, "#a9cbd6", "#46548c", "#c8432f", "WoodPlanks", false }, { 24.5, "#d98e74", "#4b7a55", "#7c3f63", "Brick", "#f6efdf" } } do
		local x = q[1]; K.house(x, 24.5, { wall = q[2], roof = q[3], door = q[4], mat = q[5], shutter = q[6] or nil, flowers = true }); K.box(4, .1, 6.2, x, .02, 21.4, "#b3ab9e", "Cobblestone"); K.fence(x - 9.6, x + 9.6, 18.9, "#fbf6ea", { x - 2.6, x + 2.6 }); K.mailbox(x + 3.6, 18.2, q[4]); K.bush(x - 6.8, 22.6, 1.9); K.bush(x + 6.9, 22.4, 1.7, "#5b9a3c"); K.bush(x - 4.2, 22.9, 1.4, "#6cab46")
	end
	for _, q in { { -6.6, 30, 10, "round", "#8cc653" }, { 14.4, 30, 10.5, "round", "#7db84a" }, { -28.5, 25, 12, "round", "#94cc5c" }, { 35.5, 30, 11, "round", "#7db84a" }, { -7.5, 44, 17, "round", "#5a9438" }, { 13, 46, 18, "pine", "#3f7a48" }, { -24, 48, 18, "pine", "#45804c" }, { 27, 47, 17, "round", "#6aa640" }, { 2, 52, 19, "pine", "#3c7446" }, { -38, 42, 15, "round", "#6aa640" } } do K.tree(table.unpack(q)) end
	K.lamp(-8.8, 3, 11.5, 1); K.lamp(11.4, 16, 11.5, -1); K.hydrant(7.4, 2.5); K.bench(-13.6, 1.9); K.car(-19.5, 7, "#3f86c8", 1); K.car(22, 12.2, "#e0b03c", -1)
	local r = Random.new(3); for i = 1, 170 do local x, d = r:NextNumber(-38, 38), r:NextNumber(19.4, 24); K.box(.14, r:NextNumber(.35, .8), .14, x, -.02, d, i % 2 == 0 and "#7cbc4e" or "#5c9c3c", "Grass", { CastShadow = false }, r:NextInteger(0, 90)) end; for i = 1, 40 do local x, d = r:NextNumber(-38, 38), r:NextNumber(19.6, 23.6); K.box(.1, .7, .1, x, 0, d, "#4f8f38", "Grass"); K.box(.4, .3, .4, x, .65, d, ({ "#ff7b8a", "#ffd35a", "#ffffff", "#a98cf0" })[i % 4 + 1], nil, nil, 45) end
	for i, q in { { -70, 120, 90 }, { 10, 135, 120 }, { 85, 125, 100 } } do K.ball(q[3] / 2, q[1], -q[3] * .27, q[2], i == 2 and "#5f9a4a" or "#6aa552", "Grass") end
end
