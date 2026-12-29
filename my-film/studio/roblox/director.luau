-- Plays a film inside Roblox Studio (play mode, on the client). Data: ReplicatedStorage.Film, written by studio/roblox/place.py. Nothing is uploaded: meshes and pictures are made in memory.
-- Commands (attributes of workspace, set from outside):  Show = "scene:picture"  one still   |   Roll = "scene:hold"  every picture of the scene stands still for hold drawn pictures, its number is written at the bottom edge in black and white fields
local RS, Run, Enc, AS, Gui, SGui, Lighting = game:GetService("ReplicatedStorage"), game:GetService("RunService"), game:GetService("EncodingService"), game:GetService("AssetService"), game:GetService("GuiService"), game:GetService("StarterGui"), game:GetService("Lighting")
local film = RS:WaitForChild("Film"); local plr = game:GetService("Players").LocalPlayer; workspace:SetAttribute("Ready", false)
pcall(function() Gui.TouchControlsEnabled = false end)
for _ = 1, 20 do if pcall(function() SGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, false) end) and pcall(function() SGui:SetCore("TopbarEnabled", false) end) then break end task.wait(.1) end
local function blob()
	local n, t = film:GetAttribute("Chunks"), {}
	for i = 1, n do t[i] = (film:WaitForChild(string.format("d%04d", i)) :: StringValue).Value end
	return Enc:DecompressBuffer(Enc:Base64Decode(buffer.fromstring(table.concat(t))), Enum.CompressionAlgorithm.Zstd)
end
local B = blob(); local jn = buffer.readu32(B, 0); local J = game:GetService("HttpService"):JSONDecode(buffer.readstring(B, 4, jn)); local base = 4 + jn
local f32, u8, u16, u32 = buffer.readf32, buffer.readu8, buffer.readu16, buffer.readu32
local function finished(e) local r, c = AS:CreateDataModelContentAsync(Content.fromObject(e)); if r ~= Enum.CreateContentResult.Success then error('no finished content: ' .. tostring(r)) end e:Destroy(); return c end
local content, count = {}, 0
local function mesh(i)
	if content[i] then return content[i] end
	local M = J.meshes[i + 1]; local m = AS:CreateEditableMesh(); local v, nn, cc, uu = table.create(M.nv), table.create(M.nv), table.create(M.nv), M.uv and table.create(M.nv)
	local p, n, c, t = base + M.p[1], base + M.n[1], base + M.c[1], base + M.t[1]; local uv = M.uv and base + M.uv[1]
	for k = 0, M.nv - 1 do
		v[k] = m:AddVertex(Vector3.new(f32(B, p + k * 12), f32(B, p + k * 12 + 4), f32(B, p + k * 12 + 8))); nn[k] = m:AddNormal(Vector3.new(f32(B, n + k * 12), f32(B, n + k * 12 + 4), f32(B, n + k * 12 + 8)))
		cc[k] = m:AddColor(Color3.fromRGB(u8(B, c + k * 3), u8(B, c + k * 3 + 1), u8(B, c + k * 3 + 2)), 1); if uv then uu[k] = m:AddUV(Vector2.new(f32(B, uv + k * 8), f32(B, uv + k * 8 + 4))) end
	end
	for k = 0, M.nt - 1 do
		local a, b, d = u32(B, t + k * 12), u32(B, t + k * 12 + 4), u32(B, t + k * 12 + 8); local f = m:AddTriangle(v[a], v[b], v[d]); m:SetFaceNormals(f, { nn[a], nn[b], nn[d] }); m:SetFaceColors(f, { cc[a], cc[b], cc[d] }); if uv then m:SetFaceUVs(f, { uu[a], uu[b], uu[d] }) end
	end
	count += M.nt; if count > 6000 then count = 0; task.wait() end
	content[i] = finished(m); return content[i] -- a finished mesh: the editable copy is freed, otherwise the memory limit of a client is reached after seven
