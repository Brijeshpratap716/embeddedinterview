---
slug: communication-protocols
title: Communication Protocols
icon: 📡
level: Intermediate
order: 7
desc: UART, RS-232/RS-485, SPI, I2C, I3C, I2S, CAN, CAN FD, LIN, USB, Modbus, Ethernet, TCP/UDP, MQTT, BLE and wireless IoT. Frames, timing, arbitration, error handling and how to choose.
---
You will almost certainly be asked to compare UART, SPI and I2C, then pushed on one of them in detail. Automotive roles add CAN and LIN; Linux roles add USB and Ethernet; IoT roles add MQTT and wireless. Each answer gives the short version first, then the details and the follow-ups interviewers ask.


### all about UART {M}

# UART – Complete interview preparation

## 1. What is UART?

**UART (Universal Asynchronous Receiver/Transmitter)** is a hardware peripheral that enables serial communication between two devices without requiring a shared clock signal.

It converts parallel data from the CPU into serial bits for transmission and converts received serial bits back into parallel data.

| Feature | UART |
|---|---|
| Communication | Serial, asynchronous |
| Signals | TX, RX, common GND |
| Clock line | Not required |
| Direction | Full duplex |
| Common baud rates | 9600, 115200, 921600 |
| Communication type | Typically point-to-point |
| Data order | Usually LSB first |
| Addressing | No built-in addressing |
| Hardware flow control | Optional RTS/CTS |

## 2. Why do we use UART?

- Simple communication with minimal wiring.
- Debugging and printing kernel or bootloader logs.
- Communication with GPS, Bluetooth, GSM and other modules.
- Firmware downloading and bootloader communication.
- Communication between microcontrollers.
- Serial console access in embedded Linux.

Unlike SPI and I2C, UART does not require a separate clock line.

## 3. UART architecture and live data flow

<div data-uart-animation="" style="border:1px solid #94a3b8;border-radius:8px;padding:8px;margin:16px 0">
<strong>Animated UART transmission — ASCII 'A' (0x41)</strong>
<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 350" width="100%" role="img" aria-label="Animated UART transmission from CPU through TX and RX shift registers" style="display:block;color:inherit"><rect x="5" y="10" width="295" height="135" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><rect x="380" y="10" width="295" height="135" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="152" y="31" text-anchor="middle" font-size="15" fill="#3b82f6">Device A — Transmitter</text><text x="527" y="31" text-anchor="middle" font-size="15" fill="#10b981">Device B — Receiver</text><rect x="15" y="50" width="72" height="65" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="51" y="74" text-anchor="middle" font-size="12" fill="currentColor">CPU</text><text x="51" y="96" text-anchor="middle" font-size="11" fill="currentColor">0x41</text><rect x="104" y="50" width="77" height="65" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="142.5" y="74" text-anchor="middle" font-size="12" fill="currentColor">TX FIFO</text><text x="142.5" y="96" text-anchor="middle" font-size="11" fill="currentColor">8-bit data</text><rect x="198" y="50" width="91" height="65" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="243.5" y="74" text-anchor="middle" font-size="12" fill="currentColor">TX shift</text><text x="243.5" y="96" text-anchor="middle" font-size="11" fill="currentColor">register</text><rect x="391" y="50" width="91" height="65" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="436.5" y="74" text-anchor="middle" font-size="12" fill="currentColor">RX shift</text><text x="436.5" y="96" text-anchor="middle" font-size="11" fill="currentColor">register</text><rect x="499" y="50" width="77" height="65" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="537.5" y="74" text-anchor="middle" font-size="12" fill="currentColor">RX FIFO</text><text x="537.5" y="96" text-anchor="middle" font-size="11" fill="currentColor" data-uart-fifo="">Waiting</text><rect x="593" y="50" width="72" height="65" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="629" y="74" text-anchor="middle" font-size="12" fill="currentColor">CPU</text><text x="629" y="96" text-anchor="middle" font-size="11" fill="currentColor" data-uart-cpu="">—</text><path d="M87 82L104 82" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M97 78L104 82L97 86" fill="none" stroke="#94a3b8"/><path d="M181 82L198 82" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M191 78L198 82L191 86" fill="none" stroke="#94a3b8"/><path d="M289 82L391 82" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M384 78L391 82L384 86" fill="none" stroke="#94a3b8"/><path d="M482 82L499 82" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M492 78L499 82L492 86" fill="none" stroke="#94a3b8"/><path d="M576 82L593 82" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M586 78L593 82L586 86" fill="none" stroke="#94a3b8"/><text x="310" y="65" text-anchor="middle" font-size="11" fill="#3b82f6">TX</text><text x="370" y="65" text-anchor="middle" font-size="11" fill="#10b981">RX</text><g data-uart-moving="" transform="translate(306 82)"><circle r="12" fill="#f59e0b"/><text data-uart-bit="" text-anchor="middle" y="4" font-size="13" font-weight="bold" fill="#172033">0</text></g><path d="M152 145V159H527V145" fill="none" stroke="#94a3b8" stroke-dasharray="4 3"/><text x="340" y="173" text-anchor="middle" font-size="11" fill="currentColor">Common GND</text><text x="340" y="198" text-anchor="middle" font-size="14" fill="currentColor">Serial waveform: 8N1</text><rect data-uart-slot="" x="80" y="208" width="54" height="98" rx="3" fill="#f59e0b" fill-opacity=".15"/><path d="M80 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="107" y="220" text-anchor="middle" font-size="11" fill="currentColor">Start</text><text x="107" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M134 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="161" y="220" text-anchor="middle" font-size="11" fill="currentColor">D0</text><text x="161" y="296" text-anchor="middle" font-size="11" fill="currentColor">1</text><path d="M188 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="215" y="220" text-anchor="middle" font-size="11" fill="currentColor">D1</text><text x="215" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M242 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="269" y="220" text-anchor="middle" font-size="11" fill="currentColor">D2</text><text x="269" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M296 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="323" y="220" text-anchor="middle" font-size="11" fill="currentColor">D3</text><text x="323" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M350 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="377" y="220" text-anchor="middle" font-size="11" fill="currentColor">D4</text><text x="377" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M404 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="431" y="220" text-anchor="middle" font-size="11" fill="currentColor">D5</text><text x="431" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M458 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="485" y="220" text-anchor="middle" font-size="11" fill="currentColor">D6</text><text x="485" y="296" text-anchor="middle" font-size="11" fill="currentColor">1</text><path d="M512 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="539" y="220" text-anchor="middle" font-size="11" fill="currentColor">D7</text><text x="539" y="296" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M566 209V306" stroke="#94a3b8" stroke-opacity=".35" stroke-dasharray="3 4"/><text x="593" y="220" text-anchor="middle" font-size="11" fill="currentColor">Stop</text><text x="593" y="296" text-anchor="middle" font-size="11" fill="currentColor">1</text><text x="54" y="220" text-anchor="middle" font-size="11" fill="currentColor">Idle</text><text x="18" y="244" text-anchor="middle" font-size="11" fill="currentColor">1</text><text x="18" y="276" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M34 240H80V272H134V240H188V272H458V240H512V272H566V240H652" fill="none" stroke="#10b981" stroke-width="3" stroke-linejoin="round"/><path data-uart-cursor="" d="M107 228V283" stroke="#f59e0b" stroke-width="2"/><text data-uart-phase="" x="340" y="331" font-size="14" text-anchor="middle" font-weight="bold" fill="#d97706">Start bit: 0</text></svg></div>
<div style="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:12px;font-size:12px"><span>Frame: 10 bits · LSB first · slowed for demonstration</span><button type="button" data-uart-pause="" style="border:1px solid #94a3b8;border-radius:6px;background:transparent;color:inherit;padding:5px 12px;cursor:pointer">Pause</button></div>
</div>

## 4. How does UART work internally?

Suppose the CPU wants to transmit character `A` (ASCII `0x41`).

1. CPU writes `0x41` into the TX data register or FIFO.
2. UART loads the data into its TX shift register.
3. UART sends a start bit (`0`).
4. Shift register transmits eight data bits, usually LSB first.
5. UART sends an optional parity bit.
6. UART sends the stop bit (`1`).
7. Receiver detects the start bit and samples incoming bits using its local baud-rate clock.
8. RX shift register reconstructs `0x41`.
9. Data moves into the RX FIFO.
10. CPU reads the received data through polling, interrupt or DMA.

## 5. UART frame format

<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 112" width="100%" role="img" aria-label="UART frame for ASCII A" style="display:block;color:inherit"><rect x="5" y="25" width="56" height="50" rx="6" fill="#64748b" fill-opacity=".09" stroke="#64748b"/><text x="33" y="17" text-anchor="middle" font-size="12" fill="currentColor">Start</text><text x="33" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="64" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="92" y="17" text-anchor="middle" font-size="12" fill="currentColor">D0</text><text x="92" y="56" text-anchor="middle" font-size="20" fill="currentColor">1</text><rect x="123" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="151" y="17" text-anchor="middle" font-size="12" fill="currentColor">D1</text><text x="151" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="182" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="210" y="17" text-anchor="middle" font-size="12" fill="currentColor">D2</text><text x="210" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="241" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="269" y="17" text-anchor="middle" font-size="12" fill="currentColor">D3</text><text x="269" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="300" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="328" y="17" text-anchor="middle" font-size="12" fill="currentColor">D4</text><text x="328" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="359" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="387" y="17" text-anchor="middle" font-size="12" fill="currentColor">D5</text><text x="387" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="418" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="446" y="17" text-anchor="middle" font-size="12" fill="currentColor">D6</text><text x="446" y="56" text-anchor="middle" font-size="20" fill="currentColor">1</text><rect x="477" y="25" width="56" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="505" y="17" text-anchor="middle" font-size="12" fill="currentColor">D7</text><text x="505" y="56" text-anchor="middle" font-size="20" fill="currentColor">0</text><rect x="536" y="25" width="56" height="50" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="564" y="17" text-anchor="middle" font-size="12" fill="currentColor">Stop</text><text x="564" y="56" text-anchor="middle" font-size="20" fill="currentColor">1</text><text x="300" y="95" text-anchor="middle" font-size="13" fill="currentColor">8 data bits — LSB first · Transmission order →</text></svg></div>

