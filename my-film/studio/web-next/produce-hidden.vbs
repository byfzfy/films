' Started by the Windows task "StudioCraft daily production" at 5:00. Only makes sure that the website is running, without a window.
Set s = CreateObject("WScript.Shell")
s.CurrentDirectory = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName) & "\..\.."
WScript.Quit s.Run("node --no-warnings studio\web\produce.mjs --by=timer", 0, True)