end
local pics = {}
local function picture(i)
	if not pics[i] then local I = J.images[i + 1]; local e = AS:CreateEditableImage({ Size = Vector2.new(I.w, I.h) }); local b = buffer.create(I.w * I.h * 4); buffer.copy(b, 0, B, base + I.d[1], I.w * I.h * 4); e:WritePixelsBuffer(Vector2.zero, Vector2.new(I.w, I.h), b); pics[i] = finished(e); task.wait() end
	return pics[i]
end
local HIDE = CFrame.new(0, -900, 0); local stage = Instance.new("Folder"); stage.Name = "Stage"; stage.Parent = workspace
local first, pool = {}, {}
local function body(ni) -- the parts of one moving thing; a second copy is a clone of the first
	local N = J.nodes[ni + 1]; local L = {}
	for k, q in N.parts do
		local key = ni .. ":" .. k; local M = J.meshes[q[1] + 1]; local p
		if first[key] then p = first[key]:Clone() else
			p = AS:CreateMeshPartAsync(mesh(q[1]), { CollisionFidelity = Enum.CollisionFidelity.Box, RenderFidelity = Enum.RenderFidelity.Precise }); p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, not N.name:find(":face"); p.Material = Enum.Material[q[2] == 'Fabric' and 'SmoothPlastic' or q[2]]; p.Color = Color3.new(1, 1, 1); p.Name = N.name; if N.name:find('^puff') then p.Color, p.Transparency, p.CastShadow = Color3.fromRGB(236, 220, 190), .12, false end
			if N.img ~= nil then p.TextureContent = picture(N.img); p.Material = Enum.Material.Rubber end
			first[key] = p
		end
		p.CFrame = HIDE; p.Parent = stage; L[k] = { p = p, size = p.Size, at = Vector3.new(M.at[1], M.at[2], M.at[3]), k = 1 }
	end
	return L