*Example: 0x41 = 01000001 in binary, transmitted as 10000010, LSB first.*

| Field | Purpose |
|---|---|
| Idle | Logic HIGH |
| Start bit | Logic LOW, starts synchronization |
| Data bits | Usually 5–9 bits, depending on hardware |
| Parity bit | Optional error detection |
| Stop bit | Logic HIGH, marks frame completion |

**8N1** means 8 data bits, no parity and 1 stop bit.

## 6. How are two UART devices connected?

<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 160" width="100%" role="img" aria-label="UART crossed TX RX and ground wiring" style="display:block;color:inherit"><rect x="8" y="12" width="100" height="135" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><rect x="232" y="12" width="100" height="135" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="58" y="34" text-anchor="middle" font-size="12" fill="currentColor">Device A</text><text x="282" y="34" text-anchor="middle" font-size="12" fill="currentColor">Device B</text><text x="88" y="63" text-anchor="middle" font-size="12" fill="currentColor">TX</text><text x="88" y="103" text-anchor="middle" font-size="12" fill="currentColor">RX</text><text x="85" y="133" text-anchor="middle" font-size="12" fill="currentColor">GND</text><text x="252" y="63" text-anchor="middle" font-size="12" fill="currentColor">TX</text><text x="252" y="103" text-anchor="middle" font-size="12" fill="currentColor">RX</text><text x="255" y="133" text-anchor="middle" font-size="12" fill="currentColor">GND</text><path d="M108 59H135L207 99H232M224 94L232 99L224 104" stroke="#3b82f6" stroke-width="2.5" fill="none"/><path d="M232 59H205L133 99H108M116 94L108 99L116 104" stroke="#10b981" stroke-width="2.5" fill="none"/><path d="M108 129L232 129" stroke="#94a3b8" stroke-width="2" fill="none"/></svg></div>

*TX connects to RX and RX connects to TX. Both devices need compatible voltage levels and matching UART configurations.*

## 7. Baud rate and transmission speed

Baud rate represents the number of symbols transmitted per second. In conventional binary UART, one symbol represents one bit.

<div data-uart-calculator="" style="border:1px solid #94a3b8;border-radius:8px;padding:14px;margin:16px 0"><strong>Interactive UART speed calculator</strong><div style="display:flex;flex-wrap:wrap;gap:12px;margin:12px 0"><label>Baud rate <select data-uart-baud="" aria-label="baud" style="max-width:100%;padding:5px;border:1px solid #94a3b8;border-radius:5px;background:transparent;color:inherit"><option value="9600">9,600</option><option value="19200">19,200</option><option value="38400">38,400</option><option value="57600">57,600</option><option value="115200" selected>115,200</option><option value="921600">921,600</option><option value="1000000">1,000,000</option></select></label><label>Data bits <select data-uart-data="" aria-label="data" style="max-width:100%;padding:5px;border:1px solid #94a3b8;border-radius:5px;background:transparent;color:inherit"><option value="5">5</option><option value="6">6</option><option value="7">7</option><option value="8" selected>8</option><option value="9">9</option></select></label><label>Parity <select data-uart-parity="" aria-label="parity" style="max-width:100%;padding:5px;border:1px solid #94a3b8;border-radius:5px;background:transparent;color:inherit"><option value="0" selected>None</option><option value="1">Enabled</option></select></label><label>Stop bits <select data-uart-stop="" aria-label="stop" style="max-width:100%;padding:5px;border:1px solid #94a3b8;border-radius:5px;background:transparent;color:inherit"><option value="1" selected>1</option><option value="2">2</option></select></label></div><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px"><div>One bit duration<br><strong data-uart-bit-time="">8.68 µs</strong></div><div>One frame duration<br><strong data-uart-frame-time="">86.81 µs</strong></div><div>Frames per second<br><strong data-uart-fps="">11,520</strong></div><div>Payload efficiency<br><strong data-uart-eff="">80.0%</strong></div></div><div data-uart-bar="" style="display:flex;gap:3px;margin-top:12px;height:12px"><span style="flex:1;background:#64748b"></span><span style="flex:8;background:#2563eb"></span><span style="flex:1;background:#059669"></span></div><small>Gray: Start · Blue: Data · Amber: Parity · Green: Stop</small></div>

For 115200 baud with 8N1 configuration:

- Total bits per frame = 1 + 8 + 1 = 10.
- Maximum throughput = 115200 / 10 = **11,520 bytes/sec**.
- One byte transmission time = 86.8 µs.

## 8. How does UART synchronize without a clock?

Both transmitter and receiver have their own clocks and are configured for the same baud rate.

The receiver detects the falling edge of the start bit and uses **oversampling**, commonly 8x or 16x, to sample near the center of each bit.

<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 151" width="100%" role="img" aria-label="UART 16x oversampling" style="display:block;color:inherit"><text x="49" y="15" text-anchor="middle" font-size="11" fill="currentColor">UART signal</text><path d="M10 30H45V70H141V30H237V70H333" fill="none" stroke="#3b82f6" stroke-width="2.5"/><path d="M48 87V95" stroke="#94a3b8"/><path d="M54 87V95" stroke="#94a3b8"/><path d="M60 87V95" stroke="#94a3b8"/><path d="M66 87V95" stroke="#94a3b8"/><path d="M72 87V95" stroke="#94a3b8"/><path d="M78 87V95" stroke="#94a3b8"/><path d="M84 87V95" stroke="#94a3b8"/><path d="M90 87V104" stroke="#10b981"/><path d="M96 87V104" stroke="#10b981"/><path d="M102 87V104" stroke="#10b981"/><path d="M108 87V95" stroke="#94a3b8"/><path d="M114 87V95" stroke="#94a3b8"/><path d="M120 87V95" stroke="#94a3b8"/><path d="M126 87V95" stroke="#94a3b8"/><path d="M132 87V95" stroke="#94a3b8"/><path d="M138 87V95" stroke="#94a3b8"/><path d="M144 87V95" stroke="#94a3b8"/><path d="M150 87V95" stroke="#94a3b8"/><path d="M156 87V95" stroke="#94a3b8"/><path d="M162 87V95" stroke="#94a3b8"/><path d="M168 87V95" stroke="#94a3b8"/><path d="M174 87V95" stroke="#94a3b8"/><path d="M180 87V95" stroke="#94a3b8"/><path d="M186 87V104" stroke="#10b981"/><path d="M192 87V104" stroke="#10b981"/><path d="M198 87V104" stroke="#10b981"/><path d="M204 87V95" stroke="#94a3b8"/><path d="M210 87V95" stroke="#94a3b8"/><path d="M216 87V95" stroke="#94a3b8"/><path d="M222 87V95" stroke="#94a3b8"/><path d="M228 87V95" stroke="#94a3b8"/><path d="M234 87V95" stroke="#94a3b8"/><path d="M240 87V95" stroke="#94a3b8"/><path d="M246 87V95" stroke="#94a3b8"/><path d="M252 87V95" stroke="#94a3b8"/><path d="M258 87V95" stroke="#94a3b8"/><path d="M264 87V95" stroke="#94a3b8"/><path d="M270 87V95" stroke="#94a3b8"/><path d="M276 87V95" stroke="#94a3b8"/><path d="M282 87V104" stroke="#10b981"/><path d="M288 87V104" stroke="#10b981"/><path d="M294 87V104" stroke="#10b981"/><path d="M300 87V95" stroke="#94a3b8"/><path d="M306 87V95" stroke="#94a3b8"/><path d="M312 87V95" stroke="#94a3b8"/><path d="M318 87V95" stroke="#94a3b8"/><path d="M324 87V95" stroke="#94a3b8"/><path d="M330 87V95" stroke="#94a3b8"/><path d="M93 23V83" stroke="#10b981" stroke-dasharray="3 3"/><circle cx="93" cy="70" r="4" fill="#10b981"/><path d="M189 23V83" stroke="#10b981" stroke-dasharray="3 3"/><circle cx="189" cy="30" r="4" fill="#10b981"/><path d="M285 23V83" stroke="#10b981" stroke-dasharray="3 3"/><circle cx="285" cy="70" r="4" fill="#10b981"/><text x="93" y="120" text-anchor="middle" font-size="10" fill="currentColor">Start bit</text><text x="189" y="120" text-anchor="middle" font-size="10" fill="currentColor">Data bit 0</text><text x="285" y="120" text-anchor="middle" font-size="10" fill="currentColor">Data bit 1</text><text x="170" y="143" text-anchor="middle" font-size="11" fill="#10b981">Sampling near the center of each bit</text></svg></div>

*Illustration of 16x oversampling with three central samples. The exact sampling algorithm depends on the UART controller.*

For 115200 baud with 16x oversampling:

Receiver sampling frequency = 115200 × 16 = **1.8432 MHz**.

The receiver resynchronizes at the beginning of each frame, preventing clock differences from accumulating indefinitely.

## 9. UART transmission methods

<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 510 120" width="100%" role="img" aria-label="UART polling, interrupts and DMA" style="display:block;color:inherit"><text x="85" y="14" text-anchor="middle" font-size="13" fill="currentColor">Polling</text><rect x="20" y="23" width="130" height="29" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="85" y="42" text-anchor="middle" font-size="11" fill="currentColor">CPU</text><path d="M85 52L85 82" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="111" y="69" text-anchor="middle" font-size="10" fill="#d97706">Check</text><rect x="20" y="82" width="130" height="29" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="85" y="101" text-anchor="middle" font-size="11" fill="currentColor">UART status</text><text x="255" y="14" text-anchor="middle" font-size="13" fill="currentColor">Interrupt</text><rect x="190" y="23" width="130" height="29" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="255" y="42" text-anchor="middle" font-size="11" fill="currentColor">CPU / ISR</text><path d="M255 52L255 82" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="281" y="69" text-anchor="middle" font-size="10" fill="#d97706">IRQ</text><rect x="190" y="82" width="130" height="29" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="255" y="101" text-anchor="middle" font-size="11" fill="currentColor">UART FIFO</text><text x="425" y="14" text-anchor="middle" font-size="13" fill="currentColor">DMA</text><rect x="360" y="23" width="130" height="29" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="425" y="42" text-anchor="middle" font-size="11" fill="currentColor">RAM buffer</text><path d="M425 52L425 82" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="451" y="69" text-anchor="middle" font-size="10" fill="#d97706">DMA</text><rect x="360" y="82" width="130" height="29" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="425" y="101" text-anchor="middle" font-size="11" fill="currentColor">UART FIFO</text></svg></div>

