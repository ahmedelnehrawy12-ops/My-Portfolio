Add-Type -AssemblyName System.Drawing
$img = [System.Drawing.Image]::FromFile('j:\Mu Website\الخلفية\IMG_7763.JPEG.JPEG')
$bmp = new-object System.Drawing.Bitmap($img)

$colors = @{}
for ($x = 0; $x -lt $bmp.Width; $x += 50) {
    for ($y = 0; $y -lt $bmp.Height; $y += 50) {
        $pixel = $bmp.GetPixel($x, $y)
        $hex = '#{0:X2}{1:X2}{2:X2}' -f $pixel.R, $pixel.G, $pixel.B
        if ($colors.ContainsKey($hex)) {
            $colors[$hex]++
        } else {
            $colors[$hex] = 1
        }
    }
}

$colors.GetEnumerator() | Sort-Object Value -Descending | Select-Object -First 10 | ForEach-Object {
    Write-Host "$($_.Name) : $($_.Value)"
}
