# opens a film file in Roblox Studio and waits until its window is there. -Old: process id of a Studio that WE started and that may be closed
param([string]$File,[int]$Old=0)
if($Old){Stop-Process -Id $Old -Force -Confirm:$false;Start-Sleep 2}
$x=(Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions\*\RobloxStudioBeta.exe"|Sort-Object LastWriteTime|Select-Object -Last 1).FullName
$p=Start-Process $x -ArgumentList "`"$File`"" -PassThru
for($i=0;$i -lt 60;$i++){Start-Sleep 1;$p.Refresh();if($p.MainWindowTitle -like '*rbxlx*'){break}}
Start-Sleep 5;"$($p.Id) $($p.MainWindowTitle) ${i}s"