**Polling**

CPU continuously checks UART status registers. Simple but wastes CPU cycles.

**Interrupt**

UART generates an interrupt when data is available or the TX FIFO needs refilling.

**DMA**

DMA transfers data between RAM and UART with minimal CPU intervention. Best suited for high-volume transfers.

## 10. Important UART registers

Register names vary between controllers.

| Register | Purpose |
|---|---|
| TX data register | Holds data to transmit |
| RX data register | Holds received data |
| Status register | TX empty, RX ready and errors |
| Control register | Enable UART, TX, RX and interrupts |
| Baud rate register | Configures baud rate |
| Shift register | Parallel-to-serial or serial-to-parallel conversion |
| FIFO control register | FIFO configuration and thresholds |
| Interrupt registers | Interrupt status and configuration |

## 11. UART errors

| Error | Reason |
|---|---|
| Parity error | Received parity does not match |
| Framing error | Expected stop bit is not HIGH |
| Overrun error | New data arrives before receive storage is available |
| Noise error | Noise causes inconsistent sampling, if supported |
| Break condition | RX remains LOW longer than a normal character frame |
| Baud rate mismatch | TX and RX timing differences cause incorrect sampling |

## 12. UART flow control

Flow control prevents a fast transmitter from overwhelming a slow receiver.

<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 184" width="100%" role="img" aria-label="UART hardware RTS CTS flow control" style="display:block;color:inherit"><rect x="5" y="6" width="92" height="168" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><rect x="243" y="6" width="92" height="168" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="51" y="25" text-anchor="middle" font-size="12" fill="currentColor">Device A</text><text x="289" y="25" text-anchor="middle" font-size="12" fill="currentColor">Device B</text><text x="78" y="51" text-anchor="middle" font-size="11" fill="currentColor">TX</text><text x="263" y="51" text-anchor="middle" font-size="11" fill="currentColor">RX</text><path d="M97 47L243 47" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M235 43L243 47L235 51" stroke="#3b82f6" fill="none"/><text x="78" y="78" text-anchor="middle" font-size="11" fill="currentColor">RX</text><text x="263" y="78" text-anchor="middle" font-size="11" fill="currentColor">TX</text><path d="M97 74L243 74" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M105 70L97 74L105 78" stroke="#3b82f6" fill="none"/><text x="78" y="105" text-anchor="middle" font-size="11" fill="currentColor">RTS</text><text x="263" y="105" text-anchor="middle" font-size="11" fill="currentColor">CTS</text><path d="M97 101L243 101" stroke="#d97706" stroke-width="2" fill="none"/><path d="M235 97L243 101L235 105" stroke="#d97706" fill="none"/><text x="78" y="132" text-anchor="middle" font-size="11" fill="currentColor">CTS</text><text x="263" y="132" text-anchor="middle" font-size="11" fill="currentColor">RTS</text><path d="M97 128L243 128" stroke="#d97706" stroke-width="2" fill="none"/><path d="M105 124L97 128L105 132" stroke="#d97706" fill="none"/><text x="78" y="159" text-anchor="middle" font-size="11" fill="currentColor">GND</text><text x="263" y="159" text-anchor="middle" font-size="11" fill="currentColor">GND</text><path d="M97 155L243 155" stroke="#94a3b8" stroke-width="2" fill="none"/></svg></div>

*Hardware flow control using crossed RTS/CTS signals.*

**Hardware flow control:** RTS (Request to Send) and CTS (Clear to Send). In common automatic flow-control implementations, a receiver signals its readiness, and the transmitter checks CTS before transmitting.

**Software flow control:** XON (`0x11`) resumes transmission and XOFF (`0x13`) requests the transmitter to stop.

---

# Top 35 UART interview questions and answers

## Basic interview questions

| Question | Short answer |
|---|---|
| 1. What is UART? | Asynchronous serial communication hardware. |
| 2. Why is UART asynchronous? | No shared clock signal between devices. |
| 3. Is UART full duplex? | Yes, TX and RX operate independently. |
| 4. Why is the start bit required? | To synchronize the receiver with the incoming frame. |
| 5. Why is the stop bit required? | To mark frame completion and allow detection of framing errors. |
| 6. What is 8N1? | Eight data bits, no parity, one stop bit. |
| 7. What is the UART idle state? | Logic HIGH in conventional UART signaling. |
| 8. Which bit is transmitted first? | Usually LSB. |
| 9. What is a baud rate? | Number of symbols transmitted per second. |
| 10. What is USART? | A peripheral supporting both synchronous and asynchronous communication. |
| 11. Does UART support addressing? | Standard UART has no built-in device addressing. |
| 12. Does UART provide acknowledgement? | No. It must be implemented at the protocol level. |

## Intermediate interview questions

| Question | Short answer |
|---|---|
| 13. How does UART synchronize? | Start-bit detection and local-clock sampling. |
| 14. What is oversampling? | Sampling multiple times during each bit period. |
| 15. Why sample at the center of a bit? | To reduce errors caused by timing differences and signal transitions. |
| 16. What happens if baud rates differ? | Sampling drifts, potentially causing corrupted data or framing errors. |
| 17. What is even parity? | Parity bit makes the total number of ones even. |
| 18. Can parity detect all errors? | No. It misses errors involving an even number of flipped bits. |
| 19. What is a FIFO? | Hardware buffer holding multiple bytes before processing. |
| 20. What is a shift register? | Converts parallel data into serial bits or vice versa. |
| 21. What causes RX overrun? | CPU or DMA fails to drain receive storage quickly enough. |
| 22. What is RTS/CTS? | Hardware-based flow control. |
| 23. What is XON/XOFF? | Software-based flow control. |
| 24. What is the maximum UART distance? | Depends on voltage levels, baud rate, cable and electrical interface. |

## Advanced and scenario-based interview questions

| Question | Short answer |
|---|---|
| 25. How is baud rate generated? | By dividing the peripheral input clock using a baud-rate generator. |
| 26. What baud-rate mismatch is acceptable? | Depends on frame length and sampling hardware; commonly designed for approximately 1–2% error per endpoint or less. |
| 27. Difference between TXE and TC? | TXE means the transmit data register is empty; TC means transmission, including the final stop bit, is complete. Exact flags vary by controller. |
| 28. How do you receive variable-length UART data using DMA? | Circular DMA, idle-line detection, timeout or protocol-level framing. |
| 29. Why use a ring buffer in a UART driver? | To decouple hardware reception from application processing. |
| 30. How do you prevent data loss in UART ISR? | Drain FIFO promptly, minimize ISR latency, use DMA or flow control. |
| 31. Can UART wake a CPU from sleep? | Yes, if the controller and power configuration support UART wake-up. |
| 32. How do you test UART without another device? | Connect TX to RX and perform a loopback test. |
| 33. How do you debug corrupted UART data? | Check baud rate, clock, frame settings, voltage levels and waveform. |
| 34. How do you make UART communication reliable? | Add CRC, packet framing, sequence numbers, ACK and retry mechanisms. |
| 35. Is UART the same as RS232 or RS485? | No. UART defines serial framing, while RS232 and RS485 define electrical signaling characteristics. |

## 13. UART vs SPI vs I2C

| Feature | UART | SPI | I2C |
|---|---|---|---|
| Clock | Asynchronous | Synchronous | Synchronous |
| Basic signals | 2 | 4 | 2 |
| Signals | TX, RX | MOSI, MISO, SCLK, CS | SDA, SCL |
| Duplex | Full | Full | Half |
| Addressing | No | Chip select | Yes |
| ACK | No | No standard ACK | Yes |
| Multiple devices | Not natively addressed | Yes | Yes |
| Typical speed | Kbps–Mbps | Mbps–100+ Mbps | 100 Kbps–3.4 Mbps in common bidirectional modes |
| Complexity | Low | Low | Moderate |
| Applications | Console, GPS | Flash, display | Sensors, EEPROM |

## 14. UART in Linux device drivers

<div style="max-width:740px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 450" width="100%" role="img" aria-label="Linux UART driver stack" style="display:block;color:inherit"><rect x="35" y="5" width="290" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="180" y="24" text-anchor="middle" font-size="13" fill="currentColor">User-space application</text><text x="180" y="42" text-anchor="middle" font-size="11" fill="currentColor">open(), read(), write(), ioctl()</text><path d="M180 55L180 68" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M176 63L180 68L184 63" fill="none" stroke="#94a3b8"/><rect x="35" y="69" width="290" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="180" y="88" text-anchor="middle" font-size="13" fill="currentColor">System call / VFS layer</text><text x="180" y="106" text-anchor="middle" font-size="11" fill="currentColor">File operations</text><path d="M180 119L180 132" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M176 127L180 132L184 127" fill="none" stroke="#94a3b8"/><rect x="35" y="133" width="290" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="180" y="152" text-anchor="middle" font-size="13" fill="currentColor">TTY subsystem</text><text x="180" y="170" text-anchor="middle" font-size="11" fill="currentColor">TTY buffers and line discipline</text><path d="M180 183L180 196" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M176 191L180 196L184 191" fill="none" stroke="#94a3b8"/><rect x="35" y="197" width="290" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="180" y="216" text-anchor="middle" font-size="13" fill="currentColor">Linux serial core</text><text x="180" y="234" text-anchor="middle" font-size="11" fill="currentColor">struct uart_port / struct uart_ops</text><path d="M180 247L180 260" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M176 255L180 260L184 255" fill="none" stroke="#94a3b8"/><rect x="35" y="261" width="290" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="180" y="280" text-anchor="middle" font-size="13" fill="currentColor">Platform-specific UART driver</text><text x="180" y="298" text-anchor="middle" font-size="11" fill="currentColor">8250, PL011, Qualcomm GENI</text><path d="M180 311L180 324" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M176 319L180 324L184 319" fill="none" stroke="#94a3b8"/><rect x="35" y="325" width="290" height="50" rx="6" fill="#3b82f6" fill-opacity=".09" stroke="#3b82f6"/><text x="180" y="344" text-anchor="middle" font-size="13" fill="currentColor">Hardware access</text><text x="180" y="362" text-anchor="middle" font-size="11" fill="currentColor">MMIO registers, IRQ, DMA</text><path d="M180 375L180 388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M176 383L180 388L184 383" fill="none" stroke="#94a3b8"/><rect x="35" y="389" width="290" height="50" rx="6" fill="#10b981" fill-opacity=".09" stroke="#10b981"/><text x="180" y="408" text-anchor="middle" font-size="13" fill="currentColor">UART controller</text><text x="180" y="426" text-anchor="middle" font-size="11" fill="currentColor">FIFO → Shift register → TX/RX</text></svg></div>

