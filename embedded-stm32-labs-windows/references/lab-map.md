# Lab Map

Use this as the first guide-level reference. If exact wording is needed, read `docs/guides/guide-kb/tasks/experiment-XX-tasks.md`.

## Experiment 1: Environment And Board

Goal: create project, configure `STM32F103ZCTx / LQFP144`, flash through CMSIS-DAP, blink `PF0`.

Good extension: running LEDs, RGB, 7-seg name/student number display.

## Experiment 2: GPIO

Goal: GPIO input/output, running LEDs, keys, 7-seg, buzzer, RGB.

Recommended implementation: single project with mode switching; reuse `PF0~PF7`, `PE0/PE1/PD6/PD7`, `PB8`, `PB13~PB15`, 7-seg scan.

## Experiment 3: EXTI

Goal: external interrupts and NVIC priority.

Tasks:

- Running LED 0.2s; KB1 EXTI makes R flash 5 times.
- Add KB2 EXTI making G flash 5 times.
- Different preemption priorities: KB1 can interrupt KB2.
- Same preemption, different response priority: no nesting, pending order only.
- Short `PE0` and `PE1` to trigger near-simultaneous events and observe priority.
- Main RGB loop; KB1 doorbell; KB2 motor clockwise, KB2 higher priority.

## Experiment 4: USART Async

Goal: `USART1`, `115200 8N1`, polling, interrupt, buffers, simple protocol.

Tasks:

- Polling: receive one char, return char+1; `Y/y` LEDs all on, `N/n` all off, others running LED; redirect `printf/scanf`.
- Interrupt: receive one char, return char+1; `Y/y`, `N/n`; other chars display ASCII as `XXH`.
- TX/RX buffers; send byte/word/u32/string; echo received string and display it.
- 5-byte protocol controlling buzzer, motor, running LED, 7-seg:
  `AA 01 00 xx CC`, `AA 01 01 xx CC`, `AA 02 02 xx CC`, `AA 02 03 xx CC`,
  `BB 01 01 xx CC`, `BB 01 02 xx CC`, `BB 02 03 xx CC`, `BB 02 04 xx CC`.
- Optional ADD8: `55 01 D0...D7 CRC`, `CRC = 0 - sum(55,01,D0..D7)` low 8 bits.

## Experiment 5: DMA

Goal: DMA-driven serial transfer, usually `USART2 + DMA`.

Tasks:

- DMA receive a string and send it back; compare single send vs repeated send.
- If received chars include digits, scroll numeric chars on 7-seg; echo other chars.
- Heartbeat program: count KB1 and KB2 presses, display counters on 7-seg.
- Package counter1/counter2 into a protocol frame and send by DMA; serial output must match 7-seg display.

Likely STM32F103 DMA mapping:

- `USART2_RX`: `DMA1_Channel6`
- `USART2_TX`: `DMA1_Channel7`

Verify against the exact HAL device header or reference manual when implementing.

## Experiment 6: Timer

Goal: `TIM3`, delay/periodic interrupt, LED blink, 7-seg clock, PWM, input capture.

Recommended implementation: one firmware with modes for 1-second tick, clock display, RGB PWM breathing, pulse capture/counting.

## Experiment 7: ADC

Goal: sample analog voltage, often `PA3`, convert to voltage, display/send value.

Recommended implementation: single channel first, then rolling average and threshold display.

## Experiment 8: uC/OS

Goal: RTOS task creation and scheduling; display student number; tasks for serial, buzzer, motor or other board peripherals.

Recommended implementation: keep drivers from previous labs; focus on tasks, priorities, stack sizes, and synchronized display.
