-- run once in the edit view: builds every place the film needs out of real parts, sets the light, sets the tall camera
local F = game.ReplicatedStorage.Film; local old = workspace:FindFirstChild("Places"); if old then old:Destroy() end
local P = Instance.new("Folder"); P.Name = "Places"; P.Parent = workspace; local K = require(F.Kit:Clone()); local n = 0
for _, m in F.Plans:GetChildren() do local M = Instance.new("Model"); M.Name = m.Name; K.root = M; K.smooth = nil; require(m:Clone())(K); M.Parent = P; n += #M:GetDescendants(); task.wait() end
require(F.Looks:Clone())("gold"); local S = game:GetService("StudioDeviceSimulatorService"); S:SetDeviceAsync("FilmTall"); task.wait(1); S:SetOrientationAsync(Enum.ScreenOrientation.Portrait); task.wait(.5); S:SetScalingModeAsync(Enum.DeviceSimulatorScalingMode.ActualResolution); settings().Rendering.QualityLevel = Enum.QualityLevel.Level21; settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21
return n .. " parts"
