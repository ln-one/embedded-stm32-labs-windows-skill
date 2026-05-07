# Implementation Playbook

## Fast Start For A New Experiment

1. Read the task list for the target experiment.
2. Pick the closest completed project:
   - GPIO/display base: experiment 1 `name-badge-demo` or experiment 2.
   - EXTI base: experiment 3.
   - USART base: experiment 4.
   - DMA base: experiment 4 plus DMA HAL sources and MSP changes.
3. Create `experiments/experimentX/code/<project-name>`.
4. Keep one project with explicit modes if the guide has multiple small programs.
5. Add `README.md`, `OPERATION_GUIDE.md`, `notes/implementation-notes.md`, `report/report-draft.md`.

## Firmware Pattern

- Put peripheral init in `MX_*_Init`.
- Put mode logic in small `process_*` functions.
- Keep display scan non-blocking in main loop or timer.
- Keep serial RX ISR short: push byte, restart IT/DMA, process in main loop.
- For DMA RX, use idle-line detection or fixed-size buffers when appropriate.
- Use hardware abstraction macros for pins and active levels.

## Validation Pattern

Always run:

```powershell
mingw32-make
```

Then, when hardware is connected:

```powershell
openocd -f interface/cmsis-dap.cfg -f target/stm32f1x.cfg -c "init; targets; exit"
```

Then flash:

```powershell
openocd -f interface/cmsis-dap.cfg -f target/stm32f1x.cfg -c "program build\PROJECT.elf verify reset exit"
```

For serial labs, use `serial_tool.py` for repeatable test frames.

## What To Ask The Student

Ask one of these at a time:

- What COM ports are listed?
- What did OpenOCD print after `targets`?
- Did the board reset after flash?
- What does the 7-seg show?
- Which LEDs are on or moving?
- Did the buzzer/motor react?
- What exact serial text came back?

## Experiment 5 Preferred Design

For a full-score DMA lab:

- Use `USART2` if pins are available on the board; otherwise document why `USART1` is used.
- Configure `USART2_TX` DMA and `USART2_RX` DMA.
- RX path: DMA into buffer; on complete or idle event, copy out data and restart DMA.
- TX path: send echo/protocol frames with `HAL_UART_Transmit_DMA`.
- Display path: extract digits from received data; roll them through 7-seg.
- Heartbeat path: debounce KB1/KB2; count presses; display counters.
- Protocol path: frame counters as bytes plus checksum; send via DMA at a fixed interval.

## Minimum Report Evidence

Include:

- task coverage table,
- pin table,
- USART/DMA/TIM/ADC parameter table as relevant,
- key code snippets with function names,
- observed board behavior,
- problems and fixes,
- answers to guide thinking questions.
