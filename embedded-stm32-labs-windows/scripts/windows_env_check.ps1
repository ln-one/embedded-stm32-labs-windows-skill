param(
  [switch]$VerboseUsb
)

$ErrorActionPreference = "Continue"

function Test-Cmd($Name) {
  $cmd = Get-Command $Name -ErrorAction SilentlyContinue
  if ($cmd) {
    Write-Host "[OK] $Name -> $($cmd.Source)"
    return $true
  }
  Write-Host "[MISS] $Name"
  return $false
}

Write-Host "== Toolchain =="
$ok = $true
$ok = (Test-Cmd "arm-none-eabi-gcc") -and $ok
$ok = (Test-Cmd "arm-none-eabi-objcopy") -and $ok
$ok = (Test-Cmd "arm-none-eabi-size") -and $ok
$hasMake = (Test-Cmd "mingw32-make") -or (Test-Cmd "make")
$ok = $hasMake -and $ok
$ok = (Test-Cmd "openocd") -and $ok
$ok = (Test-Cmd "python") -and $ok

Write-Host ""
Write-Host "== Python serial =="
python - <<'PY'
try:
    import serial
    print("[OK] pyserial")
except Exception as exc:
    print("[MISS] pyserial:", exc)
    print("Install: python -m pip install pyserial")
PY

Write-Host ""
Write-Host "== COM ports =="
try {
  Add-Type -AssemblyName System.IO.Ports
  [System.IO.Ports.SerialPort]::GetPortNames() | ForEach-Object { Write-Host "[PORT] $_" }
} catch {
  Write-Host "[WARN] cannot enumerate COM ports: $($_.Exception.Message)"
}

Write-Host ""
Write-Host "== CMSIS-DAP / USB hints =="
$devices = Get-PnpDevice -PresentOnly -ErrorAction SilentlyContinue |
  Where-Object { $_.FriendlyName -match "CMSIS|DAP|CH340|USB-SERIAL|Serial|ST-Link" }
if ($devices) {
  $devices | Select-Object FriendlyName, Status, InstanceId | Format-Table -AutoSize
} else {
  Write-Host "[WARN] no obvious CMSIS-DAP/CH340 device found"
}

if ($VerboseUsb) {
  Get-PnpDevice -PresentOnly | Select-Object FriendlyName, Status, InstanceId | Format-Table -AutoSize
}

Write-Host ""
if ($ok) {
  Write-Host "[OK] core command-line environment looks usable"
} else {
  Write-Host "[WARN] install missing tools or add them to PATH"
}