#### Important Linux UART driver functions

| Function | Purpose |
|---|---|
| `uart_add_one_port()` | Register a UART port with serial core |
| `startup()` | Initialize hardware and interrupts |
| `shutdown()` | Disable hardware resources |
| `start_tx()` | Start transmission |
| `stop_tx()` | Stop transmission |
| `stop_rx()` | Stop reception |
| `set_termios()` | Configure baud rate, parity and stop bits |
| `uart_insert_char()` | Insert a received character into TTY buffering |
| `tty_flip_buffer_push()` | Schedule received data delivery to the TTY layer |

Common Linux UART device nodes:

- `/dev/ttyS0` — Conventional serial ports.
- `/dev/ttyUSB0` — USB-to-serial converters.
- `/dev/ttyAMA0` — Common ARM PL011 UART.
- `/dev/ttyMSM0` — Some Qualcomm UART implementations.

## 15. Simple UART driver C code

#### Polling-based transmission

```c
void uart_send_char(char c)
{
    // Wait until TX register can accept data
    while (!(UART_STATUS & TX_EMPTY));

    UART_TX_REG = c;
}
```

#### Polling-based reception

```c
char uart_receive_char(void)
{
    // Wait until received data is available
    while (!(UART_STATUS & RX_READY));

    return UART_RX_REG;
}
```

These are illustrative bare-metal examples. Actual register addresses, flags and access methods depend on the hardware. Production drivers should also handle timeouts and errors.

## 16. How to debug UART communication?

**Oscilloscope**

Check voltage levels, noise, signal quality and bit duration.

**Logic analyzer**

Decode UART frames, verify baud rate, data, parity and stop bits.

**USB-to-UART converter**

Connect an embedded board to a PC using tools such as PuTTY, Minicom or Tera Term.

Linux debugging commands:

```bash
dmesg | grep -i tty

ls /dev/tty*

stty -F /dev/ttyUSB0 115200 cs8 -cstopb -parenb

minicom -D /dev/ttyUSB0 -b 115200
```

## 17. Most important topics for senior embedded engineers

<div data-uart-checklist="" style="border:1px solid #94a3b8;border-radius:8px;padding:14px;margin:16px 0"><strong>Interview preparation checklist</strong> <span data-uart-count="">0/10</span><progress data-uart-progress="" max="10" value="0" style="display:block;width:100%;margin:10px 0"></progress><label style="display:block;margin:6px 0"><input type="checkbox"> UART synchronization and oversampling</label><label style="display:block;margin:6px 0"><input type="checkbox"> Baud-rate generation and clock mismatch</label><label style="display:block;margin:6px 0"><input type="checkbox"> FIFO and shift register architecture</label><label style="display:block;margin:6px 0"><input type="checkbox"> Polling vs interrupt vs DMA</label><label style="display:block;margin:6px 0"><input type="checkbox"> Circular DMA and idle-line detection</label><label style="display:block;margin:6px 0"><input type="checkbox"> Ring buffer implementation and race conditions</label><label style="display:block;margin:6px 0"><input type="checkbox"> Framing, parity and overrun errors</label><label style="display:block;margin:6px 0"><input type="checkbox"> Hardware and software flow control</label><label style="display:block;margin:6px 0"><input type="checkbox"> Linux TTY and UART driver architecture</label><label style="display:block;margin:6px 0"><input type="checkbox"> UART debugging using an oscilloscope and logic analyzer</label></div>

**Best interview summary:** UART is a full-duplex, asynchronous serial communication peripheral that uses start and stop bits for frame synchronization. It converts parallel data into serial data using shift registers, uses local baud-rate clocks and oversampling for reception, and supports polling, interrupts, DMA and optional flow control for efficient communication.

<script>
(function(){
  const root = document.currentScript.parentElement;
  const animation = root.querySelector('[data-uart-animation]');
  if(animation){
    const get = name => animation.querySelector('[data-uart-'+name+']');
    const bits = [0,1,0,0,0,0,0,1,0,1];
    const names = ['Start bit','Data bit D0','Data bit D1','Data bit D2','Data bit D3','Data bit D4','Data bit D5','Data bit D6','Data bit D7','Stop bit'];
    let elapsed=0, previous=null, paused=window.matchMedia('(prefers-reduced-motion: reduce)').matches, raf=0;
    const button=get('pause');
    function render(){
      const t=elapsed%12000, i=Math.min(9,Math.floor(t/1000)), done=t>=10000;
      const fraction=done?1:(t%1000)/1000, x=80+54*i;
      get('slot').setAttribute('x',x);
      get('cursor').setAttribute('d','M'+(x+54*fraction)+' 228V283');
      get('moving').setAttribute('transform','translate('+(302+76*fraction)+' 82)');
      get('moving').setAttribute('opacity',done?'0':'1');
      get('bit').textContent=bits[i];
      get('phase').textContent=done?"Frame complete — received 0x41 ('A')":names[i]+': '+bits[i];
      get('fifo').textContent=done?'0x41':'Receiving';
      get('cpu').textContent=done?'0x41':'—';
    }
    function tick(now){if(paused)return;if(previous!==null)elapsed+=Math.min(now-previous,100);previous=now;render();raf=requestAnimationFrame(tick);}
    function sync(){button.textContent=paused?'Resume':'Pause';button.setAttribute('aria-pressed',String(paused));}
    button.addEventListener('click',function(){paused=!paused;sync();if(paused){cancelAnimationFrame(raf);}else{previous=null;raf=requestAnimationFrame(tick);}});
    sync();render();if(!paused)raf=requestAnimationFrame(tick);
  }
  const calc=root.querySelector('[data-uart-calculator]');
  if(calc){
    const get=name=>calc.querySelector('[data-uart-'+name+']');
    const update=()=>{const b=Number(get('baud').value),d=Number(get('data').value),p=Number(get('parity').value),s=Number(get('stop').value),f=1+d+p+s;
      get('bit-time').textContent=(1e6/b).toFixed(2)+' µs';get('frame-time').textContent=(f*1e6/b).toFixed(2)+' µs';get('fps').textContent=Math.round(b/f).toLocaleString('en-US');get('eff').textContent=(100*d/f).toFixed(1)+'%';
      const bar=get('bar');bar.replaceChildren();[[1,'#64748b'],[d,'#2563eb'],[p,'#f59e0b'],[s,'#059669']].filter(a=>a[0]).forEach(a=>{const span=document.createElement('span');span.style.flex=a[0];span.style.background=a[1];bar.append(span);});};
    calc.addEventListener('change',update);update();
  }
  const check=root.querySelector('[data-uart-checklist]');
  if(check)check.addEventListener('change',()=>{const n=check.querySelectorAll('input:checked').length;check.querySelector('[data-uart-count]').textContent=n+'/10';check.querySelector('[data-uart-progress]').value=n;});
})();
</script>

### Compare UART, SPI and I2C. {E}
UART, SPI and I2C are serial communication interfaces widely used to connect microcontrollers to sensors, displays, memory and other devices.

| Feature | UART | SPI | I2C |
|---|---|---|---|
| Clock | Asynchronous | Shared SCLK | Shared SCL |
| Signals | TX, RX | SCLK, MOSI, MISO, CS | SDA, SCL |
| Addressing | Not inherent | Chip-select signal | Device address |
| Duplex | Usually full | Usually full in standard four-wire form | Shared bidirectional data |
| Typical use | Console, serial modules | Flash, displays, fast ADC | Sensors, configuration |

#### 1. Wiring example

```text
UART: MCU TX --> device RX
      MCU RX <-- device TX

SPI:  MCU SCLK, MOSI, CS --> target
      MCU MISO          <-- target

I2C:  controller and targets share SDA and SCL
      both lines have pull-ups
```

A common ground and compatible voltage levels are also required.

#### 2. Practical selection

Use UART for an asynchronous debug console, SPI for high-throughput flash or display transfers, and I2C when multiple addressed low-speed devices share two signal wires.

**Interview takeaway:** UART needs matching serial settings, SPI needs matching mode and chip select, and I2C needs addressing, pull-ups and transaction acknowledgment. Actual throughput depends on clock rate and protocol overhead.

### How do you choose between UART, SPI and I2C for a project? {M}
Choose a serial interface by considering required throughput, pin count, number of devices, cable length, voltage levels and software complexity.

#### 1. Example design

| Requirement | Suitable starting choice |
|---|---|
| Debug console | UART |
| High-rate display pixel data | SPI or dedicated display interface |
| Several low-rate sensors | I2C |
| Fast serial flash | SPI/QSPI |
| Long noisy industrial cable | UART protocol with suitable transceiver, e.g. RS-485 |

#### 2. Throughput calculation

A UART configured at 115200 baud using 8N1 transfers ten bits per eight-bit data byte, giving at most 11,520 bytes/s before application overhead.

A standard SPI link clocked at 10 MHz transfers up to 1.25 MB/s per data line direction during continuous transfer. I2C at 400 kHz needs address, ACK and transaction overhead, so its application throughput is below the raw clock rate.

#### 3. Other constraints

Check target-supported speeds, electrical timing, bus loading, error handling, controller support and pin availability. I2C address conflicts may need an address strap or mux; SPI may require more chip-select pins.