end
local lampp = Instance.new('Part'); lampp.Transparency, lampp.Anchored, lampp.CanCollide, lampp.Size = 1, true, false, Vector3.one * .2; local fill = Instance.new('PointLight'); fill.Range = 30; fill.Parent = lampp; lampp.Parent = workspace
local cam = workspace.CurrentCamera; local cur, scene, rows, faces, cubes = nil, {}, {}, {}, {}
for i, s in J.shots do scene[s.k] = s end
local function load(s)
	if cur == s then return end
	local used = {}
	for _, L in pool do for _, b in L do for _, q in b do q.p.CFrame = HIDE end end end
	rows = {}
	for r, ni in s.inst do used[ni] = (used[ni] or 0) + 1; pool[ni] = pool[ni] or {}; pool[ni][used[ni]] = pool[ni][used[ni]] or body(ni); rows[r] = pool[ni][used[ni]] end
	faces = {}
	for i, N in J.nodes do for j, nm in s.people do if N.name:sub(1, #nm + 5) == nm .. ":face" then pool[i - 1] = pool[i - 1] or {}; pool[i - 1][1] = pool[i - 1][1] or body(i - 1); faces[j] = faces[j] or {}; faces[j][i - 1] = pool[i - 1][1] end end end
	for _, p in cubes do p.CFrame = HIDE end
	if s.fx then for i, c in s.fx.col do local p = cubes[i] or Instance.new("Part"); p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, c[5] == 0; p.Material = c[4] == 1 and Enum.Material.Neon or Enum.Material.SmoothPlastic; p.Transparency = 0; p.Color = Color3.fromRGB(c[1], c[2], c[3]); p.Parent = stage; cubes[i] = p end end
	local set = workspace:FindFirstChild("Places"); if set then for _, m in set:GetChildren() do local on = m.Name == s.set; if not on and m.Parent then m.Parent = RS end end end
	for _, m in RS:GetChildren() do if m:IsA("Model") and m.Name == s.set then m.Parent = workspace.Places end end
	local L = film:FindFirstChild("Looks") and require(film.Looks) :: any; if L then L(s.look, s) end
	cur = s
end
local function show(s, i)
	load(s); local W = #s.inst; local o = base + s.d[1] + i * W * 32; local P, C = {}, {}
	local function set(b, c, k) for _, q in b do if math.abs(q.k - k) > .002 then q.k = k; q.p.Size = q.size * k end; P[#P + 1] = q.p; C[#C + 1] = c * CFrame.new(q.at * k) end end
	local heads = {}
	for r = 1, W do
		local a = o + (r - 1) * 32; local k = f32(B, a + 28); local c = CFrame.new(f32(B, a), f32(B, a + 4), f32(B, a + 8), f32(B, a + 12), f32(B, a + 16), f32(B, a + 20), f32(B, a + 24))
		if k < .003 or c.Position.Y < -60 then for _, q in rows[r] do P[#P + 1] = q.p; C[#C + 1] = HIDE end else set(rows[r], c, k) end
		if J.nodes[s.inst[r] + 1].name:find(":Head") then heads[#heads + 1] = { c, k } end
	end
	for j = 1, #s.people do local now = u16(B, base + s.face[1] + (i * #s.people + j - 1) * 2); for ni, b in faces[j] do if ni == now then set(b, heads[j][1], heads[j][2]) else for _, q in b do P[#P + 1] = q.p; C[#C + 1] = HIDE end end end end
	if s.fx then local n = s.fx.n; local a = base + s.fx.d[1] + i * n * 40; for j = 1, n do local q = a + (j - 1) * 40; local z = Vector3.new(f32(B, q + 28), f32(B, q + 32), f32(B, q + 36)); if z.X < .01 and z.Y < .01 then P[#P + 1] = cubes[j]; C[#C + 1] = HIDE else cubes[j].Size = z; P[#P + 1] = cubes[j]; C[#C + 1] = CFrame.new(f32(B, q), f32(B, q + 4), f32(B, q + 8), f32(B, q + 12), f32(B, q + 16), f32(B, q + 20), f32(B, q + 24)) end end end
	workspace:BulkMoveTo(P, C, Enum.BulkMoveMode.FireCFrameChanged)
	local a = base + s.c[1] + i * 32; cam.CameraType = Enum.CameraType.Scriptable; cam.FieldOfView = f32(B, a + 28); cam.CFrame = CFrame.new(f32(B, a), f32(B, a + 4), f32(B, a + 8), f32(B, a + 12), f32(B, a + 16), f32(B, a + 20), f32(B, a + 24))
	fill.Brightness = workspace:GetAttribute('Fill') or 0; fill.Color = workspace:GetAttribute('FillColor') or Color3.new(1, 1, 1); lampp.CFrame = cam.CFrame * CFrame.new(-3, 2.5, -2)
	local dof = Lighting:FindFirstChildOfClass("DepthOfFieldEffect"); if dof and s.focus then for j, n in s.people do if n == s.focus then dof.FocusDistance = (heads[j][1].Position - cam.CFrame.Position).Magnitude end end end
end
-- 16 fields: 12 for the number, 4 for a check
local sg = Instance.new("ScreenGui"); sg.IgnoreGuiInset = true; sg.ScreenInsets = Enum.ScreenInsets.None; sg.DisplayOrder = 999; sg.ResetOnSpawn = false; sg.Parent = plr:WaitForChild("PlayerGui"); local cell = {}
for i = 1, 16 do local f = Instance.new("Frame"); f.BorderSizePixel = 0; f.Size = UDim2.new(1 / 16, 1, 0, 24); f.Position = UDim2.new((i - 1) / 16, 0, 1, -24); f.Parent = sg; cell[i] = f end
local function code(n) local chk = (n + bit32.rshift(n, 4) + bit32.rshift(n, 8) + 5) % 16; local v = n * 16 + chk; for i = 1, 16 do cell[i].BackgroundColor3 = bit32.btest(v, bit32.lshift(1, 16 - i)) and Color3.new(1, 1, 1) or Color3.new(0, 0, 0) end end
sg.Enabled = false
local roll, still
local tok = 0   -- a still that finishes loading late must never stand in front of a reel
workspace:GetAttributeChangedSignal("Show"):Connect(function() local k, i = (workspace:GetAttribute("Show") or ""):match("([^:]+):(%d+)"); if k then roll = nil; still = nil; sg.Enabled = false; workspace:SetAttribute("Shown", ""); tok += 1; local my = tok; show(scene[k], tonumber(i)); if my ~= tok then return end; still = { scene[k], tonumber(i) }; task.wait(.4); workspace:SetAttribute("Shown", k .. ":" .. i) end end)
workspace:GetAttributeChangedSignal("Roll"):Connect(function() local k, h = (workspace:GetAttribute("Roll") or ""):match("([^:]+):(%d+)"); if k then still = nil; roll = nil; load(scene[k]); task.wait(1); show(scene[k], 0); sg.Enabled = true; code(4095); workspace:SetAttribute("Done", ""); roll = { s = scene[k], h = tonumber(h), c = -30, n = scene[k].n } end end)
-- Sheet = "hold": three pictures of every scene, numbered scene * 3 + 0..2, to look at a whole film at once
workspace:GetAttributeChangedSignal("Sheet"):Connect(function() local h = tonumber(workspace:GetAttribute("Sheet")); if not h then return end; workspace:SetAttribute("Done", ""); roll, still = nil, nil; sg.Enabled = true; code(4095); task.wait(.5); for i, s in J.shots do if i < (tonumber(workspace:GetAttribute("From")) or 1) or i > (tonumber(workspace:GetAttribute("To")) or 99) then continue end; still = nil; load(s); for j, q in { .06, .5, .94 } do local n = math.floor(s.n * q); show(s, n); still = { s, n }; code(4095); for _ = 1, 8 do Run.RenderStepped:Wait() end; code((i - 1) * 3 + j - 1); for _ = 1, h do Run.RenderStepped:Wait() end end; code(4095); for _ = 1, 5 do Run.RenderStepped:Wait() end end; code(4094); task.wait(.3); workspace:SetAttribute("Done", "sheet") end)
-- Reel = "a:b:hold": pictures a..b of the whole film (counted through all scenes), each stands still for hold drawn pictures with its number at the edge
local from, total = {}, 0; for i, s in J.shots do from[i] = total; total += s.n end; workspace:SetAttribute("Total", total)
workspace:GetAttributeChangedSignal("Reel"):Connect(function() local a, b, h = (workspace:GetAttribute("Reel") or ""):match("(%d+):(%d+):(%d+)"); if not a then return end; a, b, h = tonumber(a), tonumber(b), tonumber(h); workspace:SetAttribute("Done", ""); tok += 1; roll, still = nil, nil; sg.Enabled = true; code(4095); task.wait(.4)
	local n = a; while n <= math.min(b, total - 1) do local i = #from; while from[i] > n do i -= 1 end; local s = J.shots[i]
		if cur ~= s then code(4095); for _ = 1, 4 do Run.RenderStepped:Wait() end; load(s); show(s, n - from[i]); for _ = 1, 100 do Run.RenderStepped:Wait() end end
		still = nil; show(s, n - from[i]); code(n); for _ = 1, h do Run.RenderStepped:Wait() end; n += 1 end
	code(4094); for _ = 1, 20 do Run.RenderStepped:Wait() end; workspace:SetAttribute("Done", "reel") end)
Run:BindToRenderStep("Film", Enum.RenderPriority.Last.Value, function()
	if roll then
		local i = math.floor(roll.c / roll.h); if i < 0 then show(roll.s, 0); code(4095) elseif i >= roll.n then code(4094); if i > roll.n + 8 then workspace:SetAttribute("Done", roll.s.k); roll = nil end else if roll.c % roll.h == 0 then show(roll.s, i); code(i) end end
		if roll then roll.c += 1 end
	elseif still then show(still[1], still[2]) end
end)
show(J.shots[1], 0); still = { J.shots[1], 0 }; workspace:SetAttribute("Ready", true); print("FILM READY", J.film, #J.shots)
