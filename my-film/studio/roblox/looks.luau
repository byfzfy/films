-- One light mood per scene. The sun stands behind the camera, a little to the left, so faces are lit; shadows fall to the right and away.
local L = game:GetService("Lighting")
local M = {
	gold = { t = 15, lat = 65, sun = 1.95, amb = { 112, 104, 122 }, out = { 150, 140, 156 }, top = { 255, 222, 184 }, expo = .06, cc = { 0, .06, .08, { 255, 243, 230 } }, atm = { .27, .1, { 236, 206, 176 }, { 210, 160, 130 }, 0, 1.2 }, bloom = { .35, 22, 1.5 } },
	night = { t = 2.75, lat = 65, sun = 2.6, amb = { 92, 102, 150 }, out = { 112, 124, 176 }, top = { 150, 175, 240 }, expo = .35, diff = .3, cc = { .02, .03, -.05, { 236, 240, 255 } }, bloom = { .45, 24, 1.3 }, lamps = true, fill = { .55, { 255, 214, 170 } } },
	room_day = { t = 15, lat = 65, sun = 1.55, amb = { 92, 88, 96 }, out = { 110, 106, 116 }, top = { 255, 240, 220 }, expo = -.03, cc = { 0, .05, .02, { 255, 248, 238 } }, bloom = { .2, 20, 2 } },
}
local function one(c) return L:FindFirstChildOfClass(c) or (function() local o = Instance.new(c); o.Parent = L; return o end)() end
local rgb = function(t) return Color3.fromRGB(t[1], t[2], t[3]) end
return function(name, shot)
	local a = M[name] or M.gold; L.ClockTime, L.GeographicLatitude, L.Brightness = a.t, a.lat, a.sun; L.Ambient, L.OutdoorAmbient, L.ColorShift_Top = rgb(a.amb), rgb(a.out), rgb(a.top); L.ExposureCompensation = a.expo; L.EnvironmentDiffuseScale, L.EnvironmentSpecularScale = a.diff or .55, .4; L.ShadowSoftness = .22
	local c = one("ColorCorrectionEffect"); c.Brightness, c.Contrast, c.Saturation, c.TintColor = a.cc[1], a.cc[2], a.cc[3], rgb(a.cc[4]); local b = one("BloomEffect"); b.Intensity, b.Size, b.Threshold = a.bloom[1], a.bloom[2], a.bloom[3]
	local d = one("DepthOfFieldEffect"); d.InFocusRadius, d.NearIntensity, d.FarIntensity = 9, 0, .22; one("Sky")
	if a.atm then local t = one("Atmosphere"); t.Density, t.Offset, t.Color, t.Decay, t.Glare, t.Haze = a.atm[1], a.atm[2], rgb(a.atm[3]), rgb(a.atm[4]), a.atm[5], a.atm[6] else local t = L:FindFirstChildOfClass("Atmosphere"); if t then t:Destroy() end end
	for _, p in workspace:GetDescendants() do if p.Name == "Bulb" then p.Material = a.lamps and Enum.Material.Neon or Enum.Material.Glass; p.SpotLight.Enabled = a.lamps == true elseif p.Name == "Pane" then local h = math.floor(p.Position.X * 7 + p.Position.Y * 3) % 5; local on = a.lamps and h < 2; p.Color = on and Color3.fromRGB(150, 98, 40) or Color3.fromHex(p:GetAttribute("c") or "#a9d8ee"); p.Material = on and Enum.Material.Neon or Enum.Material.SmoothPlastic end end
	workspace:SetAttribute("Fill", a.fill and a.fill[1] or 0); if a.fill then workspace:SetAttribute("FillColor", rgb(a.fill[2])) end
end