**Interview takeaway:** Select the interface for the actual payload and hardware constraints, not solely the maximum advertised bit rate.

### What does a UART frame look like? {E}
A UART frame sends one character asynchronously using a start bit, data bits, optional parity and one or more stop bits.

#### 1. Example: 8N1

8 data bits, no parity, 1 stop bit. Standard UART idles high and starts a frame with a low bit. Data is commonly sent least significant bit first.

<div style="max-width:700px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 109" width="100%" role="img" aria-label="8N1 UART frame for 0xA5, start low, data LSB first, stop high">
<path d="M8 26 h27 V61" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M8 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="21.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">Idle</text><path d="M35 61 h27 V26" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M35 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="48.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">Start</text><path d="M62 26 h27 V61" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M62 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="75.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D0</text><path d="M89 61 h27 V26" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M89 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="102.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D1</text><path d="M116 26 h27 V61" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M116 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="129.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D2</text><path d="M143 61 h27 V61" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M143 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="156.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D3</text><path d="M170 61 h27 V26" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M170 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="183.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D4</text><path d="M197 26 h27 V61" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M197 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="210.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D5</text><path d="M224 61 h27 V26" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M224 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="237.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D6</text><path d="M251 26 h27 V26" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M251 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="264.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">D7</text><path d="M278 26 h27 V26" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M278 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="291.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">Stop</text><path d="M305 26 h27" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M305 20 V69" stroke="currentColor" stroke-opacity=".15"/><text x="318.5" y="84" font-size="9" text-anchor="middle" fill="currentColor">Idle</text><text x="170" y="103" font-size="10" text-anchor="middle" fill="currentColor">One bit period per interval; example 0xA5.</text></svg></div>

#### 2. Bit duration

At 9600 baud, one bit lasts approximately 104.17 microseconds. A ten-bit 8N1 frame lasts about 1.04 ms.

#### 3. Configuration

Both endpoints must agree on baud rate, data length, parity and stop configuration. A UART frame does not provide packet boundaries, addresses or strong error detection; higher-level protocols add these features.

**Interview takeaway:** The start edge synchronizes the receiver for each frame. Baud rate counts transmitted symbols, including framing overhead.

### How does a UART receiver sample bits, and how much baud-rate error is tolerated? {M}
A UART receiver detects the start-bit edge and samples the following bits using its own baud-rate clock. It often oversamples the input to locate bit centers and reject noise.

#### 1. Typical receive sequence

1. Detect a falling edge from idle high.
2. Validate the start bit near its center.
3. Sample successive data bits near their centers.
4. Check parity when enabled and verify the stop bit.

A receiver using 16× oversampling has 16 sampling-clock cycles per nominal bit, but the precise sampling/voting algorithm depends on the UART.

#### 2. Baud mismatch

Without a shared clock, transmitter and receiver timing errors accumulate across the frame. An idealized 8N1 receiver sampling the stop bit near 9.5 bit times has roughly half a bit of margin, giving an order-of-magnitude combined mismatch limit near 5% under ideal assumptions.

Real hardware has start-detection error, oversampling uncertainty, noise and clock tolerance; use the datasheet's specified limit, commonly much tighter than the ideal calculation.

#### 3. Example

At 115200 baud, the nominal bit interval is approximately 8.68 microseconds. A logic analyzer can measure transmitted bit width and compare against the configured rate.

**Interview takeaway:** UART resynchronizes at each start bit. Allowable baud error is a combined transmitter/receiver timing budget, not a universal fixed percentage.

### What are UART framing, parity and overrun errors? {M}
UART hardware reports receive errors when the received frame or software service behavior violates its expectations.

| Error | Meaning | Common cause |
|---|---|---|
| Framing | Expected stop bit not observed correctly | Wrong baud/configuration, noise, break |
| Parity | Received parity disagrees with calculated parity | Bit error, configuration mismatch |
| Overrun | New receive data cannot be stored because prior data was not serviced | ISR latency, FIFO full, slow consumer |

#### 1. Example ISR logic

```c
void uart_irq(void)
{
    uint32_t status = uart_read_status();

    if (status & ERROR_MASK)
        uart_handle_errors(status);

    while (uart_rx_ready())
        rx_push(uart_read_byte());
}
```

This is illustrative: register read/clear order and FIFO behavior depend on the UART. Bound ISR work and handle software-buffer overflow.

#### 2. Debugging

Verify baud, parity and stop-bit settings; inspect TX/RX waveforms; check FIFO interrupt thresholds and handler latency. DMA or a larger receive buffer can reduce service overruns, but does not fix electrical errors.

**Interview takeaway:** Framing and parity indicate receive-format problems; overrun means the receive path failed to keep up. Clear errors using the documented hardware sequence.

### What is hardware flow control? {E}
Hardware flow control prevents a serial transmitter from sending more data than the receiver can accept. UART implementations often use RTS and CTS signals.

#### 1. Concept

Each endpoint communicates receive readiness to the other endpoint. A transmitter checks its CTS input before sending more characters. On many UART peripherals, the receiver's RTS output signals readiness, but naming and polarity depend on the interface.

```text
Device A TX  ---> Device B RX
Device A RX  <--- Device B TX
Device A RTS ---> Device B CTS
Device A CTS <--- Device B RTS
```

#### 2. Why needed

A receiver may have limited FIFO or software-buffer capacity. Deasserting readiness before the buffer fills gives the transmitter time to stop. Bytes already in flight or in a transmission FIFO may still arrive.

#### 3. Alternatives

Software flow control uses in-band control characters such as XON/XOFF, which may require escaping for binary payloads. Application-level acknowledgments or credit-based protocols can provide additional flow control.

**Interview takeaway:** Flow control prevents overflow by coordinating sender and receiver, not by increasing UART speed. Configure signal polarity and account for in-flight bytes.

### How does RS-232 differ from RS-485 and TTL UART? {M}
UART describes asynchronous serial framing. TTL/CMOS UART, RS-232 and RS-485 describe different electrical signaling arrangements that can carry UART-framed data.

| Interface | Electrical signaling | Typical topology |
|---|---|---|
| MCU UART | Single-ended logic-level signals | Short board-level link |
| RS-232 | Bipolar single-ended signaling | Point-to-point |
| RS-485 | Differential signaling | Multipoint bus possible |

#### 1. Hardware example

```text
MCU UART TX/RX --> RS-485 transceiver --> twisted pair
                       |
                  DE / RE control
```

A half-duplex RS-485 transceiver may require driver-enable timing: enable before transmitting and release only after the final bit has completed.

#### 2. Electrical caution

Do not connect an RS-232 signal directly to a 3.3 V MCU pin. Use a suitable transceiver. For RS-485, termination and biasing must match the bus topology and transceiver requirements.

#### 3. Protocol distinction

RS-485 does not define application addressing or error checking. Modbus RTU is a common higher-level protocol carried over it.

**Interview takeaway:** UART is the framing mechanism; RS-232 and RS-485 are electrical standards. Choose the transceiver and topology separately from the serial protocol.

### What are the SPI modes (CPOL and CPHA)? {M}
SPI has four clock modes determined by clock polarity (CPOL) and clock phase (CPHA).

#### 1. Mode table

| Mode | CPOL | CPHA | Idle SCLK | Sample edge |
|---|---:|---:|---|---|
| 0 | 0 | 0 | Low | Rising |
| 1 | 0 | 1 | Low | Falling |
| 2 | 1 | 0 | High | Falling |
| 3 | 1 | 1 | High | Rising |

CPHA = 0 samples on the first active edge; CPHA = 1 samples on the second edge. Data is normally shifted on the opposite edge.

#### 2. Mode 0 timing

```text
CS   ----\__________________/----
SCLK _____/‾\_/‾\_/‾\_/‾\_____
          ^   ^   ^   ^
          sample rising edges
```

The first data bit must be valid before the first sampling edge. Setup and hold times must satisfy the target datasheet.

#### 3. Debugging wrong mode

A wrong CPHA may cause bit shifts or unstable samples. Wrong CPOL changes idle level and edge interpretation. Capture CS, SCLK and data with a logic analyzer and compare to the target timing diagram.

**Interview takeaway:** Configure both endpoints for the same SPI mode. CPOL defines idle level; CPHA defines which edge samples data.

### How do you choose and configure the SPI clock? {M}
The SPI controller generates SCLK. Its frequency must remain within both controller and target timing limits, including board-level signal integrity.

#### 1. Clock divider example

If a controller has a 48 MHz input clock and supported divisors 2, 4, 8, 16, and the target permits at most 10 MHz, divisor 8 gives 6 MHz. Divisor 4 gives 12 MHz and exceeds the target limit.

The formula and allowed divisors are controller-specific.

#### 2. Configuration procedure

Select CPOL/CPHA, bit order, word width, maximum frequency and chip-select timing from the target datasheet. Configure clocks and pins, then verify the actual signal on hardware.

#### 3. Linux SPI example

```c
spi->max_speed_hz = 6000000;
spi->mode = SPI_MODE_0;
spi->bits_per_word = 8;

ret = spi_setup(spi);
```

This illustrates a Linux SPI client configuration fragment. Respect board/firmware constraints and check the return value. The controller may choose a lower attainable clock.

#### 4. Troubleshooting

Start at a conservative frequency, verify commands and responses, then increase speed within limits. Check setup/hold time, CS gaps, ringing and cable/trace loading.

**Interview takeaway:** Maximum SPI clock is a hardware timing limit, not a guarantee of reliable communication. Configure and measure the real clock.

### How do you connect multiple SPI devices? {E}
A single SPI controller can communicate with multiple targets by sharing clock and data lines and providing a separate chip-select signal for each target.

#### 1. Typical wiring

```text
Controller SCLK, MOSI ----+---- Target A
                          +---- Target B
Controller MISO <---------+---- shared return
Controller CS_A -------------- A select
Controller CS_B -------------- B select
```

Only the selected target should drive the shared MISO line. Nonselected targets must release it if the bus is shared.

#### 2. Transaction sequence

Select the correct target, configure its mode/speed if needed, assert its CS, transfer command/data, and deassert CS according to its timing requirements. Do not switch device configuration while a transfer is active.

