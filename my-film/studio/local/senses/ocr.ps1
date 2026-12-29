# Text in pictures with the OCR that is built into Windows (en-US). Reads a list file (one picture per line), prints one JSON line per picture.
param([string]$List)
$ErrorActionPreference = 'Stop'; [Console]::OutputEncoding = [Text.Encoding]::UTF8
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics, ContentType = WindowsRuntime]
$gen = ([System.WindowsRuntimeSystemExtensions].GetMethods() | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait($op, $type) { $t = $gen.MakeGenericMethod($type).Invoke($null, @($op)); $null = $t.Wait(-1); $t.Result }
$eng = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
foreach ($f in Get-Content -LiteralPath $List -Encoding UTF8) {
  $lines = @()
  try {
    $file = Wait ([Windows.Storage.StorageFile]::GetFileFromPathAsync($f)) ([Windows.Storage.StorageFile])
    $s = Wait ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    $d = Wait ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($s)) ([Windows.Graphics.Imaging.BitmapDecoder])
    $b = Wait ($d.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
    $r = Wait ($eng.RecognizeAsync($b)) ([Windows.Media.Ocr.OcrResult])
    foreach ($l in $r.Lines) {
      $w = @($l.Words | % { $_.BoundingRect })
      $x0 = ($w | % { $_.X } | measure -Minimum).Minimum; $y0 = ($w | % { $_.Y } | measure -Minimum).Minimum
      $x1 = ($w | % { $_.X + $_.Width } | measure -Maximum).Maximum; $y1 = ($w | % { $_.Y + $_.Height } | measure -Maximum).Maximum
      $lines += @{ text = $l.Text; box = @($x0, $y0, $x1, $y1); h = ($w | % { $_.Height } | measure -Average).Average }
    }
    $s.Dispose()
  } catch { $lines = @(@{ error = "$_" }) }
  ConvertTo-Json -Compress -Depth 5 @{ file = "$f"; lines = @($lines) }
}
