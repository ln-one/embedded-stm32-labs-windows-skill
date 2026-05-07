# Board Facts

Default board: `STM32F103ZCT6`, `LQFP144`, Cortex-M3.

Command-line route should target `CMSIS-DAP / DAP-Link` through OpenOCD. Serial uses onboard `CH340`.

## Fixed Pins

| Resource | Pins | Active level / note |
| --- | --- | --- |
| Running LEDs D1-D8 | `PF0~PF7` | high = on |
| 7-seg digit select | `PF8~PF15` | low = selected |
| 7-seg 74HC595 | `PA5`, `PA7`, `PA8` | serial segment control |
| RGB | `PB13`, `PB14`, `PB15` | low = on |
| Keys KB1-KB4 | `PE0`, `PE1`, `PD6`, `PD7` | pressed = low |
| Buzzer | `PB8` | square wave/PWM capable |
| USART1 | `PA9` TX, `PA10` RX | through CH340 |
| ADC inputs | `PA0`, `PA1`, `PA2`, `PA3` | analog mode |
| Motor fallback | `PD12`, `PD13` | L9110S IA/IB, verify on local board |

## Stable Pitfalls

- RGB is low-active, unlike running LEDs.
- 7-seg display is dynamic scanned; keep scan running in main loop or timer.
- Key inputs are low-active and need debounce.
- EXTI lines share IRQ ranges: `EXTI0`, `EXTI1`, `EXTI9_5` for PD6/PD7.
- Serial port may appear as `COMx`, `usbserial`, or `usbmodem`; always enumerate.
- Only one program can hold a COM port at a time.