#### 3. Other topologies

Some targets support daisy chaining or address selection through an external decoder. These are device-specific alternatives and not universally supported by SPI.

#### 4. Firmware synchronization

If multiple tasks share one SPI controller, serialize entire transactions, including configuration and chip select. An RTOS mutex or single bus-owner task can prevent interleaving.

**Interview takeaway:** SPI has no standard in-band device addressing. Chip selection and bus ownership determine which target communicates.

### What are Dual, Quad and Octal SPI? {M}
Dual, Quad and Octal SPI extend the number of data lines used during selected phases of a serial-memory transaction. Standard SPI commonly uses one data line per direction, whereas multi-I/O modes can carry multiple bits per clock.

| Mode | Data lines in multi-I/O phase | Bits per clock (SDR) |
|---|---:|---:|
| Single | 1 | 1 per direction |
| Dual | 2 | 2 |
| Quad | 4 | 4 |
| Octal | 8 | 8 |

#### 1. Example

A quad-data transfer at 40 MHz in single-data-rate mode has a theoretical data-phase throughput of 160 Mbit/s, or 20 MB/s. Command, address, dummy cycles and chip-select gaps reduce effective throughput.

#### 2. Transaction phases

A flash device might receive a command on one line, an address on one or four lines, and return data on four lines. The exact protocol depends on the command and device. Some interfaces support double-data-rate operation.

#### 3. Embedded use

QSPI/OSPI controllers can access serial flash through indirect commands or memory-mapped modes, including execute-in-place when supported. Configure dummy cycles, line direction, read opcode and clock timing according to both device and controller.

**Interview takeaway:** Quad SPI is not automatically four times faster for an entire transaction. The gain depends on which phases use multiple lines and the supported timing.

### What does an I2C transaction look like? {E}
I2C is a synchronous addressed bus using open-drain SDA and SCL signals. A controller initiates a transaction and the addressed target acknowledges its address and appropriate data bytes.

#### 1. Register write example

For a target with 7-bit address 0x50, write value 0xAB to register 0x10:

```text
START | address 0x50 + W | ACK
      | register 0x10    | ACK
      | data 0xAB        | ACK | STOP
```

The transmitted address byte is 0xA0. The receiver drives ACK low on the ninth clock; NACK leaves SDA high.

#### 2. Register read with repeated START

```text
START | address + W | ACK | register | ACK
REPEATED START | address + R | ACK
      | read data | controller NACK | STOP
```

The device's datasheet determines whether a repeated START and register-address bytes are required. For multiple read bytes, the controller commonly ACKs intermediate bytes and NACKs the last.

#### 3. Linux example

```c
int val = i2c_smbus_read_byte_data(client, 0x10);
if (val < 0)
    return val;
```

Use this helper only if the device and adapter support the compatible SMBus-style transaction. Otherwise use an appropriate i2c_transfer message sequence.

**Interview takeaway:** START/STOP delimit the transaction, address and direction select the target, and ACK/NACK coordinates byte reception. Do not confuse a 7-bit address with the transmitted address byte.

### Why does I2C need pull-up resistors, and how do you size them? {M}
I2C requires pull-up resistors because conventional SDA and SCL outputs are open-drain. Devices drive low but release the line for high. The pull-up charges bus capacitance when every device releases it.

#### 1. Rise-time limit

For a simple resistor-capacitor bus, the 30%-to-70% rise time is approximately:

```text
tr ≈ 0.8473 × Rp × Cbus
Rp_max ≈ tr_max / (0.8473 × Cbus)
```

The maximum pull-up resistance is set by the applicable I2C mode's rise-time requirement.

#### 2. Sink-current limit

```text
Rp_min ≈ (VDD - VOL_max) / IOL
```

A smaller resistor increases the low-state sink current. Respect the weakest device's specified drive capability.

#### 3. Example calculation

Assume 3.3 V, 100 pF bus capacitance, a 300 ns rise-time limit, VOL_max = 0.4 V and allowable sink current 3 mA.

Rp_max ≈ 3.54 kΩ; Rp_min ≈ 0.97 kΩ. A 2.2 kΩ resistor is within this illustrative range. Confirm actual capacitance, device limits and measured waveform.

#### 4. Debugging

Weak pull-ups give slow rising edges; overly strong pull-ups can violate low-level voltage or sink-current limits. Multiple pull-ups in parallel reduce effective resistance.

**Interview takeaway:** Pull-up sizing is an electrical timing/current trade-off, not a universal 4.7 kΩ rule.

### What is clock stretching? {M}
Clock stretching allows an I2C target to delay communication by holding SCL low after the controller releases it. The bus cannot rise until all participants release the open-drain line.

#### 1. Sequence

```text
Controller drives SCL low
Controller releases SCL
Target keeps SCL low while preparing data
Target releases SCL
SCL rises; transfer continues
```

This permits a slower device to request additional processing time.

#### 2. Practical constraints

The controller must support observing the actual SCL line and waiting for it to become high. Some controllers or modes have limitations. SMBus and device-specific protocols may impose timeout requirements.

#### 3. Debugging

If SCL remains low, determine whether a legitimate stretch, stalled target, controller state or electrical fault is responsible. Use a logic analyzer and a bounded driver timeout; do not assume every low period is ordinary clock stretching.

**Interview takeaway:** Clock stretching extends a clock-low interval, not the configured nominal clock frequency. Both hardware support and timeout handling matter.

### How does I2C arbitration work with multiple controllers? {H}
I2C supports arbitration when more than one controller begins transmitting. Because SDA is open-drain, a transmitted low level dominates a released high level.

#### 1. Arbitration example

```text
Controller A sends bit 1 (releases SDA)
Controller B sends bit 0 (drives SDA low)
Observed SDA = 0
Controller A loses arbitration
Controller B continues
```

During the relevant arbitration phase, a controller that sends high but observes low while SCL is high recognizes that another controller is transmitting a dominant bit.

#### 2. Why the winning message is preserved

The winner's intended low bit remains on the bus. The losing controller stops interfering and follows the specified arbitration-loss behavior, allowing the winning transfer to continue.

#### 3. Clock synchronization

Open-drain SCL also enables controllers to synchronize clock-low/high timing according to I2C multi-controller rules. Arbitration and clock synchronization are related but distinct mechanisms.

#### 4. Driver handling

A controller may report arbitration loss as a retryable error. Retry only when appropriate, after the bus is available, with bounded backoff and awareness of transaction side effects.

**Interview takeaway:** I2C arbitration is nondestructive for the winning bit stream. A released-high controller loses when it observes a low level during arbitration.

### How do you recover a stuck I2C bus? {M}
An I2C bus may become stuck when SDA or SCL remains low, for example after a controller reset in the middle of a transaction, an unpowered device or a hardware fault.

#### 1. Diagnose first

Read both line levels and inspect recent bus activity. Check power rails, pull-ups, target reset state and controller error flags.

#### 2. Bus recovery

If the controller is the only active bus owner and the hardware permits recovery, an SDA-low target waiting for clock edges may release the line after clock pulses. A conventional recovery sequence can attempt up to nine SCL pulses, observing actual line levels, then generate STOP when possible.

```text
Release SDA --> pulse SCL with open-drain semantics
             --> check whether SDA is released
             --> generate STOP if bus state permits
             --> restore controller/pin configuration
```

If SCL itself is held low, pulses cannot be generated normally. Reset or power-cycle the faulty device only when the system design permits it.

#### 3. Linux

Use the adapter driver's supported bus-recovery mechanism where available. Do not directly toggle GPIOs behind an active I2C controller or another bus owner.

**Interview takeaway:** Recovery is conditional on the actual fault and bus ownership. Use bounded timeouts and the hardware/controller's recovery procedure; do not assume nine pulses always fix a stuck bus.

### What is the difference between 7-bit and 10-bit I2C addressing? {E}
I2C supports 7-bit and 10-bit target addresses. The address width changes the address-phase encoding, not the width of a data byte.

#### 1. 7-bit addressing

A seven-bit address is followed by a read/write bit in the first transmitted byte.

```text
7-bit address: 0x50
Write address byte: (0x50 << 1) | 0 = 0xA0
Read address byte:  (0x50 << 1) | 1 = 0xA1
```

Some address values are reserved by the specification.

#### 2. 10-bit addressing

The initial address byte contains the reserved prefix 11110, the two high address bits and the direction bit. A second byte carries the remaining eight address bits. A 10-bit read uses the specified repeated-START/address sequence.

#### 3. Linux configuration

In a device tree, an ordinary 7-bit I2C target commonly uses its unshifted address:

```dts
sensor@50 {
    compatible = "vendor,sensor";
    reg = <0x50>;
};
```

Ten-bit devices require the appropriate binding/address flag and adapter support.

**Interview takeaway:** Most driver APIs use the unshifted 7-bit address. Check the API before shifting; 10-bit addressing uses a different protocol sequence.

### What is SMBus, and what is I3C? {M}
SMBus and I3C are related to I2C but define additional or different protocol and electrical behavior.

#### 1. SMBus

System Management Bus is an I2C-derived interface used for management functions such as battery, temperature and power monitoring. It defines standardized transactions, timing constraints and optional packet error checking (PEC), depending on the device/protocol.

A device may be compatible with both I2C and SMBus transactions, but not every arbitrary I2C transaction maps to an SMBus helper.

#### 2. I3C

MIPI I3C is a newer two-wire interface designed for higher throughput and additional features, including dynamic address assignment, in-band interrupts and push-pull signaling during supported phases. It can support certain legacy I2C targets subject to bus restrictions.

| Feature | SMBus | I3C |
|---|---|---|
| Main purpose | System management | Efficient modern sensor/device bus |
| Address handling | Typically static | Dynamic assignment supported |
| Signaling | Open-drain style | Open-drain and push-pull phases |
| Interrupts | Separate mechanisms possible | In-band interrupts supported |

**Interview takeaway:** Do not treat SMBus, I2C and I3C as identical. Match the controller, target, electrical requirements and transaction type.

### What is I2S, and how is it different from I2C? {E}
I2S (Inter-IC Sound) is a serial interface for digital audio samples. I2C is an addressed control/data bus; the similar names do not imply compatible protocols.

