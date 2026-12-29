' Started by the Windows task "StudioCraft daily research" at 4:00. Runs only the research, without a window.
Set s = CreateObject("WScript.Shell")
s.CurrentDirectory = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName) & "\..\.."
WScript.Quit s.Run("node --no-warnings studio\web\daily.mjs --by=timer", 0, True)
