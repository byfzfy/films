' Started by the Windows task "StudioCraft" at sign-in. Runs the website without a window.
Set s = CreateObject("WScript.Shell")
s.CurrentDirectory = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName) & "\..\.."
s.Run "node studio\web\start.mjs --hidden", 0, True