#### 1. Common I2S signals

- BCLK: serial bit clock.
- WS/LRCLK: word-select or left/right channel clock.
- SD: serial audio data.
- MCLK: optional master clock depending on codec/system.

In standard I2S format, the most significant data bit follows the word-select transition by one bit-clock period. Other audio serial formats use different alignment.

#### 2. Clock example

For 48 kHz stereo audio with 32-bit slots:

```text
BCLK = 48000 × 2 channels × 32 bits
     = 3.072 MHz
LRCLK = 48 kHz
```

A sample may have fewer valid bits than its slot width.

#### 3. Embedded use

An SoC may configure an audio codec through I2C, then transfer audio through I2S using DMA. Clock master/slave roles, sample format, bit width and channel ordering must agree.

**Interview takeaway:** I2S streams time-synchronized audio; I2C configures addressed devices. They often coexist in the same audio design.

### How does a CAN frame look? {M}
A CAN (Controller Area Network) frame carries an identifier, control information, payload and integrity/acknowledgment fields. Classical CAN data frames carry up to eight payload bytes.

#### 1. Simplified standard-format data frame

```text
SOF | 11-bit identifier + RTR | control / DLC
    | data (0–8 bytes) | CRC | ACK | EOF
```

Extended-format frames use a 29-bit identifier and additional arbitration/control bits. Bit stuffing, delimiters and intermission rules are part of the actual wire format.

#### 2. Important fields

| Field | Purpose |
|---|---|
| Identifier | Message identity and arbitration priority |
| DLC | Encodes payload length |
| Data | Application payload |
| CRC | Detects transmission errors |
| ACK | Receivers acknowledge a valid received frame |
| EOF | Marks frame end |

A CAN acknowledgment does not establish that a specific application processed the data, only that an eligible receiver acknowledged at the protocol level.

#### 3. Embedded example

A controller can send a sensor reading using an agreed identifier and payload encoding. Acceptance filters select which frames are delivered to software; application protocols define signal packing and interpretation.

**Interview takeaway:** CAN is message-oriented, not a direct node-addressing protocol. The identifier participates in arbitration and describes the message according to the network design.

### How does CAN arbitration work? {M}
CAN uses nondestructive bitwise arbitration to allow multiple nodes to start transmission while preserving the highest-priority valid frame. A dominant bit (typically logical 0) overrides a recessive bit (logical 1).

#### 1. Example: standard data frames

Consider two nodes transmitting different 11-bit identifiers at the same time.

```text
Node A: ID 0x100 = 00100000000
Node B: ID 0x180 = 00110000000
Bus:              0010...
                       ^
               Node B sends recessive, sees dominant
```

Node B stops transmitting and becomes a receiver. Node A continues without losing its message. For comparable standard-format data frames, the smaller numerical identifier has higher arbitration priority.

#### 2. Why no collision retransmission?

Nodes monitor the bus while transmitting arbitration bits. A losing node withdraws rather than corrupting the winner's frame. The complete arbitration field, including frame-format and RTR-related bits, determines priority when identifiers overlap.

#### 3. Design concern

Assign identifiers based on network timing requirements. High-priority traffic can delay lower-priority messages; analyze worst-case bus load, frame lengths and response time.

**Interview takeaway:** CAN arbitration is based on dominant/recessive signaling, not a central scheduler. Losing arbitration is normal, not a transmission error.

### How does CAN handle errors? {H}
CAN detects transmission errors using multiple protocol checks and manages faulty nodes through error confinement.

#### 1. Detection mechanisms

| Check | Detects |
|---|---|
| CRC | Corruption in protected frame fields |
| Bit monitoring | Unexpected bus value outside permitted exceptions |
| Bit stuffing | Invalid run length in stuffed fields |
| Form check | Incorrect fixed-format bits |
| ACK check | Missing receiver acknowledgment |

A detected error can trigger an error frame and retransmission according to controller settings and protocol rules.

#### 2. Error confinement

Controllers maintain transmit and receive error counters. The protocol uses these to transition among error-active, error-passive and bus-off states. Bus-off is triggered when the transmit error counter exceeds its permitted threshold (255 in Classical CAN).

#### 3. Debugging example

Repeated transmit errors may indicate missing termination, wrong bit timing, wiring faults or no other node acknowledging frames. Inspect controller status, error counters, waveform and bus configuration.

#### 4. Recovery

Bus-off recovery follows the controller, protocol and application policy. Automatic recovery is not always suitable in safety-related systems. Diagnose and report persistent faults rather than blindly retrying forever.

**Interview takeaway:** CAN combines error detection, retransmission and error confinement. A valid CAN ACK is not an application-level acknowledgment.

### What is the difference between CAN and CAN FD? {M}
CAN FD (Flexible Data-rate) extends Classical CAN by supporting longer payloads and optionally switching to a faster bit rate during part of a frame.

| Feature | Classical CAN | CAN FD |
|---|---|---|
| Maximum payload | 8 bytes | 64 bytes |
| Bit rate | One nominal rate | Nominal arbitration rate; optional faster data rate |
| CRC | Classical frame CRC | Updated CRC/error-detection scheme |
| DLC | Direct lengths through 8 | Encoded lengths above 8 |

#### 1. Example

A 32-byte sensor message requires at least four Classical CAN frames if every frame carries eight data bytes. CAN FD can carry the 32 bytes in one frame, subject to its DLC encoding and application protocol.

#### 2. Bit-rate switching

Arbitration remains at the nominal bit rate so participating controllers can resolve priority. If BRS is enabled, the appropriate data-phase fields use the configured data bit rate before the frame returns to nominal timing.

#### 3. Compatibility

Classical-only CAN nodes generally cannot participate transparently in a bus carrying FD frames unless the network provides suitable compatibility mechanisms. Controller, transceiver, wiring and timing must support the chosen FD configuration.

**Interview takeaway:** CAN FD improves payload efficiency and potential throughput. It is not simply Classical CAN with a larger buffer; frame format, CRC and timing differ.

### Why does a CAN bus need 120 Ω termination? {E}
High-speed CAN commonly uses 120-ohm termination resistors at the two physical ends of the main bus. Termination matches the approximate characteristic impedance of the twisted pair and reduces signal reflections.

#### 1. Bus topology

```text
120 Ω across CAN_H/L                      120 Ω across CAN_H/L
        |                                          |
        +========= main twisted-pair bus ==========+
                   |                     |
                Node A                Node B
                 short stubs
```

The resistors are across the differential pair, not in series with the signal.

#### 2. Resistance check

With the network safely powered down and no other paths affecting the measurement, two 120-ohm terminations in parallel give about 60 ohms between CAN_H and CAN_L.

One termination typically gives about 120 ohms; extra terminations can lower the measured resistance and overload drivers.

#### 3. Signal integrity

Use a suitable cable, short stubs and the network's required grounding and common-mode design. Some systems use split termination to improve common-mode behavior.

**Interview takeaway:** Terminate the two ends of a high-speed CAN trunk, not every node. Termination rules depend on the physical-layer standard and topology.

### What is a CAN bit time and how are its segments configured? {H}
CAN bit timing divides each nominal bit into time quanta (TQ). The controller derives the time quantum from its clock and baud-rate prescaler, then configures segments around the sample point.

#### 1. Bit segments

```text
| Sync_Seg | Prop_Seg | Phase_Seg1 | Phase_Seg2 |
                                    ^
                               sample point
```

Sync_Seg is normally one TQ. Controllers often combine Prop_Seg and Phase_Seg1 into TSEG1. SJW limits the permitted resynchronization adjustment.

#### 2. Example calculation

Assume a 40 MHz CAN clock, actual prescaler divisor 4, and 20 TQ per bit.

```text
TQ clock = 40 MHz / 4 = 10 MHz
Bit rate = 10 MHz / 20 = 500 kbit/s
```

For TSEG1 = 15 and TSEG2 = 4, the sample point is (1+15)/20 = 80%. Hardware register encodings may store segment values minus one.

#### 3. Configuration constraints

Account for cable propagation, transceiver delays, oscillator tolerance, controller limits and desired sample point. For CAN FD, nominal and data-phase timing are configured separately, and transmitter-delay compensation may be needed.

**Interview takeaway:** CAN bit rate is not determined by the prescaler alone. The number and arrangement of time quanta, SJW and physical network timing all matter.

### What is LIN, and how is it used alongside CAN? {M}
LIN (Local Interconnect Network) is a low-cost serial automotive network commonly used for slower body-control devices. It uses a scheduled communication model with one controlling node.

#### 1. Frame concept

```text
Header from commander: Break | Sync | Protected ID
Response:              Data bytes | Checksum
```

The configured publisher supplies the response; subscribed nodes consume it according to the schedule. LIN uses a single-wire physical layer with an appropriate transceiver and typically operates at up to about 20 kbit/s.

#### 2. LIN versus CAN

| LIN | CAN |
|---|---|
| Scheduled communication | Message arbitration |
| Single-wire physical layer | Differential physical layer common |
| Low cost, lower speed | Higher throughput and robust error handling |

#### 3. Vehicle example

A body controller can communicate with window or seat modules over LIN and publish aggregated status to a CAN network. The gateway manages scheduling, signal mapping and diagnostics.

**Interview takeaway:** LIN trades bandwidth and distributed arbitration for predictable low-cost scheduled communication. It complements rather than universally replaces CAN.

### What are the USB transfer types? {M}
USB defines four transfer types with different reliability and timing characteristics.

| Transfer | Purpose | Typical example |
|---|---|---|
| Control | Configuration and requests | Endpoint 0 enumeration |
| Bulk | Reliable large data, no guaranteed latency | Mass storage |
| Interrupt | Periodic host-polled data with scheduled opportunities | HID input reports |
| Isochronous | Time-sensitive data, no retransmission guarantee | Audio/video streams |

#### 1. Host-driven scheduling

On conventional USB host/device links, the host schedules transactions. An interrupt endpoint does not independently interrupt the host like a GPIO IRQ; the host polls it according to its scheduling rules.

#### 2. Bulk versus isochronous

