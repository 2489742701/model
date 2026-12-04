# 合并分卷并还原 SmolLM2-135M.zip（Windows PowerShell）
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = Join-Path $here 'SmolLM2-135M.zip'
$expected = '2ffb601a0238f19e7b1b90e9ccb2cea15b3ce826c364e087c2601721ec59c029'

$parts = Get-ChildItem -Path (Join-Path $here 'SmolLM2-135M.zip.*') | Sort-Object Name
if (-not $parts) { throw '未找到分卷文件（SmolLM2-135M.zip.001 ...）' }

$fs = [System.IO.File]::Create($out)
foreach ($p in $parts) {
    $bytes = [System.IO.File]::ReadAllBytes($p.FullName)
    $fs.Write($bytes, 0, $bytes.Length)
    Write-Output ("merged: " + $p.Name)
}
$fs.Close()

$sha = (Get-FileHash -Algorithm SHA256 $out).Hash.ToLower()
Write-Output ("OUTPUT: " + $out)
Write-Output ("SHA256: " + $sha)
if ($sha -eq $expected) { Write-Output 'VERIFY: OK' } else { Write-Output 'VERIFY: MISMATCH!' }
