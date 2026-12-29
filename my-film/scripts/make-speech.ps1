# Real speech made offline on this PC with the built-in Windows voices (no downloads). Writes raw WAVs to out/speech.
Add-Type -AssemblyName System.Speech
$out = Join-Path $PSScriptRoot "..\out\speech"
New-Item -ItemType Directory -Force $out | Out-Null
$lines = @(
 @("far-n-0","David",-2,"March, twenty eleven."),
 @("far-n-1","David",-2,"One direction. No turning."),
 @("far-n-2","David",-2,"One year. Still walking."),
 @("far-n-3","David",-2,"One thousand days. No finish line."),
 @("far-n-4","David",-2,"Strangers gave. He kept walking."),
 @("far-n-5","David",-3,"One more block."),
 @("far-n-6","David",-3,"Ten years gone."),
 @("far-n-7","David",-2,"The world starts to break."),
 @("far-n-8","David",-3,"The Far Lands."),
 @("far-n-9","David",0,"March twenty eleven, to October fourth, twenty twenty five."),
 @("far-n-10","David",-2,"Fourteen and a half years."),
 @("far-n-11","David",-2,"Guinness world record."),
 @("far-n-12","David",-2,"Raised for charity."),
 @("far-n-13","David",-2,"True story. Kurt J Mac."),
 @("far-e-turn","David",-4,"Turn back."),
 @("far-e-nobody","David",-4,"Nobody is watching."),
 @("rbd-n-0","David",-1,"What if you could return by death?"),
 @("rbd-n-1","David",-1,"This time, he remembers."),
 @("rbd-e-again","David",-3,"Again."),
 @("rbd-h-wait","David",0,"Wait. I was dead?")
)
foreach ($l in $lines) {
  $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
  $s.SelectVoice("Microsoft " + $l[1] + " Desktop")
  $s.Rate = $l[2]
  $s.SetOutputToWaveFile((Join-Path $out ($l[0] + ".wav")))
  $s.Speak($l[3]); $s.Dispose()
}