Bulk transfers use available bandwidth and can retry failed transactions. Isochronous transfers reserve appropriate service opportunities and prioritize timing over recovery of every lost packet.

#### 3. Driver selection

Select endpoints according to device class, bandwidth, latency and data-integrity needs. Maximum packet sizes and scheduling constraints depend on USB speed and endpoint descriptors.

**Interview takeaway:** Choose transfer type based on timing versus reliability. USB transfer type is distinct from endpoint direction and device class.

### What happens during USB enumeration? {H}
USB enumeration is the host process that discovers, identifies, addresses and configures a connected USB device. The exact sequence depends on USB version, host stack and device speed.

#### 1. Typical USB 2.0 enumeration

```text
Device attach detected
        |
Port reset / speed detection
        |
Default address 0, endpoint 0
        |
Read descriptors; assign unique address
        |
Read configuration/interface/endpoint descriptors
        |
Select configuration; bind suitable driver
```

The host may issue requests in a different order or repeat some descriptor reads.

#### 2. Standard control requests

GET_DESCRIPTOR obtains information such as device, configuration and string descriptors. SET_ADDRESS assigns the device address; SET_CONFIGURATION selects a configuration. Endpoint 0 supports control transfers.

#### 3. Debugging enumeration failure

Check power, cable, connector, PHY clock/reset, speed detection and endpoint-zero responses. Inspect host logs and capture transactions using a USB analyzer or host-side tracing (for example usbmon on Linux).

Incorrect descriptor lengths, invalid endpoint configuration or timing failures can prevent driver binding.

**Interview takeaway:** Enumeration is a host-driven control-transfer process. A device must implement its default control endpoint correctly before ordinary data endpoints are useful.

### What is Modbus? {E}
Modbus is an industrial application protocol for reading and writing data such as coils and registers. Common transports are Modbus RTU over a serial link and Modbus TCP over TCP/IP.

#### 1. Data model

| Object | Common meaning |
|---|---|
| Coils | Read/write bits |
| Discrete inputs | Read-only bits |
| Input registers | Read-only 16-bit values |
| Holding registers | Read/write 16-bit values |

The actual device register map defines the meanings, supported functions and scaling.

#### 2. RTU example

```text
Server address | Function code | Data fields | CRC-16
```

Function code 03 commonly reads holding registers. Serial timing and silent intervals identify RTU frame boundaries. RS-485 is a common electrical transport.

#### 3. TCP variant

Modbus TCP uses an MBAP header for transaction identification, length and unit information. It does not append the serial RTU CRC to the TCP message.

#### 4. Implementation cautions

Distinguish human-facing register numbers from zero-based protocol offsets. Check multi-register byte/word ordering, timeouts and exception responses. Do not expose unauthenticated Modbus control traffic directly to untrusted networks.

**Interview takeaway:** Modbus defines message semantics; RTU and TCP define different framing/transport conventions. The device-specific register map is essential.

### What layers does an embedded Ethernet interface involve? {M}
An embedded Ethernet interface consists of physical signaling hardware, a MAC, driver-managed buffers and higher-layer network software.

#### 1. Layer flow

```text
Application (MQTT / HTTP / custom)
            |
TCP or UDP
            |
IP / network stack
            |
Ethernet MAC driver / DMA descriptors
            |
MAC -- MII/RMII/RGMII/etc. -- PHY
            |
Magnetics / connector / network medium
```

The physical interface varies; the diagram represents a common copper Ethernet design.

#### 2. MAC versus PHY

The MAC handles Ethernet frame transmission/reception and related control. The PHY converts data to physical-medium signaling, handles link negotiation where applicable, and exposes link status. MDIO is commonly used to manage PHY registers.

#### 3. Driver responsibilities

Configure DMA rings and buffer ownership, handle interrupts or polling, maintain cache coherency, report link state and pass packets to the network stack. Linux often uses NAPI for efficient receive processing.

#### 4. Debugging

Check PHY power/clock/reset, link state, interface timing, MAC address, descriptor ownership and packet counters. A working link does not guarantee valid IP configuration.

**Interview takeaway:** Ethernet link, MAC frame delivery and IP/application connectivity are separate layers. Debug each layer with appropriate evidence.

### What is the difference between TCP and UDP for embedded devices? {E}
TCP and UDP are transport protocols over IP. TCP provides a reliable ordered byte stream; UDP provides individual datagrams without inherent delivery, ordering or duplicate-suppression guarantees.

| TCP | UDP |
|---|---|
| Connection-oriented | Connectionless transport |
| Retransmission and flow/congestion control | Application handles needed reliability |
| Byte stream, no message boundaries | Preserves datagram boundaries |
| Often suitable for reliable configuration/data | Often suitable for latency-sensitive telemetry |

#### 1. TCP example

A firmware configuration server receives a stream of bytes. One send does not necessarily correspond to one recv. Define message framing, handle partial sends/reads and detect connection failures.

#### 2. UDP example

A sensor broadcasts or sends periodic datagrams. Include sequence numbers and timestamps if missing or stale data must be detected. Avoid oversized datagrams and design for packet loss.

#### 3. Security

TCP and UDP do not provide encryption by themselves. Use suitable TLS, DTLS or another authenticated transport/protocol when required.

**Interview takeaway:** Choose based on whether every byte must arrive in order or whether timely individual messages are more important. Neither protocol guarantees a real-time deadline.

### What is MQTT, and how do you make an MQTT client secure? {M}
MQTT is a lightweight publish/subscribe application protocol commonly used for IoT messaging through a broker.

#### 1. Message flow

```text
Sensor client --> publish topic "sensor/temp" --> broker
                                                  |
                                         subscribed client
```

Publishers and subscribers do not need direct connections to each other. Topic names and subscription filters determine message delivery.

#### 2. Quality of Service

| QoS | Delivery semantics |
|---|---|
| 0 | At most once |
| 1 | At least once; duplicates possible |
| 2 | Exactly once at the MQTT protocol delivery level |

Application side effects still need idempotency or appropriate state handling, especially across retries and reconnects.

#### 3. Secure embedded client

Use authenticated TLS with server certificate validation, secure credential storage, per-client identity and restricted topic permissions. Keep trust roots and time validation appropriate to the platform. Do not disable certificate checks to fix connection errors.

#### 4. Reliability

Use bounded reconnect backoff, keepalive, explicit session/retained-message policy and a limited offline queue. Consider stale telemetry and local operation during network loss.

**Interview takeaway:** MQTT QoS controls messaging delivery, not device safety or confidentiality. Secure the connection, broker permissions and application-level handling separately.

### What is Bluetooth Low Energy, and how do GAP and GATT work? {M}
Bluetooth Low Energy (BLE) provides low-power wireless communication for devices that exchange relatively small amounts of data, such as sensors and wearables.

#### 1. GAP

Generic Access Profile defines discovery, advertising, scanning, connection roles and related procedures. A peripheral may advertise while a central scans and initiates a connection.

#### 2. GATT

Generic Attribute Profile defines how structured data is organized and accessed using services, characteristics and descriptors over the attribute protocol.

```text
Temperature service
    └─ Temperature characteristic
          ├─ value
          └─ client configuration descriptor (if supported)
```

A GATT client can read, write or subscribe to supported notifications/indications from a server. GAP central/peripheral roles are distinct from GATT client/server roles.

#### 3. Notifications vs indications

Notifications do not require an ATT-level confirmation; indications do. Both rely on the underlying link behavior. Choose based on throughput and application requirements.

#### 4. Embedded considerations

Tune advertising and connection intervals, MTU, data length and power use. Use appropriate pairing, bonding, encryption and authorization for sensitive characteristics.

**Interview takeaway:** GAP manages finding and connecting devices; GATT describes and exchanges application attributes. Security and power depend on configuration.

### How do you choose a wireless technology for an IoT device? {M}
Selecting IoT wireless technology requires balancing range, data rate, power, latency, deployment environment and infrastructure.

| Technology | Typical strength | Typical use |
|---|---|---|
| BLE | Low-power short-range connectivity | Wearable/sensor to phone |
| Wi-Fi | Higher throughput and IP connectivity | Powered devices |
| Thread / Zigbee | Low-power local mesh | Building sensors |
| LoRaWAN | Long-range small intermittent payloads | Remote sensing |
| Cellular IoT | Wide-area operator infrastructure | Distributed field devices |

#### 1. Example selection

A battery sensor sending a few bytes to a nearby phone can use BLE. A remote sensor far from local infrastructure may need LoRaWAN coverage or a cellular IoT service. A camera with high sustained throughput has very different requirements.

#### 2. Engineering evaluation

Measure actual coverage and energy per useful message, including connection/retry overhead. Consider antenna design, radio coexistence, local regulatory restrictions, provisioning, security and ongoing network costs.

**Interview takeaway:** Do not choose solely by advertised range or bit rate. Evaluate the end-to-end link budget, duty cycle, application payload, availability and lifecycle requirements.

### How would you design a protocol gateway, for example Modbus RTU to MQTT? {H}
A protocol gateway translates between different communication systems. A Modbus RTU-to-MQTT gateway typically polls industrial devices over a serial bus and publishes interpreted data to a broker.

#### 1. Architecture

```text
Modbus RTU devices
       |
RS-485 / UART driver
       |
Transaction scheduler + response/CRC validation
       |
Register mapping, scaling and timestamps
       |
Bounded message queue
       |
MQTT client over authenticated TLS
       |
Broker / application
```

#### 2. Design steps

Configure each device address, register range, type and polling interval. Serialize RTU transactions, enforce deadlines and validate response address, function, length and CRC. Convert raw registers into typed application data, including quality/status and timestamp.

#### 3. Reliability example

If one target times out, mark its measurements stale or unavailable and continue serving other devices. Buffer a bounded number of outgoing messages during broker loss, with a documented drop/coalescing policy and reconnect backoff.

#### 4. Control and security

If remote writes are supported, authenticate and authorize commands, validate ranges and distinguish acknowledgment from actual device state. Use restricted MQTT topics and avoid exposing raw industrial write access to untrusted clients.

**Interview takeaway:** A gateway is more than format conversion. It must manage timing, buffering, error isolation, data quality, security and ownership across two independent communication systems.

