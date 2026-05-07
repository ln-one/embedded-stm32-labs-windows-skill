# Windows Command Line Workflow

Use this route for Windows students. Avoid GUI unless required by the teacher.

## Tool Check

Run from PowerShell:

```powershell
.\skills\embedded-stm32-labs-windows\scripts\windows_env_check.ps1
```

Required tools:

- `arm-none-eabi-gcc`
- `arm-none-eabi-objcopy`
- `arm-none-eabi-size`
- `openocd`
- `python`
- `make` or `mingw32-make`

Optional serial tools:

- Python `pyserial`
- PuTTY, MobaXterm, or another serial monitor

## Build

Prefer project-local wrappers if present. Otherwise:

```powershell
cd "C:\path\to\repo\experiments\experimentX\code\project"
$env:PATH="C:\path\to\arm-gnu-toolchain\bin;C:\path\to\OpenOCD\bin;$env:PATH"
mingw32-make
```

If the project Makefile calls `make`, either use MSYS2/Git Bash or add a PowerShell helper that maps `make` to `mingw32-make`.

## Flash

Typical OpenOCD command:

```powershell
openocd -f interface/cmsis-dap.cfg -f target/stm32f1x.cfg -c "program build\PROJECT.elf verify reset exit"
```

If `cmsis-dap.cfg` fails, search the OpenOCD `scripts\interface` folder for `cmsis-dap.cfg`, `cmsis-dap-v2.cfg`, or adapter-specific configs.

## Serial

List COM ports:

```powershell
[System.IO.Ports.SerialPort]::GetPortNames()
```

Send text:

```powershell
python .\skills\embedded-stm32-labs-windows\scripts\serial_tool.py --port COM5 --text "HELLO`r`n"
```

Send HEX:

```powershell
python .\skills\embedded-stm32-labs-windows\scripts\serial_tool.py --port COM5 --hex "BB 02 03 00 CC"
```

If serial send fails, close PuTTY/MobaXterm/other terminal first.

## Windows Path Rules

- Quote paths with spaces.
- Prefer forward slashes in Makefile variables.
- Use `where openocd`, `where arm-none-eabi-gcc`, and `where python` for diagnosis.
- Use `Get-PnpDevice -PresentOnly | Select FriendlyName,InstanceId` to inspect USB devices if OpenOCD cannot see CMSIS-DAP.
