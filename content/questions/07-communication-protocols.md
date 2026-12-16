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


### all about I2C {M}

# All About I2C (Inter-Integrated Circuit)

## 1. What is I2C?

**I2C is a synchronous, serial, half-duplex communication protocol** used to communicate between microcontrollers, processors, sensors, EEPROMs, display controllers, RTCs and other peripherals using only two signal wires.

- **SDA (Serial Data):** Transfers data bidirectionally.
- **SCL (Serial Clock):** Synchronizes data transfer.
- **GND:** Common ground between devices.

I2C supports multiple masters (controllers) and multiple slaves (targets) on the same bus. Each slave is normally identified by a unique address.

## 2. Why do we use I2C?

- Only two signal wires are required.
- Multiple devices can share the same bus.
- No separate chip-select pin is required for each device.
- Hardware-based addressing and acknowledgement.
- Suitable for short-distance, board-level communication.
- Reduces GPIO usage and PCB complexity.

## 3. How are multiple slaves connected?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 240" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="112" y="5" width="116" height="45" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="23" text-anchor="middle" font-size="13" fill="currentColor">Master</text><text x="170" y="39" text-anchor="middle" font-size="11" fill="currentColor">MCU / Processor</text><path d="M145 50V100H15 M145 100H325" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M195 50V140H15 M195 140H325" stroke="#3b82f6" stroke-width="2" fill="none"/><text x="30" y="92" text-anchor="middle" font-size="11" fill="currentColor">SDA</text><text x="30" y="132" text-anchor="middle" font-size="11" fill="currentColor">SCL</text><text x="270" y="15" text-anchor="middle" font-size="9" fill="currentColor">VCC</text><path d="M270 20V32l-5 4 10 6 -10 6 10 6 -5 4V100" stroke="#16a34a" stroke-width="2" fill="none"/><text x="300" y="15" text-anchor="middle" font-size="9" fill="currentColor">VCC</text><path d="M300 20V32l-5 4 10 6 -10 6 10 6 -5 4V140" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M44 100V180" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M78 140V180" stroke="#3b82f6" stroke-width="2" fill="none"/><circle cx="44" cy="100" r="3" fill="#16a34a"/><circle cx="78" cy="140" r="3" fill="#3b82f6"/><rect x="10" y="180" width="100" height="50" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="60" y="198" text-anchor="middle" font-size="12" fill="currentColor">Sensor</text><text x="60" y="216" text-anchor="middle" font-size="11" fill="currentColor">0x48</text><path d="M156 100V180" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M190 140V180" stroke="#3b82f6" stroke-width="2" fill="none"/><circle cx="156" cy="100" r="3" fill="#16a34a"/><circle cx="190" cy="140" r="3" fill="#3b82f6"/><rect x="122" y="180" width="100" height="50" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="172" y="198" text-anchor="middle" font-size="12" fill="currentColor">EEPROM</text><text x="172" y="216" text-anchor="middle" font-size="11" fill="currentColor">0x50</text><path d="M268 100V180" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M302 140V180" stroke="#3b82f6" stroke-width="2" fill="none"/><circle cx="268" cy="100" r="3" fill="#16a34a"/><circle cx="302" cy="140" r="3" fill="#3b82f6"/><rect x="234" y="180" width="100" height="50" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="284" y="198" text-anchor="middle" font-size="12" fill="currentColor">RTC</text><text x="284" y="216" text-anchor="middle" font-size="11" fill="currentColor">0x68</text></svg><small>All devices share SDA, SCL and common ground (ground connections omitted for clarity). Both signal lines have pull-up resistors.</small></div>

Suppose three slaves are connected:

| Device | 7-bit address |
|---|---|
| Temperature sensor | `0x48` |
| EEPROM | `0x50` |
| RTC | `0x68` |

When the master transmits address `0x50`, all slaves receive the address, but only the EEPROM acknowledges and participates in the transaction.

## 4. I2C live data flow animation

The following simulation demonstrates how a master selects a slave, transmits a register address, writes data and receives acknowledgements.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div data-i2c-sim=""><strong>Interactive I2C data transfer simulator</strong><div style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0"><label>Select slave: <select data-i2c-target><option value="0">Sensor — 0x48</option><option value="1" selected>EEPROM — 0x50</option><option value="2">RTC — 0x68</option></select></label><button type="button" data-i2c-play>▶ Play</button><button type="button" data-i2c-step>Step</button><button type="button" data-i2c-reset>Reset</button></div><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 225" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="120" y="5" width="110" height="45" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="175" y="24" text-anchor="middle" font-size="13" fill="currentColor">I2C Master</text><text x="175" y="39" text-anchor="middle" font-size="11" fill="currentColor">MCU / CPU</text><path d="M175 50V85H15 M15 85H335 M60 85V145 M175 85V145 M290 85V145" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M195 50V115H15 M15 115H335 M80 115V145 M195 115V145 M310 115V145" stroke="#3b82f6" stroke-width="2" fill="none"/><text x="30" y="78" text-anchor="middle" font-size="11" fill="currentColor">SDA</text><text x="30" y="108" text-anchor="middle" font-size="11" fill="currentColor">SCL</text><g data-i2c-slave="0"><rect x="10" y="145" width="100" height="55" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="60" y="166" text-anchor="middle" font-size="12" fill="currentColor">Sensor</text><text x="60" y="185" text-anchor="middle" font-size="11" fill="currentColor">0x48</text></g><g data-i2c-slave="1"><rect x="125" y="145" width="100" height="55" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="175" y="166" text-anchor="middle" font-size="12" fill="currentColor">EEPROM</text><text x="175" y="185" text-anchor="middle" font-size="11" fill="currentColor">0x50</text></g><g data-i2c-slave="2"><rect x="240" y="145" width="100" height="55" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="290" y="166" text-anchor="middle" font-size="12" fill="currentColor">RTC</text><text x="290" y="185" text-anchor="middle" font-size="11" fill="currentColor">0x68</text></g><g data-i2c-packet visibility="hidden"><rect x="-19" y="-9" width="38" height="18" rx="6" fill="#16a34a"/><text data-i2c-byte x="0" y="4" text-anchor="middle" font-size="10" fill="white">0xA0</text></g><text x="170" y="219" text-anchor="middle" font-size="10" fill="currentColor">Shared bus · Address selects responding device</text></svg><div data-i2c-frames style="display:flex;flex-wrap:wrap;gap:4px;margin:10px 0"></div><p><strong data-i2c-stage>Bus idle</strong><br><span data-i2c-detail>SDA = HIGH, SCL = HIGH. Press Play to start the transaction.</span></p><svg data-i2c-wave viewBox="0 0 350 100" width="100%" style="max-width:680px;color:inherit"></svg><small>Illustrative byte-level animation, with bit-level timing for each transmitted byte. Register formats are simplified.</small></div></div>

## 5. How does I2C work?

Suppose the master wants to write `0xAB` into register `0x10` of slave `0x50`.

| Step | Operation | Description |
|---|---|---|
| 1 | START | Master initiates communication |
| 2 | `0xA0` | Slave address + Write bit |
| 3 | ACK | Slave acknowledges |
| 4 | `0x10` | Master sends register address |
| 5 | ACK | Slave acknowledges |
| 6 | `0xAB` | Master sends data |
| 7 | ACK | Slave acknowledges |
| 8 | STOP | Master terminates communication |

The register-address format depends on the peripheral's datasheet.

## 6. I2C packet format

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;flex-wrap:wrap;gap:4px"><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#16a34a18">S</span><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#2563eb18">7-bit address</span><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#9333ea18">R/W</span><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#16a34a18">ACK</span><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#2563eb18">8-bit data</span><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#16a34a18">ACK</span><span style="padding:8px;border:1px solid #94a3b8;border-radius:4px;background:#dc262618">P</span></div><small>S = START · P = STOP · R/W = Read/Write</small></div>

- Address: Usually 7 bits, optionally 10 bits.
- R/W bit: `0` means write, `1` means read.
- Data: 8 bits, MSB transmitted first.
- ACK/NACK: Ninth clock pulse.
- START and STOP: Indicate transaction boundaries.

## 7. How are START, STOP and data bits generated?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 245" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><g transform="translate(0 0)"><text x="100" y="12" text-anchor="middle" font-size="12" fill="currentColor">START condition</text><text x="20" y="35" text-anchor="middle" font-size="11" fill="currentColor">SDA</text><text x="20" y="58" text-anchor="middle" font-size="11" fill="currentColor">SCL</text><path d="M58 25H168V45H327" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M58 54H245V69H327" stroke="#3b82f6" stroke-width="2" fill="none"/><text x="190" y="81" text-anchor="middle" font-size="10" fill="currentColor">SDA falls while SCL is HIGH</text></g><g transform="translate(0 85)"><text x="100" y="12" text-anchor="middle" font-size="12" fill="currentColor">STOP condition</text><text x="20" y="35" text-anchor="middle" font-size="11" fill="currentColor">SDA</text><text x="20" y="58" text-anchor="middle" font-size="11" fill="currentColor">SCL</text><path d="M58 45H168V25H327" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M58 69H115V54H327" stroke="#3b82f6" stroke-width="2" fill="none"/><text x="190" y="81" text-anchor="middle" font-size="10" fill="currentColor">SDA rises while SCL is HIGH</text></g><text x="110" y="184" text-anchor="middle" font-size="12" fill="currentColor">Normal data transfer</text><text x="20" y="204" text-anchor="middle" font-size="11" fill="currentColor">SDA</text><text x="20" y="232" text-anchor="middle" font-size="11" fill="currentColor">SCL</text><path d="M58 193H140V210H230V193H327" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M58 237H78V220H118V237H168V220H208V237H258V220H298V237H327" stroke="#3b82f6" stroke-width="2" fill="none"/><text x="98" y="217" text-anchor="middle" font-size="10" fill="currentColor">1</text><text x="188" y="217" text-anchor="middle" font-size="10" fill="currentColor">0</text><text x="278" y="217" text-anchor="middle" font-size="10" fill="currentColor">1</text></svg></div>

Green: SDA (data). Blue: SCL (clock).

| Condition | SDA | SCL |
|---|---|---|
| Idle | HIGH | HIGH |
| START | HIGH → LOW | HIGH |
| STOP | LOW → HIGH | HIGH |
| Data change | May change | LOW |
| Data sampling | Stable | HIGH |

Changing SDA while SCL is HIGH normally indicates START or STOP, rather than a regular data bit.

## 8. Why does I2C use open-drain instead of push-pull?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 205" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><text x="170" y="15" text-anchor="middle" font-size="12" fill="currentColor">VCC (3.3 V)</text><path d="M170 22V35l-7 5 14 7 -14 7 14 7 -7 5V94" stroke="#64748b" stroke-width="2" fill="none"/><text x="250" y="55" text-anchor="middle" font-size="11" fill="currentColor">Pull-up resistor</text><path d="M35 94H305 M85 94V118 M255 94V118" stroke="#16a34a" stroke-width="2" fill="none"/><text x="20" y="85" text-anchor="middle" font-size="11" fill="currentColor">SDA</text><circle cx="85" cy="121" r="3" fill="currentColor"/><circle cx="85" cy="151" r="3" fill="currentColor"/><path d="M85 124l-16 21" stroke="#64748b" stroke-width="2" fill="none"/><path d="M85 154V166 M72 166H98 M77 171H93 M82 176H88" stroke="#64748b" stroke-width="2" fill="none"/><text x="85" y="190" text-anchor="middle" font-size="11" fill="currentColor">Master: Released</text><circle cx="255" cy="121" r="3" fill="currentColor"/><circle cx="255" cy="151" r="3" fill="currentColor"/><path d="M255 124V148" stroke="#dc2626" stroke-width="2" fill="none"/><path d="M255 154V166 M242 166H268 M247 171H263 M252 176H258" stroke="#64748b" stroke-width="2" fill="none"/><text x="255" y="190" text-anchor="middle" font-size="11" fill="currentColor">Slave: Driving LOW</text><rect x="125" y="103" width="90" height="28" rx="6" stroke="#dc2626" fill="#dc2626" fill-opacity=".10"/><text x="170" y="121" text-anchor="middle" font-size="12" fill="currentColor">Bus = LOW</text></svg></div>

An open-drain output can perform two operations:

- Drive the line LOW.
- Release the line into a high-impedance state.

The pull-up resistor brings the line HIGH when every device releases it.

| Master | Slave | Bus state |
|---|---|---|
| Released | Released | HIGH |
| LOW | Released | LOW |
| Released | LOW | LOW |
| LOW | LOW | LOW |

This is called **wired-AND logic**.

It prevents opposing HIGH/LOW output drivers from fighting each other and enables ACK, arbitration and clock stretching.

## 9. I2C communication speeds

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;gap:8px;align-items:center;margin:8px 0"><span style="width:120px">Standard Mode</span><div style="flex:1;background:#94a3b833;height:12px;border-radius:4px"><div style="width:2%;background:#3b82f6;height:12px;border-radius:4px"></div></div><span>100 kbps</span></div><div style="display:flex;gap:8px;align-items:center;margin:8px 0"><span style="width:120px">Fast Mode</span><div style="flex:1;background:#94a3b833;height:12px;border-radius:4px"><div style="width:8%;background:#3b82f6;height:12px;border-radius:4px"></div></div><span>400 kbps</span></div><div style="display:flex;gap:8px;align-items:center;margin:8px 0"><span style="width:120px">Fast Mode Plus</span><div style="flex:1;background:#94a3b833;height:12px;border-radius:4px"><div style="width:20%;background:#3b82f6;height:12px;border-radius:4px"></div></div><span>1 Mbps</span></div><div style="display:flex;gap:8px;align-items:center;margin:8px 0"><span style="width:120px">High-Speed Mode</span><div style="flex:1;background:#94a3b833;height:12px;border-radius:4px"><div style="width:68%;background:#3b82f6;height:12px;border-radius:4px"></div></div><span>3.4 Mbps</span></div><div style="display:flex;gap:8px;align-items:center;margin:8px 0"><span style="width:120px">Ultra Fast Mode</span><div style="flex:1;background:#94a3b833;height:12px;border-radius:4px"><div style="width:100%;background:#3b82f6;height:12px;border-radius:4px"></div></div><span>5 Mbps</span></div></div>

Ultra Fast Mode is a special unidirectional mode, unlike conventional bidirectional I2C.

## 10. What is the difference between 7-bit and 8-bit I2C addresses?

Suppose the slave address is `0x50`.

```c
Slave address = 0x50

Write address = (0x50 << 1) | 0
              = 0xA0

Read address  = (0x50 << 1) | 1
              = 0xA1
```

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><strong>Write: 0xA0</strong><div style="display:flex;gap:4px;margin:8px 0"><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A6</small><br><strong>1</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A5</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A4</small><br><strong>1</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A3</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A2</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A1</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A0</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#9333ea22;border-radius:4px;padding:6px"><small>R/W</small><br><strong>0</strong></div></div><strong>Read: 0xA1</strong><div style="display:flex;gap:4px;margin:8px 0"><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A6</small><br><strong>1</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A5</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A4</small><br><strong>1</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A3</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A2</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A1</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#2563eb22;border-radius:4px;padding:6px"><small>A0</small><br><strong>0</strong></div><div style="flex:1;text-align:center;background:#9333ea22;border-radius:4px;padding:6px"><small>R/W</small><br><strong>1</strong></div></div></div>

The Linux I2C framework generally expects the **7-bit address `0x50`**, not `0xA0` or `0xA1`.

## 11. How does I2C read a register?

Reading a register generally requires a write followed by a read.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 295" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="20" y="4" width="95" height="30" rx="6" stroke="#2563eb" fill="#2563eb" fill-opacity=".10"/><rect x="225" y="4" width="95" height="30" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".10"/><text x="67" y="23" text-anchor="middle" font-size="12" fill="currentColor">Master</text><text x="272" y="23" text-anchor="middle" font-size="12" fill="currentColor">Slave 0x50</text><path d="M67 34V286 M272 34V286" stroke="#888" stroke-dasharray="4 4"/><g transform="translate(0 54)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">START + 0xA0 (Write)</text><path d="M67 4H272l-7 -4 M272 4l-7 4" stroke="#2563eb" stroke-width="2" fill="none"/></g><g transform="translate(0 82)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">ACK</text><path d="M272 4H67l7 -4 M67 4l7 4" stroke="#16a34a" stroke-width="2" fill="none"/></g><g transform="translate(0 110)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">Register 0x10</text><path d="M67 4H272l-7 -4 M272 4l-7 4" stroke="#2563eb" stroke-width="2" fill="none"/></g><g transform="translate(0 138)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">ACK</text><path d="M272 4H67l7 -4 M67 4l7 4" stroke="#16a34a" stroke-width="2" fill="none"/></g><g transform="translate(0 166)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">Repeated START + 0xA1</text><path d="M67 4H272l-7 -4 M272 4l-7 4" stroke="#2563eb" stroke-width="2" fill="none"/></g><g transform="translate(0 194)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">ACK</text><path d="M272 4H67l7 -4 M67 4l7 4" stroke="#16a34a" stroke-width="2" fill="none"/></g><g transform="translate(0 222)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">Data: 0xAB</text><path d="M272 4H67l7 -4 M67 4l7 4" stroke="#16a34a" stroke-width="2" fill="none"/></g><g transform="translate(0 250)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">NACK</text><path d="M67 4H272l-7 -4 M272 4l-7 4" stroke="#2563eb" stroke-width="2" fill="none"/></g><g transform="translate(0 278)"><text x="170" y="-4" text-anchor="middle" font-size="10" fill="currentColor">STOP</text><path d="M67 4H272l-7 -4 M272 4l-7 4" stroke="#2563eb" stroke-width="2" fill="none"/></g></svg></div>

The master sends NACK after receiving the last byte to inform the slave that no more data is required.

---

# Most important I2C interview questions and answers

## Basic interview questions

| Question | Short answer |
|---|---|
| Is I2C synchronous or asynchronous? | Synchronous, because it uses SCL. |
| Is I2C full-duplex? | No, half-duplex. |
| Who generates the clock? | Master; a slave may stretch it. |
| Can a slave initiate normal communication? | No, the master initiates transactions. |
| What is the idle state? | SDA and SCL both HIGH. |
| What is ACK? | Receiver pulls SDA LOW during the ninth clock. |
| What is NACK? | SDA remains HIGH during the ninth clock. |
| How many clocks transfer one byte? | Nine, including ACK/NACK. |
| MSB or LSB first? | MSB first. |
| Is chip select required? | No, address-based selection is used. |
| Does I2C have parity or CRC? | Not in standard I2C itself. |
| Can I2C support multiple masters? | Yes, through arbitration and clock synchronization. |
| Can devices have different speeds? | Yes, each transaction must respect applicable device and bus timing limits. |

## 12. How many slaves can be connected to I2C?

For 7-bit addressing:

2⁷ = 128

After excluding reserved addresses, there are **112 conventional 7-bit device addresses**.

For 10-bit addressing, there are 1024 possible address values.

The actual number of devices depends on address availability, bus capacitance, pull-up resistors and electrical characteristics.

## 13. What happens if two slaves have the same address?

Both slaves may acknowledge and respond simultaneously.

During writes, both devices may receive the same data. During reads, different responses may produce corrupted data due to wired-AND behavior.

Solutions:

- Configure hardware address-selection pins.
- Use an I2C multiplexer such as TCA9548A.
- Use separate I2C controllers.
- Use an I2C address translator.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 200" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="105" y="5" width="130" height="34" rx="6" stroke="#2563eb" fill="#2563eb" fill-opacity=".10"/><text x="170" y="26" text-anchor="middle" font-size="12" fill="currentColor">I2C Master</text><path d="M165 39V70 M175 39V70" stroke="#16a34a" stroke-width="2" fill="none"/><rect x="90" y="70" width="160" height="45" rx="6" stroke="#9333ea" fill="#9333ea" fill-opacity=".10"/><text x="170" y="88" text-anchor="middle" font-size="12" fill="currentColor">I2C Multiplexer</text><text x="170" y="104" text-anchor="middle" font-size="11" fill="currentColor">TCA9548A</text><path d="M125 115V132H55V150" stroke="#16a34a" stroke-width="2" fill="none"/><rect x="5" y="150" width="100" height="43" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".10"/><text x="55" y="167" text-anchor="middle" font-size="11" fill="currentColor">Sensor 1</text><text x="55" y="183" text-anchor="middle" font-size="11" fill="currentColor">0x48</text><path d="M170 115V132H170V150" stroke="#888" stroke-width="2" fill="none"/><rect x="120" y="150" width="100" height="43" rx="6" stroke="#888" fill="#888" fill-opacity=".10"/><text x="170" y="167" text-anchor="middle" font-size="11" fill="currentColor">Sensor 2</text><text x="170" y="183" text-anchor="middle" font-size="11" fill="currentColor">0x48</text><path d="M215 115V132H285V150" stroke="#888" stroke-width="2" fill="none"/><rect x="235" y="150" width="100" height="43" rx="6" stroke="#888" fill="#888" fill-opacity=".10"/><text x="285" y="167" text-anchor="middle" font-size="11" fill="currentColor">Sensor 3</text><text x="285" y="183" text-anchor="middle" font-size="11" fill="currentColor">0x48</text></svg><small>Identical-address devices are isolated on different multiplexer channels.</small></div>

## 14. What is clock stretching?

When a slave is not ready to receive or transmit data, it can hold SCL LOW to delay the master.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div data-i2c-stretch><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 150" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="119" y="8" width="118" height="118" rx="4" fill="#f59e0b" fill-opacity=".12"/><text x="178" y="22" text-anchor="middle" font-size="10" fill="currentColor">Slave processing</text><text x="25" y="56" text-anchor="middle" font-size="10" fill="currentColor">Master</text><text x="25" y="100" text-anchor="middle" font-size="10" fill="currentColor">Actual</text><path d="M48 67V40H75V67H98V40H119V67H144V40H169V67H194V40H218V67H237V40H264V67H288V40H315V67H330" stroke="#888" stroke-width="2" fill="none"/><path d="M48 112V85H75V112H98V85H119V112H237V85H264V112H288V85H315V112H330" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M119 130H237 M119 125V135 M237 125V135" stroke="#d97706" stroke-width="2" fill="none"/><text x="178" y="145" text-anchor="middle" font-size="10" fill="currentColor">Extended LOW period</text><g data-i2c-stretch-cursor><line x1="48" x2="48" y1="30" y2="118" stroke="#16a34a" stroke-width="1.5"/><circle cx="48" cy="118" r="3" fill="#16a34a"/></g></svg><span data-i2c-stretch-status>Normal clock transfer</span> <button type="button" data-i2c-stretch-replay>Replay</button></div></div>

The master must wait until SCL actually becomes HIGH before continuing. Not every I2C controller supports clock stretching.

## 15. What is arbitration in I2C?

When multiple masters attempt communication simultaneously, arbitration determines which master continues.

Each master monitors SDA while transmitting.

| Clock | Master A sends | Master B sends | Actual SDA |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 0 | 0 | 0 |
| 3 | 1 | 0 | 0 |
| Result | Loses arbitration | Wins arbitration | 0 |

Master A attempted to transmit HIGH but detected LOW. Therefore, it stops driving the bus.

Master B continues its transaction without corrupting the winning message.

## 16. What is a repeated START?

A repeated START begins another transfer without issuing STOP after the previous transfer.

```text
START
  |
Slave Address + Write
  |
Register Address
  |
Repeated START
  |
Slave Address + Read
  |
Read Data
  |
STOP
```

It is commonly used for register reads and allows the master to retain ownership of the bus between transfers.

## 17. How do you calculate I2C pull-up resistance?

Pull-up resistance depends on:

- Supply voltage.
- Device sink-current capability.
- Bus capacitance.
- Maximum permitted rise time.

Minimum resistance:

**Rmin = (VCC − VOL(max)) / IOL**

Maximum resistance:

**Rmax = tr / (0.8473 × Cbus)**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div data-i2c-calc><strong>Interactive I2C pull-up resistor calculator</strong><p>Assuming a 3 mA sink-current capability and 0.4 V maximum LOW voltage.</p><p><label>Supply voltage <select data-i2c-vcc><option>1.8</option><option selected>3.3</option><option>5</option></select> V</label> <label>I2C speed <select data-i2c-mode><option value="1000">Standard — 100 kHz</option><option value="300" selected>Fast — 400 kHz</option><option value="120">Fast Plus — 1 MHz</option></select></label></p><p><label>Bus capacitance <input data-i2c-cap type="range" min="20" max="400" step="10" value="100"> <span data-i2c-cap-value>100</span> pF</label></p><p><label>Selected pull-up resistor <input data-i2c-res type="range" min="0.5" max="10" step="0.1" value="4.7"> <span data-i2c-res-value>4.7</span> kΩ</label></p><p data-i2c-result>Minimum resistance: 0.97 kΩ; maximum: 3.54 kΩ; rise time: 398 ns; maximum: 300 ns.</p><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 130" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><path d="M35 10V105H310" stroke="#64748b" stroke-width="2" fill="none"/><path d="M35 38H310 M35 76H310" stroke="#888" stroke-dasharray="4 4"/><text x="18" y="41" text-anchor="middle" font-size="9" fill="currentColor">70%</text><text x="18" y="79" text-anchor="middle" font-size="9" fill="currentColor">30%</text><path data-i2c-curve stroke="#3b82f6" stroke-width="2.5" fill="none"/><text x="35" y="118" text-anchor="middle" font-size="9" fill="currentColor">0 ns</text><text x="285" y="118" text-anchor="middle" font-size="9" fill="currentColor">2000 ns</text></svg><p data-i2c-verdict aria-live="polite"></p><small>Actual hardware limits must be verified against device datasheets, especially in Fast Mode Plus.</small></div></div>

Common pull-up values are 2.2 kΩ, 4.7 kΩ and 10 kΩ, but there is no universal value.

## 18. What happens if the pull-up resistor is too high or too low?

| Resistance | Impact |
|---|---|
| Too high | Slow rising edges and timing violations |
| Too low | Excessive sink current and higher power consumption |
| Missing | Undefined HIGH level and communication failure |
| Correct | Reliable logic levels and timing |

## 19. Why is I2C generally slower than SPI?

I2C has passive pull-up rise times, address overhead, acknowledgements and a shared bidirectional data line.

SPI commonly uses push-pull outputs and separate transmit and receive lines, allowing higher clock frequencies and full-duplex communication.

## 20. What happens if SDA is stuck LOW?

Possible reasons include an interrupted transaction, a slave waiting for additional clocks, incorrect GPIO configuration or hardware failure.

Bus recovery procedure:

1. Configure SDA and SCL appropriately for open-drain bus recovery.
2. Release SDA.
3. Generate up to nine clock pulses on SCL.
4. Generate STOP if SDA is released.
5. Reinitialize the I2C controller.
6. Reset or power-cycle the peripheral if recovery fails.

If SCL itself is permanently stuck LOW, device reset or power cycling may be necessary.

## 21. What is I2C bit banging?

Implementing the I2C protocol using software-controlled GPIOs instead of a dedicated hardware controller.

```c
void i2c_start(void)
{
    SDA_RELEASE();
    SCL_RELEASE();

    // Wait for SCL to become HIGH
    wait_scl_high();

    delay_us(5);

    SDA_LOW();
    delay_us(5);

    SCL_LOW();
}
```

Advantages: Can use ordinary GPIO pins and provides software control over timing.

Disadvantages: CPU overhead, lower performance and timing jitter.

## 22. Polling vs Interrupt vs DMA in I2C

| Method | Working | CPU utilization |
|---|---|---|
| Polling | CPU continuously checks status registers | High |
| Interrupt | Controller interrupts CPU on events | Medium |
| DMA | Transfers data between memory and controller FIFO | Low |

DMA reduces CPU involvement in transferring larger buffers, but address transmission, ACK handling, error handling and bus control still require the I2C controller.

## 23. What happens internally in an I2C controller?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 250" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="49" y="5" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="20" text-anchor="middle" font-size="12" fill="currentColor">Application / Device Driver</text><text x="170" y="34" text-anchor="middle" font-size="9.5" fill="currentColor">Read or write request</text><path d="M170 44V54l-3 -4 M170 54l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="55" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="70" text-anchor="middle" font-size="12" fill="currentColor">I2C Controller Driver</text><text x="170" y="84" text-anchor="middle" font-size="9.5" fill="currentColor">Configure registers, IRQ, DMA</text><path d="M170 94V104l-3 -4 M170 104l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="105" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="120" text-anchor="middle" font-size="12" fill="currentColor">I2C Hardware Controller</text><text x="170" y="134" text-anchor="middle" font-size="9.5" fill="currentColor">Control registers · TX/RX FIFO</text><path d="M170 144V154l-3 -4 M170 154l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="155" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="170" text-anchor="middle" font-size="12" fill="currentColor">I2C State Machine</text><text x="170" y="184" text-anchor="middle" font-size="9.5" fill="currentColor">START · Address · ACK · STOP</text><path d="M170 194V204l-3 -4 M170 204l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="205" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="220" text-anchor="middle" font-size="12" fill="currentColor">I2C Peripheral / Slave</text><text x="170" y="234" text-anchor="middle" font-size="9.5" fill="currentColor">Register or memory access</text></svg></div>

The controller typically contains control and status registers, a clock generator, TX/RX FIFOs, a shift register, interrupt logic and a protocol state machine.

---

# Linux I2C driver interview questions

## 24. Explain Linux I2C architecture and code flow.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 350" width="100%" style="display:block;color:inherit;max-width:680px;margin:auto" role="img"><rect x="49" y="5" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="20" text-anchor="middle" font-size="12" fill="currentColor">Userspace Application</text><text x="170" y="34" text-anchor="middle" font-size="9.5" fill="currentColor">i2c-tools / ioctl /dev/i2c-X</text><path d="M170 44V54l-3 -4 M170 54l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="55" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="70" text-anchor="middle" font-size="12" fill="currentColor">I2C Client Driver / i2c-dev</text><text x="170" y="84" text-anchor="middle" font-size="9.5" fill="currentColor">i2c_transfer() / i2c_master_send()</text><path d="M170 94V104l-3 -4 M170 104l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="105" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="120" text-anchor="middle" font-size="12" fill="currentColor">Linux I2C Core</text><text x="170" y="134" text-anchor="middle" font-size="9.5" fill="currentColor">Bus locking, message dispatch</text><path d="M170 144V154l-3 -4 M170 154l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="155" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="170" text-anchor="middle" font-size="12" fill="currentColor">I2C Adapter / Controller Driver</text><text x="170" y="184" text-anchor="middle" font-size="9.5" fill="currentColor">Controller transfer callback</text><path d="M170 194V204l-3 -4 M170 204l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="205" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="220" text-anchor="middle" font-size="12" fill="currentColor">SoC I2C Hardware</text><text x="170" y="234" text-anchor="middle" font-size="9.5" fill="currentColor">MMIO registers, FIFO, IRQ, DMA</text><path d="M170 244V254l-3 -4 M170 254l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="255" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="270" text-anchor="middle" font-size="12" fill="currentColor">Physical I2C Bus</text><text x="170" y="284" text-anchor="middle" font-size="9.5" fill="currentColor">SDA + SCL</text><path d="M170 294V304l-3 -4 M170 304l3 -4" stroke="#64748b" stroke-width="2" fill="none"/><rect x="49" y="305" width="242" height="39" rx="6" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="170" y="320" text-anchor="middle" font-size="12" fill="currentColor">I2C Slave</text><text x="170" y="334" text-anchor="middle" font-size="9.5" fill="currentColor">Sensor / EEPROM / Touch / PMIC</text></svg></div>

The I2C core provides a common interface, while the adapter driver implements hardware-specific communication.

## 25. What are the important Linux I2C structures?

| Structure | Purpose |
|---|---|
| `struct i2c_adapter` | Represents an I2C bus/controller |
| `struct i2c_client` | Represents an I2C peripheral |
| `struct i2c_driver` | Represents a peripheral driver |
| `struct i2c_msg` | Represents an individual transfer message |
| `struct i2c_algorithm` | Controller-specific transfer operations |
| `struct i2c_board_info` | Device instantiation information |

## 26. What are important Linux I2C APIs?

| API | Purpose |
|---|---|
| `i2c_transfer()` | Transfers one or more messages |
| `i2c_master_send()` | Writes bytes |
| `i2c_master_recv()` | Reads bytes |
| `i2c_smbus_read_byte_data()` | Reads a byte from a register |
| `i2c_smbus_write_byte_data()` | Writes a byte to a register |
| `i2c_add_driver()` | Registers a client driver |
| `i2c_add_adapter()` | Registers an I2C adapter |
| `i2c_check_functionality()` | Checks adapter capabilities |

## 27. How do you write an I2C register in a Linux kernel driver?

```c
static int write_reg(struct i2c_client *client,
                     u8 reg, u8 value)
{
    u8 buf[2] = {reg, value};
    int ret;

    ret = i2c_master_send(client, buf, 2);

    if (ret < 0)
        return ret;

    return ret == 2 ? 0 : -EIO;
}
```

Usage:

```c
write_reg(client, 0x10, 0xAB);
```

## 28. How do you read an I2C register using a repeated START?

```c
static int read_reg(struct i2c_client *client,
                    u8 reg, u8 *value)
{
    struct i2c_msg msgs[2] = {
        {
            .addr  = client->addr,
            .flags = 0,
            .len   = 1,
            .buf   = &reg,
        },
        {
            .addr  = client->addr,
            .flags = I2C_M_RD,
            .len   = 1,
            .buf   = value,
        },
    };

    int ret = i2c_transfer(client->adapter, msgs, 2);

    if (ret < 0)
        return ret;

    return ret == 2 ? 0 : -EIO;
}
```

Sending both messages in one `i2c_transfer()` call allows a combined write/read transaction with a repeated START on a capable adapter.

## 29. How do you configure I2C in Device Tree?

```dts
&i2c0 {
    status = "okay";
    clock-frequency = <400000>;

    sensor@48 {
        compatible = "vendor,sensor";
        reg = <0x48>;
    };

    eeprom@50 {
        compatible = "atmel,24c02";
        reg = <0x50>;
    };

    rtc@68 {
        compatible = "dallas,ds1307";
        reg = <0x68>;
    };
};
```

Linux uses the `compatible` property to match peripheral drivers and `reg` to determine the slave address.

This is an illustrative Device Tree configuration; actual bindings depend on the hardware.

## 30. How do you debug I2C communication in Linux?

```bash
# List available I2C buses
i2cdetect -l

# Scan I2C bus 1
i2cdetect -y 1

# Read register 0x10 from slave 0x50
i2cget -y 1 0x50 0x10

# Write 0xAB into register 0x10
i2cset -y 1 0x50 0x10 0xAB

# Combined write/read transaction
i2ctransfer -y 1 w1@0x50 0x10 r1

# Check kernel logs
dmesg | grep -i i2c

# List registered I2C devices
ls /sys/bus/i2c/devices/
```

Use scanning and register-access commands carefully. Some devices can react unexpectedly to probing, and writes can change hardware configuration.

## 31. What are common I2C Linux error codes?

| Error | Value | Possible reason |
|---|---:|---|
| `ENXIO` | -6 | Address NACK or device not responding |
| `EIO` | -5 | General communication error |
| `EAGAIN` | -11 | Arbitration lost or temporary failure |
| `EBUSY` | -16 | Bus busy |
| `EINVAL` | -22 | Invalid transfer parameter |
| `EREMOTEIO` | -121 | Remote device communication failure, often NACK |
| `ETIMEDOUT` | -110 | Transfer timeout |

Exact error reporting depends on the controller driver.

## 32. How do you debug an I2C slave not responding?

1. Verify peripheral power supply and reset GPIO.
2. Check SDA/SCL pinmux configuration.
3. Check pull-up resistors and voltage levels.
4. Verify the 7-bit slave address.
5. Check the I2C clock frequency.
6. Capture SDA/SCL using a logic analyzer or oscilloscope.
7. Identify whether NACK occurs during address or data transmission.
8. Check Device Tree, driver probe and kernel logs.
9. Check clock stretching, timeouts and bus recovery.
10. Reset the peripheral and retry if appropriate.

## 33. Advanced scenario-based interview questions

| Question | Answer |
|---|---|
| I2C works at 100 kHz but fails at 400 kHz. Why? | High capacitance, weak pull-ups, device speed limitations or timing violations. |
| Why does the first transfer fail after boot? | Peripheral power-on delay, reset timing or incorrect initialization sequence. |
| Why does the slave NACK during an EEPROM write? | The device may be busy completing its internal programming cycle. |
| Can I call `i2c_transfer()` from an interrupt handler? | Generally not from hard IRQ context because the normal transfer API may sleep. |
| How do multiple Linux threads access the same I2C bus? | The I2C core serializes normal transfers through bus locking. |
| Are individual register read-modify-write operations atomic? | Not automatically. Higher-level locking may be required. |
| Can I connect 1.8 V and 3.3 V I2C devices? | Yes, using compatible voltage thresholds or a suitable bidirectional level shifter. |
| Why does `i2cdetect` show `UU`? | The address is already claimed by a kernel driver. |
| Can ACK confirm that register data is correct? | No. It confirms protocol-level acknowledgement, not application-level correctness. |
| What is the maximum I2C packet size? | No universal protocol-level byte count; practical limits depend on controller and device. |
| Why are there eight pulses on SCL but no ninth pulse? | The transfer may have been interrupted or the controller/software configuration may be incorrect. |
| Can two slaves communicate directly? | Not under normal slave-only operation; a controller must initiate the transaction. |
| Does DMA improve I2C bus speed? | Not directly. It reduces CPU overhead. |
| What is SMBus? | An I2C-related protocol with additional electrical, timing and transaction requirements. |
| What is I3C? | A newer interface offering higher performance, dynamic addressing and in-band interrupts, with support for compatible legacy I2C devices. |

## 34. I2C vs SPI vs UART

| Feature | I2C | SPI | UART |
|---|---|---|---|
| Signal wires | 2 | Usually 4 or more | Usually 2 |
| Communication | Synchronous | Synchronous | Asynchronous |
| Duplex | Half | Full | Full |
| Device selection | Address | Chip select | Normally point-to-point |
| Multiple slaves | Yes | Yes | Not natively |
| ACK | Built-in | No | No |
| Clock | SCL | SCLK | None |
| Pull-up resistors | Required in conventional I2C | Normally not | Normally not |
| Arbitration | Supported | Not natively | Not natively |
| Typical speed | 100–400 kbps | Several Mbps | 115200 baud |
| Complexity | Medium | Low | Low |
| Applications | Sensors, PMIC, EEPROM | Flash, ADC, display | Debugging, GPS, console |

## 35. I2C quick revision cheat sheet

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px"><div><small>Signal wires</small><br><strong>2 — SDA and SCL</strong></div><div><small>Clocks per byte</small><br><strong>9 — 8 data + 1 ACK</strong></div><div><small>Standard addresses</small><br><strong>112 non-reserved 7-bit addresses</strong></div><div><small>Address widths</small><br><strong>7 / 10 bits</strong></div><div><small>ACK / NACK</small><br><strong>0 / 1</strong></div><div><small>Read / Write bit</small><br><strong>1 / 0</strong></div><div><small>Output type</small><br><strong>Open-drain</strong></div><div><small>Bit order</small><br><strong>MSB first</strong></div><div><small>Clock stretching</small><br><strong>SCL held LOW</strong></div><div><small>Bus recovery</small><br><strong>Up to 9 SCL pulses</strong></div></div></div>

**Best interview definition:** I2C is a two-wire, synchronous, address-based, serial communication protocol supporting multiple masters and slaves. It uses open-drain SDA and SCL signals, pull-up resistors, hardware acknowledgements, clock stretching and arbitration for shared-bus communication.

Official reference: [NXP I2C Bus Specification — UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf).

<script>
(function(){
  const root=document.currentScript.parentElement;
  const sim=root.querySelector('[data-i2c-sim]');
  if(sim){
    const q=n=>sim.querySelector('[data-i2c-'+n+']');
    const addresses=[0x48,0x50,0x68],names=['Sensor','EEPROM','RTC'],xs=[60,175,290];
    let index=-1,timer=null,raf=0;
    const hex=n=>'0x'+n.toString(16).toUpperCase().padStart(2,'0');
    function sequence(){let a=Number(q('target').value);return [
      ['START','Master pulls SDA LOW while SCL is HIGH.','S',null],
      ['Address + Write','All slaves see '+hex(addresses[a]*2)+'. Only '+names[a]+' matches the 7-bit address.',hex(addresses[a]*2),addresses[a]*2],
      ['ACK','Selected slave pulls SDA LOW during the ninth clock pulse.','ACK',null],
      ['Register address','Master sends example register or memory offset 0x10.','0x10',16],
      ['ACK','Slave acknowledges the register or memory offset.','ACK',null],
      ['Data','Master writes example data byte 0xAB.','0xAB',171],
      ['ACK','Slave acknowledges the received byte.','ACK',null],
      ['STOP','Master releases SDA HIGH while SCL is HIGH. Bus becomes idle.','P',null]
    ];}
    function wave(v){
      let bits=v.toString(2).padStart(8,'0').split('').map(Number);bits.push(0);
      let sda='',scl='',prev=1,labels='';
      for(let i=0;i<9;i++){let x=49+i*32,b=bits[i],y=b?15:35;
        sda+=(i?' L':'M')+x+' '+(prev?15:35)+' V'+y+' H'+(x+32);prev=b;
        scl+=(i?' L':'M')+x+' 80 H'+(x+7)+' V60 H'+(x+25)+' V80 H'+(x+32);
        labels+='<text x="'+(x+16)+'" y="49" fill="currentColor" text-anchor="middle" font-size="9">'+(i===8?'ACK':b)+'</text>';
      }
      q('wave').innerHTML='<text x="4" y="25" fill="currentColor" font-size="11">SDA</text><text x="4" y="72" fill="currentColor" font-size="11">SCL</text><rect x="305" y="3" width="32" height="86" fill="#16a34a" fill-opacity=".1"/><path d="'+sda+'" fill="none" stroke="#16a34a" stroke-width="2"/><path d="'+scl+'" fill="none" stroke="#3b82f6" stroke-width="2"/>'+labels+'<text x="175" y="96" fill="currentColor" font-size="9" text-anchor="middle">8 data bits + 1 acknowledgement clock</text>';
    }
    function render(){
      const a=Number(q('target').value),seq=sequence();
      sim.querySelectorAll('[data-i2c-slave]').forEach((g,i)=>{let rect=g.querySelector('rect');rect.setAttribute('stroke',i===a?'#16a34a':'#64748b');rect.setAttribute('fill',i===a?'#16a34a':'#64748b');});
      q('frames').replaceChildren();seq.forEach((s,i)=>{let span=document.createElement('span');span.textContent=s[2];span.style.cssText='border:1px solid #94a3b8;border-radius:4px;padding:5px;font-family:monospace;background:'+(i===index?'#2563eb':i<index?'#16a34a22':'transparent')+';'+(i===index?'color:white':'');q('frames').append(span);});
      cancelAnimationFrame(raf);q('packet').setAttribute('visibility','hidden');
      if(index<0){q('stage').textContent='Bus idle';q('detail').textContent='SDA = HIGH, SCL = HIGH. Press Play to start the transaction.';wave(addresses[a]*2);return;}
      let s=seq[index];q('stage').textContent=(index+1)+' / 8 — '+s[0];q('detail').textContent=s[1];let last=seq.slice(0,index+1).reverse().find(t=>t[3]!==null);wave(last?last[3]:addresses[a]*2);
      if(index===0||index===7)return;
      const reverse=s[0]==='ACK',x=xs[a],points=[[175,50],[175,85],[x,85],[x,145]];if(reverse)points.reverse();
      const lengths=points.slice(1).map((p,i)=>Math.hypot(p[0]-points[i][0],p[1]-points[i][1])),total=lengths.reduce((a,b)=>a+b,0),start=performance.now();
      q('byte').textContent=s[2];q('packet').setAttribute('visibility','visible');
      function move(t){let d=Math.min(1,(t-start)/950)*total,i=0;while(i<lengths.length-1&&d>=lengths[i]){d-=lengths[i];i++;}let f=lengths[i]?d/lengths[i]:1,p=points[i],n=points[i+1];q('packet').setAttribute('transform','translate('+(p[0]+(n[0]-p[0])*f)+','+(p[1]+(n[1]-p[1])*f)+')');if(t-start<950)raf=requestAnimationFrame(move);}
      raf=requestAnimationFrame(move);
    }
    function pause(){clearInterval(timer);timer=null;q('play').textContent='▶ Play';}
    function next(){index=index>=7?-1:index+1;render();if(index===7)pause();}
    q('play').addEventListener('click',()=>{if(timer){pause();return;}if(index===7)index=-1;next();if(index!==7){timer=setInterval(next,1600);q('play').textContent='Ⅱ Pause';}});
    q('step').addEventListener('click',()=>{pause();next();});q('reset').addEventListener('click',()=>{pause();index=-1;render();});q('target').addEventListener('change',()=>{pause();index=-1;render();});render();
  }
  const stretch=root.querySelector('[data-i2c-stretch]');
  if(stretch){
    let start=performance.now(),raf=0;const q=n=>stretch.querySelector('[data-i2c-stretch-'+n+']');
    function tick(now){const t=(now-start)%5000;q('cursor').setAttribute('transform','translate('+(282*t/5000)+' 0)');q('status').textContent=t<1260?'Master generates SCL':t<3350?'Slave holds SCL LOW — master waits':'Slave releases SCL — transfer resumes';if(stretch.isConnected)raf=requestAnimationFrame(tick);}
    q('replay').addEventListener('click',()=>{cancelAnimationFrame(raf);start=performance.now();raf=requestAnimationFrame(tick);});
    if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches)raf=requestAnimationFrame(tick);
  }
  const calc=root.querySelector('[data-i2c-calc]');
  if(calc){
    const q=n=>calc.querySelector('[data-i2c-'+n+']');
    function update(){const v=Number(q('vcc').value),c=Number(q('cap').value),m=Number(q('mode').value),r=Number(q('res').value),min=(v-.4)/3,max=m/(.8473*c),rise=.8473*r*c;
      q('cap-value').textContent=c;q('res-value').textContent=r.toFixed(1);q('result').textContent='Minimum resistance: '+min.toFixed(2)+' kΩ; maximum: '+max.toFixed(2)+' kΩ; calculated rise time: '+rise.toFixed(0)+' ns; maximum rise time: '+m+' ns.';
      q('verdict').textContent=r>=min&&r<=max?'Selected resistor meets the calculated limits.':max<min?'No valid resistor range under these assumptions.':r<min?'Resistance too low — excessive sink current.':'Resistance too high — slow rise time.';
      q('curve').setAttribute('d',Array.from({length:101},(_,i)=>(i?'L':'M')+(35+i*2.7)+' '+(105-95*(1-Math.exp(-(i/100*2000)/(r*c))))).join(' '));
    }
    calc.addEventListener('input',update);calc.addEventListener('change',update);update();
  }
})();
</script>


### all about SPI {M}

# All About SPI (Serial Peripheral Interface)

## 1. What is SPI?

SPI is a **synchronous, full-duplex, serial communication protocol** used to communicate between a controller (CPU/MCU) and peripheral devices.

It was originally developed by Motorola and is commonly used in embedded systems for high-speed, short-distance communication.

| Parameter | Description |
|---|---|
| Full form | Serial Peripheral Interface |
| Communication | Synchronous |
| Data transfer | Full-duplex |
| Number of signals | Typically 4 |
| Speed | Typically 1–50 MHz; can be higher |
| Addressing | Chip select based |
| Multiple peripherals | Supported |
| Acknowledgement | No built-in ACK |
| Clock generator | Master |
| Hardware complexity | Low |

## 2. Why do we use SPI?

- High-speed communication compared to conventional I2C and UART.
- Simultaneous transmission and reception.
- No device addressing overhead.
- Simple hardware implementation.
- Suitable for transferring large amounts of data.

**Applications:** Flash memory, EEPROM, ADC, DAC, TFT displays, SD cards, sensors, cameras and wireless modules.

## 3. SPI signals

| Signal | Full form | Direction |
|---|---|---|
| MOSI | Master Out Slave In | Master → Slave |
| MISO | Master In Slave Out | Slave → Master |
| SCLK | Serial Clock | Master → Slave |
| CS/SS | Chip Select / Slave Select | Master → Slave |

CS is typically active LOW.

## 4. How does SPI work?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div data-spi-live><strong>SPI live data transfer</strong><div style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0"><button type="button" data-spi-play>Pause</button><button type="button" data-spi-step>Step</button><button type="button" data-spi-reset>Reset</button></div><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 240" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="5" y="25" width="85" height="184" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><rect x="270" y="25" width="85" height="184" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="47" y="45" text-anchor="middle" font-size="11" fill="currentColor">MASTER</text><text x="47" y="59" text-anchor="middle" font-size="11" fill="currentColor">MCU</text><text x="312" y="45" text-anchor="middle" font-size="11" fill="currentColor">SLAVE</text><text x="312" y="59" text-anchor="middle" font-size="11" fill="currentColor">Sensor</text><text x="47" y="122" text-anchor="middle" font-size="11" fill="currentColor">TX / RX</text><text x="312" y="122" text-anchor="middle" font-size="11" fill="currentColor">TX / RX</text><text x="180" y="25" text-anchor="middle" font-size="11" fill="#168b64">MOSI: 0xA5 →</text><text x="180" y="79" text-anchor="middle" font-size="11" fill="#4385d9">← MISO: 0x3C</text><text x="180" y="132" text-anchor="middle" font-size="11" fill="currentColor">SCLK →</text><text x="180" y="181" text-anchor="middle" font-size="11" fill="#d97706">CS → LOW (0)</text><path d="M90 46 H270 M264 42 L270 46 L264 50" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M90 100 H270 M96 96 L90 100 L96 104" fill="none" stroke="#4385d9" stroke-width="1.6" /><path d="M90 152 H100 V140 H110 V152 H120 V140 H130 V152 H140 V140 H150 V152 H160 V140 H170 V152 H180 V140 H190 V152 H200 V140 H210 V152 H220 V140 H230 V152 H240 V140 H250 V152 H270" fill="none" stroke="currentColor" stroke-width="1.6" /><path d="M90 195 H270" fill="none" stroke="#d97706" stroke-width="1.6" /><g data-spi-mosi><rect x="94" y="37" width="18" height="18" rx="4" fill="#168b64"/><text x="103" y="50" text-anchor="middle" font-size="11" fill="white">1</text></g><g data-spi-miso><rect x="248" y="91" width="18" height="18" rx="4" fill="#4385d9"/><text x="257" y="104" text-anchor="middle" font-size="11" fill="white">0</text></g><circle data-spi-clock cx="102" cy="146" r="3" fill="#d97706"/><text x="180" y="228" text-anchor="middle" font-size="11" fill="currentColor">Both devices shift data simultaneously.</text></svg><div style="text-align:center" data-spi-status>Bit 1 of 8</div><small>Illustrative animation, not an electrical timing capture.</small></div></div>

1. Master pulls the CS line LOW.
2. Master generates the clock on SCLK.
3. Master transmits data through MOSI.
4. Slave simultaneously transmits data through MISO.
5. Both devices sample data on the configured clock edge.
6. After the transaction, master pulls CS HIGH.

For an 8-bit transfer in standard single-data-rate SPI, eight clock cycles are required.

**Example:**

| Device | Transmitted | Received |
|---|---|---|
| Master | 0xA5 | 0x3C |
| Slave | 0x3C | 0xA5 |

Both devices exchange data using their shift registers.

## 5. How are multiple slaves connected in SPI?

MOSI, MISO and SCLK are shared among all slaves, but each slave normally has a separate CS line.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 310" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="8" y="63" width="82" height="219" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="49" y="91" text-anchor="middle" font-size="11" fill="currentColor">Master</text><rect x="258" y="13" width="84" height="82" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="300" y="30" text-anchor="middle" font-size="11" fill="currentColor">Slave 1</text><path d="M124 44 H258" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M150 56 H258" fill="none" stroke="#4385d9" stroke-width="1.6" /><path d="M176 68 H258" fill="none" stroke="#d97706" stroke-width="1.6" /><text x="277" y="42" text-anchor="middle" font-size="8" fill="currentColor">MOSI</text><text x="277" y="54" text-anchor="middle" font-size="8" fill="currentColor">MISO</text><text x="277" y="66" text-anchor="middle" font-size="8" fill="currentColor">SCLK</text><text x="273" y="78" text-anchor="middle" font-size="8" fill="currentColor">CS</text><text x="310" y="89" text-anchor="middle" font-size="9" fill="#168b64">Selected</text><circle cx="124" cy="44" r="2.7" fill="#168b64"/><circle cx="150" cy="56" r="2.7" fill="#4385d9"/><circle cx="176" cy="68" r="2.7" fill="#d97706"/><path d="M90 208 H200 V80 H258" fill="none" stroke="#168b64" stroke-width="1.6" /><text x="63" y="211" text-anchor="middle" font-size="11" fill="currentColor">CS1=0</text><rect x="258" y="113" width="84" height="82" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="300" y="130" text-anchor="middle" font-size="11" fill="currentColor">Slave 2</text><path d="M124 144 H258" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M150 156 H258" fill="none" stroke="#4385d9" stroke-width="1.6" /><path d="M176 168 H258" fill="none" stroke="#d97706" stroke-width="1.6" /><text x="277" y="142" text-anchor="middle" font-size="8" fill="currentColor">MOSI</text><text x="277" y="154" text-anchor="middle" font-size="8" fill="currentColor">MISO</text><text x="277" y="166" text-anchor="middle" font-size="8" fill="currentColor">SCLK</text><text x="273" y="178" text-anchor="middle" font-size="8" fill="currentColor">CS</text><text x="310" y="189" text-anchor="middle" font-size="9" fill="#64748b">Inactive</text><circle cx="124" cy="144" r="2.7" fill="#168b64"/><circle cx="150" cy="156" r="2.7" fill="#4385d9"/><circle cx="176" cy="168" r="2.7" fill="#d97706"/><path d="M90 233 H220 V180 H258" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3"/><text x="63" y="236" text-anchor="middle" font-size="11" fill="currentColor">CS2=1</text><rect x="258" y="213" width="84" height="82" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="300" y="230" text-anchor="middle" font-size="11" fill="currentColor">Slave 3</text><path d="M124 244 H258" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M150 256 H258" fill="none" stroke="#4385d9" stroke-width="1.6" /><path d="M176 268 H258" fill="none" stroke="#d97706" stroke-width="1.6" /><text x="277" y="242" text-anchor="middle" font-size="8" fill="currentColor">MOSI</text><text x="277" y="254" text-anchor="middle" font-size="8" fill="currentColor">MISO</text><text x="277" y="266" text-anchor="middle" font-size="8" fill="currentColor">SCLK</text><text x="273" y="278" text-anchor="middle" font-size="8" fill="currentColor">CS</text><text x="310" y="289" text-anchor="middle" font-size="9" fill="#64748b">Inactive</text><circle cx="124" cy="244" r="2.7" fill="#168b64"/><circle cx="150" cy="256" r="2.7" fill="#4385d9"/><circle cx="176" cy="268" r="2.7" fill="#d97706"/><path d="M90 258 H240 V280 H258" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3"/><text x="63" y="261" text-anchor="middle" font-size="11" fill="currentColor">CS3=1</text><path d="M90 113 H124 V244 M124 113 V44" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M90 137 H150 V256 M150 137 V56" fill="none" stroke="#4385d9" stroke-width="1.6" /><path d="M90 161 H176 V268 M176 161 V68" fill="none" stroke="#d97706" stroke-width="1.6" /><text x="62" y="116" text-anchor="middle" font-size="11" fill="#168b64">MOSI</text><text x="62" y="140" text-anchor="middle" font-size="11" fill="#4385d9">MISO</text><text x="62" y="164" text-anchor="middle" font-size="11" fill="#d97706">SCLK</text></svg><small>Three shared communication lines and three independent chip-select lines. Common ground omitted for clarity.</small></div>

| Selected slave | CS1 | CS2 | CS3 |
|---|---:|---:|---:|
| Slave 1 | 0 | 1 | 1 |
| Slave 2 | 1 | 0 | 1 |
| Slave 3 | 1 | 1 | 0 |
| No slave | 1 | 1 | 1 |

Unselected slaves must keep their MISO output in a **high-impedance (Hi-Z) state** to avoid bus contention.

For N independently selected slaves, typically N + 3 signal lines are required.

## 6. What are CPOL and CPHA?

SPI supports four operating modes based on clock polarity and clock phase.

- **CPOL (Clock Polarity):** Determines the idle state of the clock.
- **CPHA (Clock Phase):** Determines which clock edge is used to sample data.

| Mode | CPOL | CPHA | Clock idle | Sampling edge |
|---|---:|---:|---|---|
| Mode 0 | 0 | 0 | LOW | Rising |
| Mode 1 | 0 | 1 | LOW | Falling |
| Mode 2 | 1 | 0 | HIGH | Falling |
| Mode 3 | 1 | 1 | HIGH | Rising |

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div data-spi-timing><strong>Interactive SPI timing diagram</strong><div style="display:flex;gap:8px;margin:10px 0;flex-wrap:wrap"><label>SPI mode: <select data-spi-mode><option value="0">Mode 0</option><option value="1">Mode 1</option><option value="2">Mode 2</option><option value="3">Mode 3</option></select></label></div><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 208" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><text x="15" y="39" text-anchor="middle" font-size="11" fill="currentColor">CS</text><path d="M48 28 H56 V44 H320 V28 H333" fill="none" stroke="#d97706" stroke-width="1.6" /><text x="19" y="77" text-anchor="middle" font-size="11" fill="currentColor">SCLK</text><path data-spi-wave fill="none" stroke="currentColor" stroke-width="1.8" d="M48 82 H68 V66 H84 V82 H100 V66 H116 V82 H132 V66 H148 V82 H164 V66 H180 V82 H196 V66 H212 V82 H228 V66 H244 V82 H260 V66 H276 V82 H292 V66 H308 V82 H333"/><g data-spi-samples></g><text x="18" y="122" text-anchor="middle" font-size="11" fill="currentColor">MOSI</text><g data-spi-bits="MOSI"><rect x="60" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="76" y="123" text-anchor="middle" font-size="12" fill="#168b64">1</text><rect x="92" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="108" y="123" text-anchor="middle" font-size="12" fill="#168b64">0</text><rect x="124" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="140" y="123" text-anchor="middle" font-size="12" fill="#168b64">1</text><rect x="156" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="172" y="123" text-anchor="middle" font-size="12" fill="#168b64">0</text><rect x="188" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="204" y="123" text-anchor="middle" font-size="12" fill="#168b64">0</text><rect x="220" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="236" y="123" text-anchor="middle" font-size="12" fill="#168b64">1</text><rect x="252" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="268" y="123" text-anchor="middle" font-size="12" fill="#168b64">0</text><rect x="284" y="107" width="32" height="24" fill="#168b64" fill-opacity=".09" stroke="#168b64" stroke-width=".8"/><text x="300" y="123" text-anchor="middle" font-size="12" fill="#168b64">1</text></g><text x="18" y="164" text-anchor="middle" font-size="11" fill="currentColor">MISO</text><g data-spi-bits="MISO"><rect x="60" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="76" y="165" text-anchor="middle" font-size="12" fill="#4385d9">0</text><rect x="92" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="108" y="165" text-anchor="middle" font-size="12" fill="#4385d9">0</text><rect x="124" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="140" y="165" text-anchor="middle" font-size="12" fill="#4385d9">1</text><rect x="156" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="172" y="165" text-anchor="middle" font-size="12" fill="#4385d9">1</text><rect x="188" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="204" y="165" text-anchor="middle" font-size="12" fill="#4385d9">1</text><rect x="220" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="236" y="165" text-anchor="middle" font-size="12" fill="#4385d9">1</text><rect x="252" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="268" y="165" text-anchor="middle" font-size="12" fill="#4385d9">0</text><rect x="284" y="149" width="32" height="24" fill="#4385d9" fill-opacity=".09" stroke="#4385d9" stroke-width=".8"/><text x="300" y="165" text-anchor="middle" font-size="12" fill="#4385d9">0</text></g><text x="76" y="15" text-anchor="middle" font-size="9" fill="currentColor">B7</text><text x="108" y="15" text-anchor="middle" font-size="9" fill="currentColor">B6</text><text x="140" y="15" text-anchor="middle" font-size="9" fill="currentColor">B5</text><text x="172" y="15" text-anchor="middle" font-size="9" fill="currentColor">B4</text><text x="204" y="15" text-anchor="middle" font-size="9" fill="currentColor">B3</text><text x="236" y="15" text-anchor="middle" font-size="9" fill="currentColor">B2</text><text x="268" y="15" text-anchor="middle" font-size="9" fill="currentColor">B1</text><text x="300" y="15" text-anchor="middle" font-size="9" fill="currentColor">B0</text><path d="M65 195 H86" fill="none" stroke="#168b64" stroke-width="1.6" stroke-dasharray="3 3"/><text x="151" y="199" text-anchor="middle" font-size="10" fill="currentColor">Data sampling edge</text></svg><div data-spi-mode-status>CPOL = 0 (Idle LOW), CPHA = 0 (First edge). Sampling occurs on the rising clock edge.</div><small>Master and slave must use the same SPI mode.</small></div></div>

## 7. Internal hardware architecture of SPI

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 218" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="5" y="8" width="137" height="200" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="73" y="27" text-anchor="middle" font-size="11" fill="currentColor">Master</text><rect x="22" y="39" width="103" height="32" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="73" y="52" text-anchor="middle" font-size="11" fill="currentColor">TX / RX Buffer</text><text x="73" y="64" text-anchor="middle" font-size="9" fill="currentColor">CPU / DMA</text><path d="M73 71 V91" fill="none" stroke="currentColor" stroke-width="1.6" /><text x="73" y="105" text-anchor="middle" font-size="11" fill="currentColor">Shift register</text><rect x="13" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="20.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="28" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="35.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="43" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="50.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="58" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="65.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="73" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="80.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="88" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="95.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="103" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="110.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="118" y="112" width="15" height="24" rx="5" stroke="#168b64" fill="#168b64" fill-opacity=".10"/><text x="125.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="198" y="8" width="137" height="200" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="266" y="27" text-anchor="middle" font-size="11" fill="currentColor">Slave</text><rect x="215" y="39" width="103" height="32" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="266" y="52" text-anchor="middle" font-size="11" fill="currentColor">TX / RX Buffer</text><text x="266" y="64" text-anchor="middle" font-size="9" fill="currentColor">Peripheral logic</text><path d="M266 71 V91" fill="none" stroke="currentColor" stroke-width="1.6" /><text x="266" y="105" text-anchor="middle" font-size="11" fill="currentColor">Shift register</text><rect x="206" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="213.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="221" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="228.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="236" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="243.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="251" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="258.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="266" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="273.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="281" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="288.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">1</text><rect x="296" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="303.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><rect x="311" y="112" width="15" height="24" rx="5" stroke="#4385d9" fill="#4385d9" fill-opacity=".10"/><text x="318.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">0</text><path d="M133 119 H206 M201 115 L206 119 L201 123" fill="none" stroke="#168b64" stroke-width="1.6" /><text x="170" y="112" text-anchor="middle" font-size="9" fill="#168b64">MOSI</text><path d="M326 136 V153 H13 V136 M9 141 L13 136 L17 141" fill="none" stroke="#4385d9" stroke-width="1.6" /><text x="170" y="149" text-anchor="middle" font-size="9" fill="#4385d9">MISO</text><rect x="22" y="170" width="103" height="25" rx="5" stroke="#d97706" fill="#d97706" fill-opacity=".10"/><text x="73" y="186" text-anchor="middle" font-size="11" fill="currentColor">Clock generator</text><path d="M125 182 H266 V161" fill="none" stroke="#d97706" stroke-width="1.6" /><text x="170" y="177" text-anchor="middle" font-size="9" fill="#d97706">SCLK</text></svg></div>

The SPI controller typically contains:

- Transmit and receive registers.
- Shift registers.
- Clock generator and prescaler.
- TX/RX FIFOs.
- Control and status registers.
- Interrupt controller interface.
- DMA interface.

The CPU writes data into the TX register or FIFO. The shift register serializes the data, while incoming bits are assembled and stored in the RX register or FIFO.

## 8. SPI communication using polling, interrupt and DMA

| Method | Working | Suitable for |
|---|---|---|
| Polling | CPU continuously checks status flags | Small transfers |
| Interrupt | CPU is notified when data is ready | Medium-sized transfers |
| DMA | DMA transfers data between RAM and SPI | Large transfers |

**DMA data flow:**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px"><div style="border:1px solid #94a3b8;border-radius:6px;padding:10px;text-align:center"><strong>RAM</strong><br/><small>TX/RX buffer</small></div><span aria-hidden="true">↔</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:10px;text-align:center"><strong>DMA</strong><br/><small>Controller</small></div><span aria-hidden="true">↔</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:10px;text-align:center"><strong>SPI</strong><br/><small>TX/RX FIFO</small></div><span aria-hidden="true">↔</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:10px;text-align:center"><strong>Slave</strong><br/><small>Peripheral</small></div></div></div>

CPU configures DMA and SPI, then receives a completion notification.

DMA reduces CPU utilization and is particularly useful for displays, flash memory and continuous high-speed data transfers.

## 9. SPI vs I2C vs UART

| Feature | SPI | I2C | UART |
|---|---|---|---|
| Communication | Synchronous | Synchronous | Asynchronous |
| Signals | 4 typically | 2 | 2 |
| Duplex | Full | Half | Full |
| Speed | High | Moderate | Typically lower |
| Addressing | Chip select | Address based | None built-in |
| ACK | No | Yes | No built-in |
| Multiple slaves | Yes | Yes | Not natively |
| Pull-up resistors | Normally no | Yes | Normally no |
| Arbitration | No built-in | Supported | No built-in |
| Hardware complexity | Low | Moderate | Low |

## 10. SPI variants

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;align-items:center;gap:12px;margin:8px 0"><div style="width:116px;flex-shrink:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 66" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="2" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><rect x="92" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="15" y="35" text-anchor="middle" font-size="11" fill="currentColor">M</text><text x="105" y="35" text-anchor="middle" font-size="11" fill="currentColor">S</text><path d="M28 8 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 58 H92" fill="none" stroke="#168b64" stroke-width="1.6" /></svg></div><div><strong>Standard SPI</strong><br/>One data line per direction; full-duplex possible.</div></div><div style="display:flex;align-items:center;gap:12px;margin:8px 0"><div style="width:116px;flex-shrink:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 66" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="2" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><rect x="92" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="15" y="35" text-anchor="middle" font-size="11" fill="currentColor">M</text><text x="105" y="35" text-anchor="middle" font-size="11" fill="currentColor">S</text><path d="M28 8 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 58 H92" fill="none" stroke="#168b64" stroke-width="1.6" /></svg></div><div><strong>Dual SPI</strong><br/>Two bidirectional data lines.</div></div><div style="display:flex;align-items:center;gap:12px;margin:8px 0"><div style="width:116px;flex-shrink:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 66" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="2" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><rect x="92" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="15" y="35" text-anchor="middle" font-size="11" fill="currentColor">M</text><text x="105" y="35" text-anchor="middle" font-size="11" fill="currentColor">S</text><path d="M28 8 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 24.666666666666668 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 41.333333333333336 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 58 H92" fill="none" stroke="#168b64" stroke-width="1.6" /></svg></div><div><strong>Quad SPI (QSPI)</strong><br/>Four bidirectional data lines; commonly used for NOR flash.</div></div><div style="display:flex;align-items:center;gap:12px;margin:8px 0"><div style="width:116px;flex-shrink:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 66" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="2" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><rect x="92" y="3" width="26" height="60" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="15" y="35" text-anchor="middle" font-size="11" fill="currentColor">M</text><text x="105" y="35" text-anchor="middle" font-size="11" fill="currentColor">S</text><path d="M28 8 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 15.142857142857142 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 22.285714285714285 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 29.428571428571427 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 36.57142857142857 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 43.714285714285715 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 50.857142857142854 H92" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M28 58 H92" fill="none" stroke="#168b64" stroke-width="1.6" /></svg></div><div><strong>Octal SPI (OSPI)</strong><br/>Eight data lines for high-speed memory access.</div></div><small>Data lines shown only; clock and chip-select lines are omitted.</small></div>

QSPI and OSPI are commonly used for **Execute In Place (XIP)**, allowing processors to execute instructions directly from compatible external flash memory.

# Frequently asked SPI interview questions

## 11. Basic interview questions

**Q1. Why is SPI synchronous?**

Because the master provides a common clock for synchronizing transmission and reception.

**Q2. Why is SPI full-duplex?**

It uses separate MOSI and MISO lines, allowing simultaneous transmission and reception.

**Q3. Why is SPI faster than I2C?**

SPI typically uses push-pull outputs, higher clock frequencies and has no mandatory addressing or acknowledgement overhead.

**Q4. Does SPI require pull-up resistors?**

Normally no. SPI uses push-pull outputs. A pull-up on active-low CS may be used to keep slaves deselected during startup.

**Q5. Does SPI have device addressing?**

No. Devices are normally selected using dedicated chip-select signals.

**Q6. Does SPI provide acknowledgement?**

No. Acknowledgement, CRC and error detection must be implemented by the device-specific protocol or hardware extensions.

**Q7. Who generates the SPI clock?**

The master.

**Q8. Can a slave initiate communication?**

No. A slave can use a separate interrupt or data-ready GPIO to request service from the master.

**Q9. What is the maximum SPI speed?**

There is no universal maximum. It depends on the controller, slave, PCB design, signal integrity and timing requirements.

**Q10. Is SPI MSB-first or LSB-first?**

Both are possible depending on the controller and peripheral configuration. MSB-first is common.

## 12. Intermediate interview questions

**Q11. What happens if two slaves are selected simultaneously?**

Both may drive MISO simultaneously, causing bus contention, corrupted data and potentially excessive current.

**Q12. What happens if CPOL or CPHA is incorrect?**

Data may be sampled on the wrong clock edge, resulting in corrupted or shifted data.

**Q13. Why are dummy bytes required in SPI?**

The master must generate clock cycles to receive data. It often transmits dummy bytes such as `0x00` or `0xFF` while reading from the slave.

**Q14. Can SPI operate in half-duplex mode?**

Yes. Some devices use a shared bidirectional data line, often called 3-wire SPI.

**Q15. What is SPI daisy chaining?**

Multiple compatible slaves are connected in series using a common clock and chip select.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 125" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="5" y="22" width="70" height="38" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="40" y="45" text-anchor="middle" font-size="11" fill="currentColor">Master</text><rect x="91" y="22" width="70" height="38" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="126" y="45" text-anchor="middle" font-size="11" fill="currentColor">Slave 1</text><rect x="177" y="22" width="70" height="38" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="212" y="45" text-anchor="middle" font-size="11" fill="currentColor">Slave 2</text><rect x="263" y="22" width="70" height="38" rx="5" stroke="#64748b" fill="#64748b" fill-opacity=".10"/><text x="298" y="45" text-anchor="middle" font-size="11" fill="currentColor">Slave 3</text><path d="M75 41 H91 l-5 -4 m5 4 l-5 4" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M161 41 H177 l-5 -4 m5 4 l-5 4" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M247 41 H263 l-5 -4 m5 4 l-5 4" fill="none" stroke="#168b64" stroke-width="1.6" /><path d="M333 41 H338 V78 H40 V60 l-4 5 m4 -5 l4 5" fill="none" stroke="#4385d9" stroke-width="1.6" /><text x="178" y="73" text-anchor="middle" font-size="10" fill="#4385d9">Return data to master</text><path d="M20 60 V97 H298 V60 M126 60 V97 M212 60 V97" fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="4 2"/><text x="170" y="114" text-anchor="middle" font-size="10" fill="currentColor">Shared SCLK and CS (schematic)</text></svg></div>

Data passes through each slave's shift register. The devices must explicitly support daisy chaining.

**Q16. What is SPI bus contention?**

When multiple devices drive the same signal line to conflicting logic levels.

**Q17. What is the role of a clock prescaler?**

It divides the peripheral input clock to generate the required SPI clock.

**f_SPI = f_Peripheral / Prescaler**

For example, 80 MHz peripheral clock with a prescaler of 8 generates a 10 MHz SPI clock.

**Q18. How much time is required to transfer 8 bits at 10 MHz?**

**T = 8 / (10 × 10⁶) = 0.8 µs**

This excludes chip-select delays and other transaction overhead.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div data-spi-calc><strong>SPI transfer time calculator</strong><div style="margin:8px 0"><label>SPI clock frequency (MHz): <input data-spi-freq type="range" min="1" max="100" step="1" value="10"/> <output data-spi-freq-output>10</output> MHz</label></div><div style="margin:8px 0"><label>Data size (bytes): <input data-spi-bytes type="number" min="0" step="1" value="256" style="width:100px"/></label></div><div style="display:flex;gap:20px;flex-wrap:wrap"><div>Ideal transfer time<br/><strong data-spi-time>204.8 µs</strong></div><div>Single-direction throughput<br/><strong data-spi-rate>1.25 MB/s</strong></div></div><small>Standard SPI, one bit per clock per direction, excluding overhead.</small></div></div>

**Q19. Does SPI have start and stop bits?**

No. Transaction framing is normally controlled through CS and the generated clock cycles.

**Q20. Can multiple masters use SPI?**

It is possible with additional coordination, but standard SPI does not provide built-in multi-master arbitration.

## 13. Advanced interview questions

**Q21. What is SPI receive overrun?**

New incoming data arrives before the previous data has been read, potentially causing data loss.

**Q22. What is SPI transmit underrun?**

The transmitter does not have new data available when required, particularly when operating as a slave.

**Q23. How do you improve SPI performance?**

Use DMA, FIFOs, higher supported clock frequencies, burst transfers, hardware chip select and QSPI/OSPI where applicable.

**Q24. What are setup time and hold time?**

- **Setup time:** Minimum duration for which data must be stable before the sampling edge.
- **Hold time:** Minimum duration for which data must remain stable after the sampling edge.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 155" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img"><rect x="125" y="18" width="55" height="110" fill="#4385d9" opacity=".12"/><rect x="180" y="18" width="55" height="110" fill="#168b64" opacity=".12"/><text x="152" y="12" text-anchor="middle" font-size="10" fill="#4385d9">Setup time</text><text x="207" y="12" text-anchor="middle" font-size="10" fill="#168b64">Hold time</text><text x="27" y="52" text-anchor="middle" font-size="11" fill="currentColor">Clock</text><path d="M52 66 H180 V33 H327" fill="none" stroke="currentColor" stroke-width="1.6" /><text x="27" y="104" text-anchor="middle" font-size="11" fill="currentColor">Data</text><path d="M52 88 H99 L125 122 H235 L261 88 H327 M52 122 H99 L125 88 H235 L261 122 H327" fill="none" stroke="#4385d9" stroke-width="1.6" /><text x="180" y="109" text-anchor="middle" font-size="10" fill="currentColor">Stable data</text><path d="M180 18 V139" fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="4 3"/><text x="180" y="150" text-anchor="middle" font-size="10" fill="currentColor">Sampling edge</text></svg></div>

**Q25. What is the difference between hardware CS and software CS?**

Hardware CS is controlled automatically by the SPI controller. Software CS is controlled manually using a GPIO or driver logic.

**Q26. Can SPI support 16-bit or 32-bit transfers?**

Yes, depending on the controller and peripheral-supported word sizes. SPI is not restricted to 8-bit data.

**Q27. Why is SPI unsuitable for long-distance communication?**

High-frequency single-ended signals are susceptible to noise, capacitance, reflections and clock-to-data timing differences.

**Q28. What are common SPI signal integrity issues?**

Ringing, overshoot, undershoot, crosstalk, impedance mismatch and excessive capacitive loading.

**Q29. What cache-related issues can occur with SPI DMA?**

On non-coherent systems, DMA may read stale TX data or the CPU may read stale RX data. Proper DMA mapping and cache synchronization are required.

**Q30. Does DMA completion mean the SPI transaction is complete?**

Not necessarily. DMA may have finished filling the TX FIFO while the SPI controller is still shifting data. Check the controller's end-of-transfer or busy status before deasserting CS.

## 14. How to debug SPI communication failure?

| Problem | Possible cause |
|---|---|
| No SCLK | Clock disabled or incorrect configuration |
| No MOSI data | TX register, pin multiplexing or DMA issue |
| MISO always `0xFF` | Floating/pulled-high MISO or unselected slave |
| MISO always `0x00` | Slave not responding or line held LOW |
| Incorrect data | Wrong CPOL, CPHA or bit order |
| First bit corrupted | CS setup time or timing mismatch |
| Failure at high speed | Signal integrity or timing violation |
| Intermittent corruption | Bus contention, overrun or electrical noise |
| DMA data corruption | Buffer lifetime, cache or DMA configuration |
| Slave not responding | Incorrect command, CS, reset or power supply |

**Debugging tools:** Oscilloscope, logic analyzer, JTAG, register dump and software logs.

## 15. SPI register read example

Suppose a sensor has register `0x20`, and bit 7 of its command indicates a read operation.

```c
uint8_t spi_read_register(uint8_t reg)
{
    uint8_t data;

    CS_LOW();

    // Send register address with read bit
    spi_transfer(reg | 0x80);

    // Generate clock cycles to receive data
    data = spi_transfer(0xFF);

    CS_HIGH();

    return data;
}
```

Actual read/write command formats depend on the peripheral datasheet.

## 16. SPI architecture in Linux kernel

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;flex-direction:column;align-items:center;gap:4px"><div style="border:1px solid #94a3b8;border-radius:6px;padding:8px;width:90%;text-align:center"><strong>Userspace Application</strong><br/><small>read(), write(), ioctl()</small></div><span>↕</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:8px;width:90%;text-align:center"><strong>SPI Protocol Driver / spidev</strong><br/><small>Device-specific communication</small></div><span>↕</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:8px;width:90%;text-align:center"><strong>Linux SPI Core</strong><br/><small>drivers/spi/spi.c</small></div><span>↕</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:8px;width:90%;text-align:center"><strong>SPI Controller Driver</strong><br/><small>Configures clock, FIFO, IRQ and DMA</small></div><span>↕</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:8px;width:90%;text-align:center"><strong>SPI Hardware Controller</strong><br/><small>MOSI, MISO, SCLK, CS</small></div><span>↕</span><div style="border:1px solid #94a3b8;border-radius:6px;padding:8px;width:90%;text-align:center"><strong>SPI Peripheral</strong><br/><small>Sensor, Flash, ADC, Display</small></div></div></div>

Important Linux SPI structures and APIs:

| Structure / API | Purpose |
|---|---|
| `struct spi_device` | Represents an SPI peripheral |
| `struct spi_controller` | Represents the SPI controller |
| `struct spi_driver` | Peripheral driver |
| `struct spi_transfer` | Individual data transfer |
| `struct spi_message` | Collection of SPI transfers |
| `spi_sync()` | Synchronous communication |
| `spi_async()` | Asynchronous communication |
| `spi_write()` | Write data |
| `spi_read()` | Read data |
| `spi_write_then_read()` | Write followed by read |
| `spi_setup()` | Configure SPI device |

#### Linux SPI Device Tree example

```dts
&spi0 {
    status = "okay";

    flash@0 {
        compatible = "jedec,spi-nor";
        reg = <0>;
        spi-max-frequency = <10000000>;
    };
};
```

`reg` represents the chip-select index, and `spi-max-frequency` defines the maximum allowed clock frequency for that peripheral.

#### Linux SPI driver read example

```c
static int sensor_read(struct spi_device *spi,
                       u8 reg, u8 *value)
{
    u8 cmd = reg | 0x80;

    return spi_write_then_read(spi,
                               &cmd, 1,
                               value, 1);
}
```

The SPI core coordinates the write and read transfers with the controller driver.

## 17. Advantages and disadvantages of SPI

| Advantages | Disadvantages |
|---|---|
| High-speed communication | Requires more signal lines |
| Full-duplex operation | No built-in acknowledgement |
| Simple hardware | No built-in error detection |
| Low protocol overhead | No standard device addressing |
| DMA-friendly | Separate CS for each independent slave |
| Flexible data size | No built-in multi-master arbitration |

## 18. SPI interview answer in 30 seconds

**SPI is a synchronous, full-duplex serial communication protocol that uses MOSI, MISO, SCLK and CS signals. The master generates the clock and selects the slave using chip select. Both master and slave exchange data simultaneously through shift registers. SPI supports four modes based on CPOL and CPHA. Multiple slaves can share the same communication lines with independent chip-select signals. SPI is widely used for high-speed communication with flash memory, sensors, ADCs and displays, and supports polling, interrupt and DMA-based transfers.**

<script>
(function () {
  document.querySelectorAll('[data-spi-live]').forEach(function(root) {
    if(root.dataset.ready) return; root.dataset.ready='1';
    var a=root.querySelector('[data-spi-mosi]'), b=root.querySelector('[data-spi-miso]'), c=root.querySelector('[data-spi-clock]'), status=root.querySelector('[data-spi-status]'), play=root.querySelector('[data-spi-play]');
    var pos=0, running=true;
    function draw(){var bit=Math.min(7,Math.floor(pos/20));var x=(pos%20)/20*156; a.setAttribute('transform','translate('+x+' 0)');b.setAttribute('transform','translate('+(-x)+' 0)');c.setAttribute('cx',102+(pos%20)/20*148);a.querySelector('text').textContent='10100101'[bit];b.querySelector('text').textContent='00111100'[bit];status.textContent='Bit '+(bit+1)+' of 8 — MOSI: '+ '10100101'[bit]+' | MISO: '+'00111100'[bit];}
    var reduced=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(reduced){running=false;play.textContent='Play';}
    play.addEventListener('click',function(){running=!running;play.textContent=running?'Pause':'Play';});
    root.querySelector('[data-spi-step]').addEventListener('click',function(){running=false;play.textContent='Play';pos=(Math.floor(pos/20)*20+20)%160;draw();});
    root.querySelector('[data-spi-reset]').addEventListener('click',function(){pos=0;draw();});
    draw();setInterval(function(){if(running&&root.isConnected){pos=(pos+1)%160;draw();}},45);
  });
  document.querySelectorAll('[data-spi-timing]').forEach(function(root){
    if(root.dataset.ready)return;root.dataset.ready='1';
    var select=root.querySelector('[data-spi-mode]');
    function draw(){var mode=Number(select.value),p=mode>>1,h=mode&1,idle=p?66:82,active=p?82:66,d='M48 '+idle+' H60',samples='';
      for(var i=0;i<8;i++){d+=' H'+(68+i*32)+' V'+active+' H'+(84+i*32)+' V'+idle;var x=60+i*32+(h?24:8);samples+='<line x1="'+x+'" y1="20" x2="'+x+'" y2="179" stroke="#16a34a" stroke-dasharray="3 4" opacity=".65"/><circle cx="'+x+'" cy="'+(h?idle:active)+'" r="3" fill="#16a34a"/>';}
      root.querySelector('[data-spi-wave]').setAttribute('d',d+' H333');root.querySelector('[data-spi-samples]').innerHTML=samples;
      root.querySelectorAll('[data-spi-bits]').forEach(function(group){Array.from(group.children).forEach(function(el,j){var i=Math.floor(j/2);if(el.tagName.toLowerCase()==='rect'){el.setAttribute('x',60+i*32+(h?8:0));el.setAttribute('width',h&&i===7?24:32);}else{el.setAttribute('x',76+i*32+(h?5:0));}});});
      root.querySelector('[data-spi-mode-status]').textContent='CPOL = '+p+' (Idle '+(p?'HIGH':'LOW')+'), CPHA = '+h+' ('+(h?'Second':'First')+' edge). Sampling occurs on the '+(p===h?'rising':'falling')+' clock edge.';
    }select.addEventListener('change',draw);draw();
  });
  document.querySelectorAll('[data-spi-calc]').forEach(function(root){if(root.dataset.ready)return;root.dataset.ready='1';var f=root.querySelector('[data-spi-freq]'),n=root.querySelector('[data-spi-bytes]');function draw(){var hz=Number(f.value),bytes=Math.max(0,Number(n.value)||0);root.querySelector('[data-spi-freq-output]').textContent=hz;root.querySelector('[data-spi-time]').textContent=(bytes*8/hz).toLocaleString(undefined,{maximumFractionDigits:3})+' µs';root.querySelector('[data-spi-rate]').textContent=hz/8+' MB/s';}f.addEventListener('input',draw);n.addEventListener('input',draw);draw();});
})();
</script>


### all about CAN {M}

# CAN Protocol – Complete Interview Guide

## 1. What is CAN?

**CAN (Controller Area Network)** is a multi-master, message-based serial communication protocol developed by Bosch, primarily for automotive and industrial embedded systems.

It allows multiple microcontrollers (ECUs) to communicate over a common two-wire bus without requiring a central master.

| Parameter | CAN |
|---|---|
| Full form | Controller Area Network |
| Communication | Serial, asynchronous |
| Architecture | Multi-master |
| Communication mode | Half-duplex |
| Signal wires | CAN High (CAN_H), CAN Low (CAN_L) |
| Classical CAN speed | Up to 1 Mbps |
| Classical CAN payload | Up to 8 bytes |
| CAN FD payload | Up to 64 bytes |
| Standard identifier | 11 bits |
| Extended identifier | 29 bits |
| Error detection | CRC, bit monitoring, ACK and others |
| Standard | ISO 11898 |

## 2. Why do we need CAN?

Suppose a car contains multiple ECUs for the engine, braking, airbags, transmission, speedometer and battery management.

Instead of connecting every ECU individually, CAN allows all ECUs to communicate using a shared bus.

- Reduces wiring complexity and cost.
- Provides high noise immunity using differential signaling.
- Supports message prioritization.
- Automatically detects communication errors.
- Supports multiple transmitting and receiving devices.
- Provides fault confinement to prevent faulty nodes from continuously disrupting communication.

CAN is widely used in automobiles, aerospace, robotics, industrial automation, medical equipment and electric vehicles.

## 3. CAN architecture – How multiple devices connect

Unlike SPI and I2C, **CAN does not have dedicated master and slave devices.** Every ECU is a node that can initiate communication when the bus is free.

**CAN bus – Live data flow**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 310" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="40" y="18" width="140" height="84" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="110" y="40" text-anchor="middle" font-size="13" fill="currentColor">Engine ECU</text><text x="110" y="59" text-anchor="middle" font-size="11" fill="currentColor">CAN controller</text><text x="110" y="84" text-anchor="middle" font-size="11" fill="currentColor">Transceiver</text><path d="M104 102V164" stroke="#e26c26" stroke-width="3" fill="none"/><path d="M116 102V214" stroke="#3684cd" stroke-width="3" fill="none"/><rect x="207" y="18" width="140" height="84" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="277" y="40" text-anchor="middle" font-size="13" fill="currentColor">Brake ECU</text><text x="277" y="59" text-anchor="middle" font-size="11" fill="currentColor">CAN controller</text><text x="277" y="84" text-anchor="middle" font-size="11" fill="currentColor">Transceiver</text><path d="M271 102V164" stroke="#e26c26" stroke-width="3" fill="none"/><path d="M283 102V214" stroke="#3684cd" stroke-width="3" fill="none"/><rect x="374" y="18" width="140" height="84" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="444" y="40" text-anchor="middle" font-size="13" fill="currentColor">Airbag ECU</text><text x="444" y="59" text-anchor="middle" font-size="11" fill="currentColor">CAN controller</text><text x="444" y="84" text-anchor="middle" font-size="11" fill="currentColor">Transceiver</text><path d="M438 102V164" stroke="#e26c26" stroke-width="3" fill="none"/><path d="M450 102V214" stroke="#3684cd" stroke-width="3" fill="none"/><rect x="541" y="18" width="140" height="84" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="611" y="40" text-anchor="middle" font-size="13" fill="currentColor">Dashboard</text><text x="611" y="59" text-anchor="middle" font-size="11" fill="currentColor">CAN controller</text><text x="611" y="84" text-anchor="middle" font-size="11" fill="currentColor">Transceiver</text><path d="M605 102V164" stroke="#e26c26" stroke-width="3" fill="none"/><path d="M617 102V214" stroke="#3684cd" stroke-width="3" fill="none"/><path d="M24 164H696" stroke="#e26c26" stroke-width="3" fill="none"/><path d="M24 214H696" stroke="#3684cd" stroke-width="3" fill="none"/><path d="M24 164V174l-6 4 12 6 -12 6 12 6 -6 6V214" stroke="currentColor" stroke-width="2" fill="none"/><text x="24" y="235" text-anchor="middle" font-size="11" fill="currentColor">120 Ω</text><path d="M696 164V174l-6 4 12 6 -12 6 12 6 -6 6V214" stroke="currentColor" stroke-width="2" fill="none"/><text x="696" y="235" text-anchor="middle" font-size="11" fill="currentColor">120 Ω</text><text x="360" y="154" text-anchor="middle" font-size="12" fill="#e26c26">CAN_H</text><text x="360" y="235" text-anchor="middle" font-size="12" fill="#3684cd">CAN_L</text><circle r="6" fill="#16a34a"><animateMotion dur="3.5s" repeatCount="indefinite" path="M271 102V164H104V102"/></circle><circle r="6" fill="#16a34a"><animateMotion dur="3.5s" repeatCount="indefinite" path="M283 102V214H116V102"/></circle><circle r="6" fill="#16a34a"><animateMotion dur="3.5s" repeatCount="indefinite" path="M271 102V164H438V102"/></circle><circle r="6" fill="#16a34a"><animateMotion dur="3.5s" repeatCount="indefinite" path="M283 102V214H450V102"/></circle><circle r="6" fill="#16a34a"><animateMotion dur="3.5s" repeatCount="indefinite" path="M271 102V164H605V102"/></circle><circle r="6" fill="#16a34a"><animateMotion dur="3.5s" repeatCount="indefinite" path="M283 102V214H617V102"/></circle><rect x="136" y="257" width="448" height="34" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="360" y="278" text-anchor="middle" font-size="13" fill="currentColor">Brake ECU broadcasts ID: 0x080 | Data: 01 00</text></svg></div>

*Animated logical data flow • Both wires carry a differential signal • All nodes observe the same frame*

All nodes are connected in parallel to the same CAN_H and CAN_L lines. High-speed CAN typically uses a 120 Ω termination resistor at each physical end of the bus.

Every node contains:

- Microcontroller – Runs application software.
- CAN controller – Handles framing, arbitration, CRC and errors.
- CAN transceiver – Converts digital TX/RX signals into differential bus signals.

## 4. How does CAN work internally?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 290" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="45" y="4" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="21" text-anchor="middle" font-size="13" fill="currentColor">Application software</text><text x="170" y="36" text-anchor="middle" font-size="10" fill="currentColor">Send speed = 60 km/h</text><path d="M170 47v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="62" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="79" text-anchor="middle" font-size="13" fill="currentColor">CAN controller</text><text x="170" y="94" text-anchor="middle" font-size="10" fill="currentColor">ID + DLC + Data + CRC</text><path d="M170 105v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="120" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="137" text-anchor="middle" font-size="13" fill="currentColor">CAN transceiver</text><text x="170" y="152" text-anchor="middle" font-size="10" fill="currentColor">Digital to differential signals</text><path d="M170 163v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="178" width="250" height="43" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="195" text-anchor="middle" font-size="13" fill="currentColor">CAN bus</text><text x="170" y="210" text-anchor="middle" font-size="10" fill="currentColor">CAN_H and CAN_L</text><path d="M170 221v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="236" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="253" text-anchor="middle" font-size="13" fill="currentColor">Receiving ECU</text><text x="170" y="268" text-anchor="middle" font-size="10" fill="currentColor">Validate, filter and process</text></svg></div>

1. Application writes the message into the CAN controller's TX buffer.
2. CAN controller waits until the bus is available.
3. If multiple nodes transmit, arbitration determines the winner.
4. The controller generates the CAN frame.
5. The transceiver transmits differential electrical signals.
6. All connected nodes receive the frame.
7. Receiving controllers validate the frame and acknowledge it.
8. Acceptance filters determine whether the message is delivered to the application.
9. The receiving MCU processes the message, typically using an interrupt or polling.

## 5. CAN_H and CAN_L – Differential signaling

CAN uses the voltage difference between two wires instead of relying on a single signal wire.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 205" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><path d="M43 144H320" stroke="#94a3b8" stroke-width="0.5" fill="none"/><text x="23" y="148" text-anchor="middle" font-size="10" fill="currentColor">1.5V</text><path d="M43 114H320" stroke="#94a3b8" stroke-width="0.5" fill="none"/><text x="23" y="118" text-anchor="middle" font-size="10" fill="currentColor">2.0V</text><path d="M43 84H320" stroke="#94a3b8" stroke-width="0.5" fill="none"/><text x="23" y="88" text-anchor="middle" font-size="10" fill="currentColor">2.5V</text><path d="M43 54H320" stroke="#94a3b8" stroke-width="0.5" fill="none"/><text x="23" y="58" text-anchor="middle" font-size="10" fill="currentColor">3.0V</text><path d="M43 24H320" stroke="#94a3b8" stroke-width="0.5" fill="none"/><text x="23" y="28" text-anchor="middle" font-size="10" fill="currentColor">3.5V</text><path d="M43 84H110V24H180V84H250V24H320" stroke="#e67e22" stroke-width="2.8" fill="none"/><path d="M43 84H110V144H180V84H250V144H320" stroke="#3984df" stroke-width="2.8" fill="none"/><text x="76" y="170" text-anchor="middle" font-size="13" fill="currentColor">1</text><text x="76" y="184" text-anchor="middle" font-size="9" fill="currentColor">Recessive</text><text x="146" y="170" text-anchor="middle" font-size="13" fill="currentColor">0</text><text x="146" y="184" text-anchor="middle" font-size="9" fill="currentColor">Dominant</text><text x="216" y="170" text-anchor="middle" font-size="13" fill="currentColor">1</text><text x="216" y="184" text-anchor="middle" font-size="9" fill="currentColor">Recessive</text><text x="286" y="170" text-anchor="middle" font-size="13" fill="currentColor">0</text><text x="286" y="184" text-anchor="middle" font-size="9" fill="currentColor">Dominant</text><text x="90" y="201" text-anchor="middle" font-size="10" fill="#e67e22">CAN_H (orange)</text><text x="245" y="201" text-anchor="middle" font-size="10" fill="#3984df">CAN_L (blue)</text></svg></div>

Typical high-speed CAN voltage levels:

| Signal | Dominant (0) | Recessive (1) |
|---|---:|---:|
| CAN_H | 3.5 V | 2.5 V |
| CAN_L | 1.5 V | 2.5 V |
| Differential voltage | 2 V | 0 V |

**Dominant bit 0 always overrides recessive bit 1.** This property is used for arbitration and acknowledgment.

If electrical noise affects both wires similarly, the differential voltage remains largely unchanged, improving noise immunity.

## 6. CAN arbitration – Most important interview question

**What happens when multiple ECUs transmit simultaneously?**

CAN uses non-destructive bitwise arbitration, also referred to as CSMA/CR (Carrier Sense Multiple Access with Collision Resolution).

The message with the lower numerical CAN ID wins when comparing identifiers of the same format.

Example:

| ECU | CAN ID | Priority |
|---|---|---|
| Brake | 0x080 | Highest |
| Engine | 0x100 | Medium |
| Dashboard | 0x300 | Lowest |

<div data-can-arb style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><strong>Interactive CAN arbitration simulator</strong><div style="display:flex;gap:12px;flex-wrap:wrap;margin:10px 0"><label>ECU A ID (hex) <input data-a value="100" size="5" maxlength="3"></label><label>ECU B ID (hex) <input data-b value="080" size="5" maxlength="3"></label></div><pre data-bits style="overflow:auto">ECU A   00100000000
ECU B   00010000000
BUS     ···········</pre><button type="button" data-reset>Reset</button> <button type="button" data-next>Next bit</button> <input type="range" data-step min="0" max="11" value="0" aria-label="Arbitration bit"><p data-status>Both nodes are participating in arbitration. Click Next bit to continue.</p></div>

The losing node becomes a receiver immediately. The winning node continues transmission without restarting its frame.

This makes CAN arbitration **non-destructive**, unlike collision-based communication where messages may need to be transmitted again.

## 7. CAN frame format

**Classical CAN standard data frame**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 112" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="3" y="23" width="26" height="48" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="17" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">SOF</text><text x="17" y="58" text-anchor="middle" font-size="10" fill="currentColor">1</text><rect x="31" y="23" width="68" height="48" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="66" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">Arbitration</text><text x="66" y="58" text-anchor="middle" font-size="10" fill="currentColor">12</text><rect x="101" y="23" width="41" height="48" rx="6" fill="#7c3aed" fill-opacity=".12" stroke="#7c3aed"/><text x="122.5" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">Control</text><text x="122.5" y="58" text-anchor="middle" font-size="10" fill="currentColor">6</text><rect x="144" y="23" width="74" height="48" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="182" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">Data</text><text x="182" y="58" text-anchor="middle" font-size="10" fill="currentColor">0–64</text><rect x="220" y="23" width="46" height="48" rx="6" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="244" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">CRC</text><text x="244" y="58" text-anchor="middle" font-size="10" fill="currentColor">16</text><rect x="268" y="23" width="38" height="48" rx="6" fill="#db2777" fill-opacity=".12" stroke="#db2777"/><text x="288" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">ACK</text><text x="288" y="58" text-anchor="middle" font-size="10" fill="currentColor">2</text><rect x="308" y="23" width="37" height="48" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="327.5" y="43" text-anchor="middle" font-size="8.8" fill="currentColor">EOF</text><text x="327.5" y="58" text-anchor="middle" font-size="10" fill="currentColor">7</text><text x="175" y="103" text-anchor="middle" font-size="10" fill="currentColor">44–108 bits, excluding stuff bits and intermission</text></svg></div>

*Field widths are illustrative, not drawn to bit scale.*

| Field | Purpose |
|---|---|
| SOF | Start of frame and synchronization |
| Identifier | Message identification and priority |
| RTR | Data frame or remote frame |
| IDE | Standard or extended identifier |
| DLC | Data Length Code |
| Data | Actual payload, 0–8 bytes |
| CRC | Detects data corruption |
| ACK | Receiver acknowledgment |
| EOF | End of frame, 7 recessive bits |

Standard CAN uses an 11-bit identifier; extended CAN uses a 29-bit identifier.

## 8. Types of CAN frames

| Frame | Purpose |
|---|---|
| Data frame | Transmits actual data |
| Remote frame | Requests data with a particular ID |
| Error frame | Signals a communication error |
| Overload frame | Introduces additional delay between frames |

CAN FD does not support remote frames.

## 9. How does CAN acknowledgment work?

**CAN acknowledgment – Animated sequence**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 180" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="10" y="14" width="110" height="42" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><rect x="220" y="14" width="110" height="42" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="65" y="39" text-anchor="middle" font-size="12" fill="currentColor">Transmitter</text><text x="275" y="39" text-anchor="middle" font-size="12" fill="currentColor">Receiver</text><path d="M65 56V155M275 56V155" stroke="#94a3b8" stroke-width="1" fill="none"/><path d="M65 82H275l-7 -5m7 5 -7 5" stroke="#2563eb" stroke-width="2" fill="none"/><text x="170" y="73" text-anchor="middle" font-size="11" fill="currentColor">CAN frame + CRC</text><path d="M275 130H65l7 -5m-7 5 7 5" stroke="#16a34a" stroke-width="2" fill="none"/><text x="170" y="119" text-anchor="middle" font-size="11" fill="currentColor">Dominant ACK (0)</text><circle r="7" fill="#2563eb"><animateMotion path="M65 82H275" dur="4s" keyPoints="0;1;1" keyTimes="0;.45;1" calcMode="linear" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.45;.5;1" dur="4s" repeatCount="indefinite"/></circle><circle r="7" fill="#16a34a"><animateMotion path="M275 130H65" dur="4s" keyPoints="0;0;1;1" keyTimes="0;.5;.9;1" calcMode="linear" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.49;.5;.9;1" dur="4s" repeatCount="indefinite"/></circle><text x="170" y="170" text-anchor="middle" font-size="10" fill="currentColor">Logical sequence on a shared CAN bus</text></svg></div>

- Transmitter sends a recessive 1 during the ACK slot.
- Any participating receiver that correctly receives the frame drives a dominant 0.
- Transmitter detects the dominant 0 as an acknowledgment.
- If no acknowledgment is received, an ACK error occurs, normally triggering retransmission.

**Important:** ACK confirms that at least one other node received the frame correctly. It does not guarantee that the intended application processed the message.

## 10. What is bit stuffing?

CAN automatically inserts a complementary bit after five consecutive bits of the same value in the bit-stuffed portion of a Classical CAN frame.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 108" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><text x="170" y="12" text-anchor="middle" font-size="11" fill="currentColor">Original data</text><rect x="20" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="34" y="36" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="53" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="67" y="36" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="86" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="100" y="36" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="119" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="133" y="36" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="152" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="166" y="36" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="185" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="199" y="36" text-anchor="middle" font-size="12" fill="currentColor">1</text><rect x="218" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="232" y="36" text-anchor="middle" font-size="12" fill="currentColor">1</text><rect x="251" y="19" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="265" y="36" text-anchor="middle" font-size="12" fill="currentColor">1</text><text x="170" y="57" text-anchor="middle" font-size="11" fill="currentColor">↓ Transmitted data</text><rect x="20" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="34" y="81" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="53" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="67" y="81" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="86" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="100" y="81" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="119" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="133" y="81" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="152" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="166" y="81" text-anchor="middle" font-size="12" fill="currentColor">0</text><rect x="185" y="64" width="29" height="25" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="199" y="81" text-anchor="middle" font-size="12" fill="currentColor">1</text><rect x="218" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="232" y="81" text-anchor="middle" font-size="12" fill="currentColor">1</text><rect x="251" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="265" y="81" text-anchor="middle" font-size="12" fill="currentColor">1</text><rect x="284" y="64" width="29" height="25" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="298" y="81" text-anchor="middle" font-size="12" fill="currentColor">1</text><text x="170" y="104" text-anchor="middle" font-size="10" fill="currentColor">Green cell: automatically inserted stuff bit</text></svg></div>

The receiver automatically removes the inserted bit.

Purpose:

- Maintains transmitter and receiver synchronization.
- Ensures sufficient signal transitions.
- Helps detect communication errors.

## 11. CAN error detection mechanisms

CAN provides five major error detection mechanisms.

| Error | Reason |
|---|---|
| Bit error | Transmitted and monitored bits differ outside permitted exceptions |
| Stuff error | Bit stuffing rule is violated |
| CRC error | Calculated CRC does not match received CRC |
| Form error | Fixed-format frame field is invalid |
| ACK error | No dominant acknowledgment received |

When an error occurs, CAN can invalidate the corrupted frame and automatically retransmit it, depending on the controller state and configuration.

## 12. CAN error states – TEC and REC

Every CAN controller maintains two error counters:

- **TEC:** Transmit Error Counter.
- **REC:** Receive Error Counter.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 230" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="65" y="5" width="210" height="50" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="25" text-anchor="middle" font-size="13" fill="#16a34a">Error Active</text><text x="170" y="42" text-anchor="middle" font-size="11" fill="currentColor">TEC and REC ≤ 127</text><path d="M145 55V87l-5 -5m5 5 5 -5" stroke="currentColor" stroke-width="2" fill="none"/><text x="97" y="73" text-anchor="middle" font-size="9" fill="currentColor">Either ≥128</text><path d="M195 88V56l-5 5m5 -5 5 5" stroke="#16a34a" stroke-width="2" fill="none"/><text x="246" y="73" text-anchor="middle" font-size="9" fill="currentColor">Both ≤127</text><rect x="65" y="88" width="210" height="50" rx="6" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="108" text-anchor="middle" font-size="13" fill="#d97706">Error Passive</text><text x="170" y="125" text-anchor="middle" font-size="11" fill="currentColor">TEC or REC ≥128, TEC ≤255</text><path d="M170 138V176l-5 -5m5 5 5 -5" stroke="currentColor" stroke-width="2" fill="none"/><text x="218" y="159" text-anchor="middle" font-size="10" fill="currentColor">TEC ≥256</text><rect x="65" y="177" width="210" height="48" rx="6" fill="#dc2626" fill-opacity=".12" stroke="#dc2626"/><text x="170" y="197" text-anchor="middle" font-size="13" fill="#dc2626">Bus Off</text><text x="170" y="213" text-anchor="middle" font-size="11" fill="currentColor">Node stops bus participation</text></svg></div>

| State | Behavior |
|---|---|
| Error Active | Normal communication; active error flags |
| Error Passive | Communication continues with restricted error signaling |
| Bus Off | Faulty node stops participating on the bus |

Bus-off recovery requires the prescribed bus-idle observation sequence of 128 occurrences of 11 consecutive recessive bits, along with any controller-specific recovery configuration.

## 13. Why are two 120 Ω termination resistors required?

Termination resistors match the characteristic impedance of the CAN cable and reduce signal reflections.

They are placed at the two physical ends of a high-speed CAN bus, not at every ECU.

Effective parallel resistance:

**R = (120 × 120) / (120 + 120) = 60 Ω**

**Debugging tip:** With the network powered off, measuring resistance between CAN_H and CAN_L should typically give approximately 60 Ω for a correctly terminated conventional high-speed CAN network.

| Measured resistance | Possible condition |
|---|---|
| 60 Ω | Correct termination |
| 120 Ω | One termination missing |
| 40 Ω | Three 120 Ω terminations |
| Nearly 0 Ω | Short circuit |
| Very high resistance | Missing terminations or disconnected bus |

## 14. CAN speed vs cable length

Typical high-speed CAN design guidelines:

**Approximate maximum bus length**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 145" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><text x="43" y="20" text-anchor="middle" font-size="11" fill="currentColor">1 Mbps</text><rect x="87" y="8" width="7.6000000000000005" height="15" rx="3" fill="#3b82f6"/><text x="307" y="20" text-anchor="middle" font-size="11" fill="currentColor">40 m</text><text x="43" y="48" text-anchor="middle" font-size="11" fill="currentColor">500 kbps</text><rect x="87" y="36" width="19" height="15" rx="3" fill="#3b82f6"/><text x="307" y="48" text-anchor="middle" font-size="11" fill="currentColor">100 m</text><text x="43" y="76" text-anchor="middle" font-size="11" fill="currentColor">250 kbps</text><rect x="87" y="64" width="47.5" height="15" rx="3" fill="#3b82f6"/><text x="307" y="76" text-anchor="middle" font-size="11" fill="currentColor">250 m</text><text x="43" y="104" text-anchor="middle" font-size="11" fill="currentColor">125 kbps</text><rect x="87" y="92" width="95" height="15" rx="3" fill="#3b82f6"/><text x="307" y="104" text-anchor="middle" font-size="11" fill="currentColor">500 m</text><text x="43" y="132" text-anchor="middle" font-size="11" fill="currentColor">50 kbps</text><rect x="87" y="120" width="190" height="15" rx="3" fill="#3b82f6"/><text x="307" y="132" text-anchor="middle" font-size="11" fill="currentColor">1000 m</text></svg></div>

Higher speeds require shorter cables because propagation delay affects arbitration and bit sampling. Actual limits depend on transceivers, cable characteristics, topology and bit timing.

## 15. CAN bit timing

Unlike SPI and I2C, CAN does not have a separate clock line.

Every CAN node generates its own clock and synchronizes using bus transitions.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 122" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="10" y="29" width="39" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="30" y="46" text-anchor="middle" font-size="9" fill="currentColor">SYNC</text><text x="30" y="62" text-anchor="middle" font-size="10" fill="currentColor">1 TQ</text><rect x="50" y="29" width="79" height="43" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="90" y="46" text-anchor="middle" font-size="9" fill="currentColor">PROP</text><text x="90" y="62" text-anchor="middle" font-size="10" fill="currentColor">2 TQ</text><rect x="130" y="29" width="119" height="43" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="190" y="46" text-anchor="middle" font-size="9" fill="currentColor">PHASE 1</text><text x="190" y="62" text-anchor="middle" font-size="10" fill="currentColor">3 TQ</text><rect x="250" y="29" width="79" height="43" rx="6" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="290" y="46" text-anchor="middle" font-size="9" fill="currentColor">PHASE 2</text><text x="290" y="62" text-anchor="middle" font-size="10" fill="currentColor">2 TQ</text><path d="M250 15V86" stroke="#dc2626" stroke-width="2" fill="none"/><text x="250" y="11" text-anchor="middle" font-size="10" fill="#dc2626">Sample point</text><path d="M10 87V94H330V87" stroke="currentColor" stroke-width="2" fill="none"/><text x="170" y="109" text-anchor="middle" font-size="11" fill="currentColor">One bit time = 8 TQ (example)</text></svg></div>

| Segment | Purpose |
|---|---|
| Sync Segment | Synchronization |
| Propagation Segment | Compensates for propagation delays |
| Phase Segment 1 | Timing adjustment before sampling |
| Phase Segment 2 | Timing adjustment after sampling |
| SJW | Synchronization Jump Width |
| BRP | Baud Rate Prescaler |
| TQ | Time Quantum |

**Bit Rate = f_CAN / (BRP × N_TQ)**

<div data-can-calc style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><strong>Interactive CAN baud rate calculator</strong><div style="display:flex;gap:12px;flex-wrap:wrap;margin:10px 0"><label>CAN clock (MHz) <input data-clock type="number" min="1" value="16" style="width:80px"></label><label>Effective prescaler <input data-brp type="number" min="1" value="4" style="width:80px"></label></div><label>TSEG1 (PROP + PHASE1) <input data-t1 type="range" min="2" max="16" value="6"> <span data-v1>6</span> TQ</label><div><label>TSEG2 <input data-t2 type="range" min="1" max="8" value="1"> <span data-v2>1</span> TQ</label></div><p data-result><strong>500 kbps | Sample point: 87.5%</strong></p><div data-bar style="display:flex;height:24px;gap:4px"><span style="flex:1;background:#94a3b8"></span><span style="flex:6;background:#2563eb"></span><span style="flex:1;background:#d97706"></span></div><small>Controller-specific timing limits still apply.</small></div>

## 16. Classical CAN vs CAN FD vs CAN XL

| Feature | Classical CAN | CAN FD | CAN XL |
|---|---|---|---|
| Maximum payload | 8 bytes | 64 bytes | 2048 bytes |
| Typical maximum speed | 1 Mbps | 5–8 Mbps data phase | Up to 20 Mbps with suitable hardware |
| Variable bit rate | No | Yes | Yes |
| Remote frame | Yes | No | No |
| Bandwidth | Low | Medium | High |
| Application | Traditional ECUs | Modern vehicles | High-bandwidth networks |

CAN FD uses the nominal bit rate during arbitration and can switch to a faster bit rate during the data phase using BRS (Bit Rate Switch).

## 17. CAN vs UART vs SPI vs I2C

| Feature | UART | SPI | I2C | CAN |
|---|---|---|---|---|
| Signal wires | 2 | 4+ | 2 | 2 |
| Clock line | No | Yes | Yes | No |
| Architecture | Point-to-point | Master/slave | Multi-master capable | Multi-master |
| Duplex | Full | Full | Half | Half |
| Addressing | None | Chip select | Device address | Message ID |
| Arbitration | No | No | Yes | Yes |
| Built-in CRC | No | No | No | Yes |
| Noise immunity | Low | Low | Low | High |
| Long-distance communication | Limited | Limited | Limited | Yes |
| Fault confinement | No | No | No | Yes |

## 18. CAN driver architecture

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 290" width="100%" style="display:block;max-width:760px;margin:auto" role="img"><rect x="45" y="4" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="21" text-anchor="middle" font-size="13" fill="currentColor">Application</text><text x="170" y="36" text-anchor="middle" font-size="10" fill="currentColor">Vehicle control / Sensor data</text><path d="M170 47v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="62" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="79" text-anchor="middle" font-size="13" fill="currentColor">CAN driver / HAL</text><text x="170" y="94" text-anchor="middle" font-size="10" fill="currentColor">Init, transmit, receive, callbacks</text><path d="M170 105v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="120" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="137" text-anchor="middle" font-size="13" fill="currentColor">CAN controller</text><text x="170" y="152" text-anchor="middle" font-size="10" fill="currentColor">TX mailbox, RX FIFO, filters</text><path d="M170 163v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="178" width="250" height="43" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="195" text-anchor="middle" font-size="13" fill="currentColor">CAN transceiver</text><text x="170" y="210" text-anchor="middle" font-size="10" fill="currentColor">TXD / RXD to CAN_H / CAN_L</text><path d="M170 221v10m-4 -4 4 4 4 -4" stroke="currentColor" stroke-width="2" fill="none"/><rect x="45" y="236" width="250" height="43" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="253" text-anchor="middle" font-size="13" fill="currentColor">Physical CAN bus</text><text x="170" y="268" text-anchor="middle" font-size="10" fill="currentColor">Differential communication</text></svg></div>

Typical CAN driver responsibilities include controller initialization, baud rate configuration, acceptance filter configuration, TX mailbox management, RX FIFO handling, interrupts, error handling and bus-off recovery.

## 19. CAN in embedded Linux – SocketCAN

Linux exposes CAN controllers as network interfaces using SocketCAN. Applications communicate using standard socket APIs.

Configure CAN at 500 kbps:

```bash
sudo ip link set can0 down
sudo ip link set can0 type can bitrate 500000
sudo ip link set can0 up
```

Transmit a CAN frame:

```bash
cansend can0 123#11223344
```

Receive CAN frames:

```bash
candump can0
```

Check CAN controller state and statistics:

```bash
ip -details -statistics link show can0
```

Enable automatic bus-off restart after 100 ms, if supported:

```bash
sudo ip link set can0 down
sudo ip link set can0 type can restart-ms 100
sudo ip link set can0 up
```

#### CAN transmission using C in Linux

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/socket.h>
#include <net/if.h>
#include <linux/can.h>
#include <linux/can/raw.h>

int main(void)
{
    int fd = socket(PF_CAN, SOCK_RAW, CAN_RAW);

    if (fd < 0)
        return 1;

    struct sockaddr_can addr = {0};

    addr.can_family = AF_CAN;
    addr.can_ifindex = if_nametoindex("can0");

    if (!addr.can_ifindex ||
        bind(fd, (struct sockaddr *)&addr,
             sizeof(addr)) < 0) {
        close(fd);
        return 1;
    }

    struct can_frame frame = {0};

    frame.can_id = 0x123;
    frame.can_dlc = 2;
    frame.data[0] = 0xAA;
    frame.data[1] = 0xBB;

    // Transmit CAN frame
    if (write(fd, &frame, sizeof(frame))
        != sizeof(frame)) {
        close(fd);
        return 1;
    }

    close(fd);
    return 0;
}
```

## 20. Most frequently asked CAN interview questions

| Interview question | Short answer |
|---|---|
| Is CAN synchronous or asynchronous? | Asynchronous, with bit synchronization. |
| Is CAN full-duplex? | No, half-duplex. |
| Who is the master in CAN? | There is no dedicated master. |
| How are slaves selected? | CAN uses message IDs and acceptance filters, not slave selection. |
| Which CAN ID has the highest priority? | 0x000. |
| What happens if two ECUs transmit simultaneously? | Non-destructive bitwise arbitration. |
| Why does the lower ID win? | Dominant 0 overrides recessive 1. |
| Is arbitration loss an error? | No. |
| Can a high-priority message interrupt an ongoing frame? | No, it waits for the next arbitration opportunity. |
| What is the maximum standard CAN ID? | 0x7FF. |
| What is the maximum extended CAN ID? | 0x1FFFFFFF. |
| How many standard identifiers exist? | 2048 possible identifiers, though higher-layer protocols may reserve some. |
| Maximum Classical CAN payload? | 8 bytes. |
| Maximum CAN FD payload? | 64 bytes. |
| Why is CAN differential? | To improve noise immunity. |
| Why are twisted-pair wires used? | To reduce electromagnetic interference. |
| Why is CAN terminated? | To reduce signal reflections. |
| What is CAN bus idle state? | Recessive. |
| How does CAN detect corrupted data? | CRC and other error detection mechanisms. |
| Classical CAN CRC size? | 15-bit CRC sequence. |
| CAN FD CRC size? | 17 or 21 bits, depending on payload length. |
| What is DLC? | Data Length Code. |
| What is RTR? | Remote Transmission Request. |
| What is IDE? | Identifier Extension bit. |
| What is ACK? | Acknowledgment. |
| What is BRS? | Bit Rate Switch in CAN FD. |
| What is ESI? | Error State Indicator in CAN FD. |
| What is a CAN mailbox? | Hardware storage for transmitting or receiving messages. |
| What is an acceptance filter? | Hardware filtering of incoming CAN identifiers. |
| What happens when no receiver is connected? | ACK errors and normally repeated transmission attempts. |
| What happens if the TX mailbox is full? | Driver must wait, queue or reject the transmission request. |
| Can a CAN receiver acknowledge a filtered-out message? | Yes, if the frame was received correctly. |
| Does CAN provide encryption? | No, not natively. |
| Does CAN define application-level byte order? | No, it is defined by the application or higher-layer protocol. |
| Does CAN guarantee real-time communication? | Priority-based access supports bounded latency when the network is properly designed. |
| How many nodes can connect? | Depends on electrical loading, transceivers and bus timing. |

## 21. Advanced CAN interview questions

**What happens if two ECUs transmit the same ID?**

If their complete transmitted bitstreams are identical, both can transmit simultaneously. If their data differs after arbitration, bit errors can occur. Normally, a network is designed to avoid conflicting producers for the same message ID.

**What is CAN bus starvation?**

Continuous high-priority traffic can delay lower-priority messages indefinitely.

**What is a DBC file?**

A CAN database file that describes message IDs, signals, bit positions, scaling factors, offsets, units and other decoding information.

**What is CAN bus load?**

The percentage of available bus transmission time occupied by CAN traffic.

**Bus Load = (Occupied bus time / Total observation time) × 100**

**What is CANopen?**

A higher-layer CAN protocol commonly used in industrial automation.

**What is SAE J1939?**

A higher-layer protocol commonly used in trucks, buses and heavy vehicles, primarily using 29-bit identifiers.

**What is ISO-TP?**

ISO 15765-2 transport protocol, which enables transmission of messages larger than a single CAN frame.

**What is UDS?**

Unified Diagnostic Services (ISO 14229), used for ECU diagnostics, fault-code reading, configuration and firmware programming. UDS can run over ISO-TP on CAN.

**What is the difference between a CAN controller and a CAN transceiver?**

The controller implements the CAN protocol. The transceiver implements the physical electrical interface.

## 22. How to debug CAN communication issues

| Problem | What to check |
|---|---|
| No communication | Power, wiring, bitrate and transceiver enable pin |
| ACK errors | Other nodes, bitrate mismatch, silent mode |
| Frequent CRC errors | Electrical noise, timing and wiring |
| Bus-off | TEC, short circuits, termination and bit timing |
| Missing messages | Acceptance filters and RX FIFO overflow |
| Corrupted signals | DBC definition, byte order and scaling |
| Communication works at low speed only | Cable length, termination, propagation delay |
| High CPU usage | Interrupt frequency and hardware filters |
| Delayed messages | Bus load and message priorities |
| Intermittent failures | Loose connectors, grounding and EMI |

Common debugging tools include oscilloscopes, CAN analyzers, Vector CANoe, CANalyzer, PCAN-View, SocketCAN and logic analyzers.

## 23. Advantages and disadvantages of CAN

| Advantages | Disadvantages |
|---|---|
| High reliability | Limited Classical CAN bandwidth |
| Noise immunity | Small Classical CAN payload |
| Multi-master communication | Low-priority message starvation |
| Hardware error detection | No native encryption or authentication |
| Automatic retransmission | Speed decreases with bus length |
| Reduced wiring | More complex than UART or SPI |
| Fault confinement | Requires suitable transceivers |

## 24. Quick interview revision

| Topic | Answer |
|---|---|
| Architecture | Multi-master, broadcast |
| Physical interface | CAN_H + CAN_L |
| Arbitration | Lower ID wins |
| Dominant / Recessive | 0 / 1 |
| Standard / Extended ID | 11 bits / 29 bits |
| Classical CAN / CAN FD | 8 bytes / 64 bytes |
| Termination | 120 Ω at each end |
| Error detection | Bit, Stuff, CRC, Form, ACK |
| Error Passive | TEC or REC ≥ 128 |
| Bus Off | TEC ≥ 256 |
| Bit stuffing | After 5 identical bits |
| Linux interface | SocketCAN |

**Best 30-second interview answer:**

CAN is an asynchronous, multi-master, message-based serial communication protocol widely used in automotive and industrial embedded systems. It uses two differential signal wires, CAN_H and CAN_L, for reliable communication. Multiple ECUs share the same bus, and simultaneous transmissions are resolved through non-destructive bitwise arbitration, where the lower CAN identifier has higher priority. CAN provides hardware-based error detection, acknowledgment, automatic retransmission and fault confinement, making it suitable for reliable real-time embedded communication.

<script>
(function(){
document.querySelectorAll('[data-can-arb]').forEach(function(el){
 if(el.dataset.ready)return;el.dataset.ready='1';
 var a=el.querySelector('[data-a]'),b=el.querySelector('[data-b]'),s=el.querySelector('[data-step]'),next=el.querySelector('[data-next]');
 function draw(){
 var av=parseInt(a.value,16),bv=parseInt(b.value,16),step=Number(s.value),out=el.querySelector('[data-status]');
 if(!/^[0-9a-f]{1,3}$/i.test(a.value)||!/^[0-9a-f]{1,3}$/i.test(b.value)||av>2047||bv>2047){out.textContent='Enter valid 11-bit hexadecimal IDs (000–7FF).';el.querySelector('[data-bits]').textContent='';next.disabled=true;return;}
 var aa=av.toString(2).padStart(11,'0').split(''),bb=bv.toString(2).padStart(11,'0').split(''),diff=aa.findIndex(function(v,i){return v!==bb[i];}),decided=diff>=0&&step>diff,win=av<bv?'A':'B';
 var bus=aa.map(function(v,i){return i>=step?'·':diff>=0&&i>diff?(av<bv?v:bb[i]):v==='0'||bb[i]==='0'?'0':'1';});
 el.querySelector('[data-bits]').textContent='ECU A   '+aa.map(function(v,i){return decided&&av>bv&&i>diff?'–':v;}).join(' ')+'\nECU B   '+bb.map(function(v,i){return decided&&bv>av&&i>diff?'–':v;}).join(' ')+'\nBUS     '+bus.join(' ');
 out.textContent=decided?'ECU '+win+' wins — ID 0x'+Math.min(av,bv).toString(16).toUpperCase().padStart(3,'0')+'. Losing node transmitted recessive 1 but detected dominant 0 at identifier bit '+(10-diff)+'. It stops transmitting and retries later.':av===bv&&step===11?'Both identifiers are identical. Identifier arbitration alone cannot select a winner.':'Both nodes are participating in arbitration. Click Next bit to continue.';
 next.disabled=step>=11;
 }
 [a,b].forEach(function(i){i.addEventListener('input',function(){s.value=0;draw();});});s.addEventListener('input',draw);next.addEventListener('click',function(){s.value=Math.min(11,Number(s.value)+1);draw();});el.querySelector('[data-reset]').addEventListener('click',function(){s.value=0;draw();});draw();
});
document.querySelectorAll('[data-can-calc]').forEach(function(el){
 if(el.dataset.ready)return;el.dataset.ready='1';
 var c=el.querySelector('[data-clock]'),b=el.querySelector('[data-brp]'),t1=el.querySelector('[data-t1]'),t2=el.querySelector('[data-t2]');
 function draw(){var x=Number(t1.value),y=Number(t2.value),tq=1+x+y,rate=Number(c.value)*1000/(Number(b.value)*tq),sample=(1+x)*100/tq;
 el.querySelector('[data-v1]').textContent=x;el.querySelector('[data-v2]').textContent=y;
 el.querySelector('[data-result]').textContent=Number(c.value)>0&&Number(b.value)>0?Number(rate.toFixed(2))+' kbps | Sample point: '+sample.toFixed(1)+'% | Total bit time: '+tq+' TQ':'Enter a positive clock frequency and prescaler.';
 var spans=el.querySelector('[data-bar]').children;spans[1].style.flex=x;spans[2].style.flex=y;
 }[c,b,t1,t2].forEach(function(i){i.addEventListener('input',draw);});draw();
});
})();
</script>


### all about Modbus {M}

# Modbus Protocol – Complete Interview Guide

## 1. What is Modbus?

**Modbus is an application-layer communication protocol used to exchange data between industrial electronic devices.** It was developed by Modicon in 1979.

It generally follows a **master-slave (client-server) architecture**, where the master requests data and the addressed slave responds.

Modbus is commonly used in:

- Industrial automation and PLCs
- Temperature and pressure sensors
- Motor controllers
- SCADA systems
- Energy meters
- Industrial IoT
- Embedded systems

## 2. Why Modbus?

| Feature | Benefit |
|---|---|
| Simple protocol | Easy to implement in embedded C |
| Open protocol | No proprietary licensing required for protocol use |
| Multiple slaves | Multiple devices on a shared serial bus |
| Error detection | CRC or LRC in serial Modbus |
| Long-distance communication | Using RS-485 |
| Interoperability | Communication between different manufacturers |
| Ethernet support | Using Modbus TCP |

## 3. Types of Modbus

| Feature | Modbus RTU | Modbus ASCII | Modbus TCP |
|---|---|---|---|
| Interface | RS-485/RS-232 | RS-485/RS-232 | TCP/IP, typically Ethernet |
| Data format | Binary | ASCII characters | Binary |
| Error checking | CRC-16 | LRC | Lower-layer checks |
| Frame separation | Timing gap | Special characters | MBAP length field |
| Efficiency | High | Lower | High |
| Common usage | Industrial devices | Legacy systems | Networked automation |

**Modbus RTU over RS-485** is particularly important for embedded software interviews.

## 4. How does Modbus work?

Suppose a PLC wants to read temperature from a temperature sensor.

1. The master sends a request containing the slave ID, function code and register address.
2. All slaves connected to the bus receive the request.
3. Only the slave with the matching ID processes the request.
4. The addressed slave reads its internal register.
5. The slave sends the response with the requested data.
6. The master validates the response and processes the data.

Slaves on a standard serial Modbus bus cannot initiate communication independently.

## 5. Live Modbus data flow animation

<div data-modbus-animation style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0">
<svg viewBox="0 0 340 285" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Animated Modbus RTU request sent to all three slaves; only slave 2 responds">
<rect x="94" y="8" width="152" height="49" rx="8" fill="#2563eb" fill-opacity=".13" stroke="#3b82f6"/>
<text x="170" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#3b82f6">MASTER / PLC</text>
<text x="170" y="44" text-anchor="middle" font-size="10" fill="currentColor">Modbus RTU client</text>
<path d="M166 57 V109 M174 57 V117 M28 109 H312 M28 117 H312 M52 117 V170 M60 109 V170 M166 117 V170 M174 109 V170 M280 117 V170 M288 109 V170" fill="none" stroke="#8995a5" stroke-width="2"/>
<text x="24" y="99" font-size="10" fill="currentColor">RS-485 A/B bus</text>
<rect x="4" y="170" width="104" height="67" rx="8" fill="#888888" fill-opacity=".07" stroke="#8995a5"/>
<rect x="118" y="170" width="104" height="67" rx="8" fill="#16a34a" fill-opacity=".10" stroke="#16a34a" stroke-width="1.5"/>
<rect x="232" y="170" width="104" height="67" rx="8" fill="#888888" fill-opacity=".07" stroke="#8995a5"/>
<g text-anchor="middle" fill="currentColor" font-size="11">
<text x="56" y="188" font-weight="bold">Slave 1</text><text x="56" y="204">Motor</text><text x="56" y="222" font-size="10" fill="#8995a5">Ignores</text>
<text x="170" y="188" font-weight="bold">Slave 2</text><text x="170" y="204">Temperature</text><text x="170" y="222" font-size="10" fill="#16a34a">25.0°C</text>
<text x="284" y="188" font-weight="bold">Slave 3</text><text x="284" y="204">Energy meter</text><text x="284" y="222" font-size="10" fill="#8995a5">Ignores</text>
</g>
<g>
<circle r="5" fill="#3b82f6"><animateMotion dur="6s" repeatCount="indefinite" path="M170 57 V113 H56 V170" keyPoints="0;0;1;1" keyTimes="0;.08;.40;1" calcMode="linear"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.38;.42;1" dur="6s" repeatCount="indefinite"/></circle>
<circle r="5" fill="#3b82f6"><animateMotion dur="6s" repeatCount="indefinite" path="M170 57 V113 H170 V170" keyPoints="0;0;1;1" keyTimes="0;.08;.40;1" calcMode="linear"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.38;.42;1" dur="6s" repeatCount="indefinite"/></circle>
<circle r="5" fill="#3b82f6"><animateMotion dur="6s" repeatCount="indefinite" path="M170 57 V113 H284 V170" keyPoints="0;0;1;1" keyTimes="0;.08;.40;1" calcMode="linear"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.38;.42;1" dur="6s" repeatCount="indefinite"/></circle>
<circle r="6" fill="#16a34a"><animateMotion dur="6s" repeatCount="indefinite" path="M170 170 V57" keyPoints="0;0;1;1" keyTimes="0;.54;.86;1" calcMode="linear"/><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.53;.54;.86;.89;1" dur="6s" repeatCount="indefinite"/></circle>
</g>
<text x="170" y="258" text-anchor="middle" font-size="10" fill="#3b82f6" font-family="monospace">TX: 02 03 00 00 00 01 84 39</text>
<text x="170" y="275" text-anchor="middle" font-size="10" fill="#16a34a" font-family="monospace">RX: 02 03 02 00 FA 7C 07</text>
</svg>
<div style="display:flex;justify-content:center;gap:20px;font-size:12px;padding:8px"><span style="color:#3b82f6">● Master request</span><span style="color:#16a34a">● Slave response</span></div>
<div style="text-align:center;font-size:12px">Repeating animation · Read holding register 0 from slave 2</div>
</div>

All three slaves receive the request, but only **slave 2** responds. The physical response signal is also visible to the other bus nodes, although they do not process it as a request.

## 6. How are multiple slaves connected?

Modbus RTU typically uses an RS-485 differential bus.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0">
<svg viewBox="0 0 340 240" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="RS-485 multidrop A and B bus with 120 ohm termination at both ends">
<rect x="4" y="14" width="74" height="56" rx="5" fill="#64748b" fill-opacity=".08" stroke="#64748b"/><text x="41" y="35" font-size="11" font-weight="bold" fill="currentColor" text-anchor="middle">Master</text><text x="41" y="51" font-size="10" fill="currentColor" text-anchor="middle">PLC</text><text x="24" y="64" font-size="9" fill="#3b82f6" text-anchor="middle">A</text><text x="58" y="64" font-size="9" fill="#e59b35" text-anchor="middle">B</text><path d="M24 70 V120" stroke="#3b82f6" stroke-width="1.8" fill="none"/><path d="M58 70 V164" stroke="#e59b35" stroke-width="1.8" fill="none"/><circle cx="24" cy="120" r="3" fill="#3b82f6"/><circle cx="58" cy="164" r="3" fill="#e59b35"/>
<rect x="90" y="14" width="74" height="56" rx="5" fill="#64748b" fill-opacity=".08" stroke="#64748b"/><text x="127" y="35" font-size="11" font-weight="bold" fill="currentColor" text-anchor="middle">Slave 1</text><text x="127" y="51" font-size="10" fill="currentColor" text-anchor="middle">ID: 1</text><text x="110" y="64" font-size="9" fill="#3b82f6" text-anchor="middle">A</text><text x="144" y="64" font-size="9" fill="#e59b35" text-anchor="middle">B</text><path d="M110 70 V120" stroke="#3b82f6" stroke-width="1.8" fill="none"/><path d="M144 70 V164" stroke="#e59b35" stroke-width="1.8" fill="none"/><circle cx="110" cy="120" r="3" fill="#3b82f6"/><circle cx="144" cy="164" r="3" fill="#e59b35"/>
<rect x="176" y="14" width="74" height="56" rx="5" fill="#64748b" fill-opacity=".08" stroke="#64748b"/><text x="213" y="35" font-size="11" font-weight="bold" fill="currentColor" text-anchor="middle">Slave 2</text><text x="213" y="51" font-size="10" fill="currentColor" text-anchor="middle">ID: 2</text><text x="196" y="64" font-size="9" fill="#3b82f6" text-anchor="middle">A</text><text x="230" y="64" font-size="9" fill="#e59b35" text-anchor="middle">B</text><path d="M196 70 V120" stroke="#3b82f6" stroke-width="1.8" fill="none"/><path d="M230 70 V164" stroke="#e59b35" stroke-width="1.8" fill="none"/><circle cx="196" cy="120" r="3" fill="#3b82f6"/><circle cx="230" cy="164" r="3" fill="#e59b35"/>
<rect x="262" y="14" width="74" height="56" rx="5" fill="#64748b" fill-opacity=".08" stroke="#64748b"/><text x="299" y="35" font-size="11" font-weight="bold" fill="currentColor" text-anchor="middle">Slave 3</text><text x="299" y="51" font-size="10" fill="currentColor" text-anchor="middle">ID: 3</text><text x="282" y="64" font-size="9" fill="#3b82f6" text-anchor="middle">A</text><text x="316" y="64" font-size="9" fill="#e59b35" text-anchor="middle">B</text><path d="M282 70 V120" stroke="#3b82f6" stroke-width="1.8" fill="none"/><path d="M316 70 V164" stroke="#e59b35" stroke-width="1.8" fill="none"/><circle cx="282" cy="120" r="3" fill="#3b82f6"/><circle cx="316" cy="164" r="3" fill="#e59b35"/>
<path d="M10 120 H330" stroke="#3b82f6" stroke-width="2.5"/><path d="M10 164 H330" stroke="#e59b35" stroke-width="2.5"/>
<path d="M10 120 v5 l-4 4 l8 5 l-8 5 l8 5 l-8 5 l4 5 v10" stroke="currentColor" stroke-width="1.5" fill="none"/><path d="M330 120 v5 l-4 4 l8 5 l-8 5 l8 5 l-8 5 l4 5 v10" stroke="currentColor" stroke-width="1.5" fill="none"/>
<text x="170" y="112" fill="#3b82f6" font-size="10" text-anchor="middle">A</text><text x="170" y="180" fill="#e59b35" font-size="10" text-anchor="middle">B</text><text x="10" y="194" fill="currentColor" font-size="10">120 Ω</text><text x="300" y="194" fill="currentColor" font-size="10">120 Ω</text><text x="170" y="218" fill="currentColor" font-size="11" font-weight="bold" text-anchor="middle">RS-485 multidrop bus</text><text x="170" y="233" fill="currentColor" font-size="9" text-anchor="middle">Signal reference conductor omitted for clarity</text>
</svg>
</div>

- All devices share the same A and B differential lines.
- Each slave has a unique address from 1 to 247.
- Address 0 is reserved for broadcast.
- Typically, 120 Ω termination resistors are placed at both physical ends of the bus.
- Daisy-chain topology is preferred over star topology.
- Traditional RS-485 supports 32 unit loads; modern transceivers can support more devices.
- Two-wire RS-485 normally operates in half-duplex mode.
- A distance of around 1200 metres is possible at suitable low baud rates and with appropriate cabling.

**Important:** 247 is the Modbus addressing limit, not necessarily the number of physical devices supported by every RS-485 bus.

## 7. Modbus RTU frame format

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;flex-wrap:wrap;gap:4px"><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#3b82f618;color:#3b82f6;font-weight:bold">Slave ID</div><div style="font-size:12px;margin-top:4px">1 byte</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#16a34a18;color:#16a34a;font-weight:bold">Function</div><div style="font-size:12px;margin-top:4px">1 byte</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#8b5cf618;color:#8b5cf6;font-weight:bold">Data</div><div style="font-size:12px;margin-top:4px">0–252 bytes</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#d9770618;color:#d97706;font-weight:bold">CRC</div><div style="font-size:12px;margin-top:4px">2 bytes</div></div></div><div style="text-align:center;margin-top:12px">Maximum RTU frame size: 256 bytes</div></div>

| Field | Purpose |
|---|---|
| Slave ID | Identifies the target device |
| Function code | Read or write operation |
| Data | Register address, quantity or values |
| CRC | Detects transmission errors |

The protocol data unit (PDU) contains the function code and data. The application data unit (ADU) includes the additional transport-specific fields.

## 8. Modbus register types

Modbus defines four logical data areas.

| Register type | Size | Access | Conventional address |
|---|---|---|---|
| Coils | 1 bit | Read/Write | 00001 |
| Discrete inputs | 1 bit | Read-only | 10001 |
| Input registers | 16 bits | Read-only | 30001 |
| Holding registers | 16 bits | Read/Write | 40001 |

For example:

| Device data | Register type |
|---|---|
| Motor ON/OFF | Coil |
| Door open/closed | Discrete input |
| Measured temperature | Input register |
| Configured motor speed | Holding register |

The actual register mapping is defined by the device manufacturer.

## 9. Important Modbus function codes

| Decimal | Hex | Operation |
|---:|---|---|
| 1 | 0x01 | Read coils |
| 2 | 0x02 | Read discrete inputs |
| 3 | 0x03 | Read holding registers |
| 4 | 0x04 | Read input registers |
| 5 | 0x05 | Write single coil |
| 6 | 0x06 | Write single register |
| 15 | 0x0F | Write multiple coils |
| 16 | 0x10 | Write multiple registers |
| 23 | 0x17 | Read/write multiple registers |
| 43 | 0x2B | Encapsulated interface transport, including device identification |

**Function codes 03, 04, 06 and 16 are particularly important for interviews.**

## 10. Real Modbus communication example

Suppose slave 2 exposes temperature in holding register 40001, with a scaling factor of 0.1°C.

#### Master request

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;flex-wrap:wrap;gap:4px"><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#3b82f618;color:#3b82f6;font-weight:bold">02</div><div style="font-size:12px;margin-top:4px">Slave</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#16a34a18;color:#16a34a;font-weight:bold">03</div><div style="font-size:12px;margin-top:4px">Function</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#8b5cf618;color:#8b5cf6;font-weight:bold">00 00</div><div style="font-size:12px;margin-top:4px">Address</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#8b5cf618;color:#8b5cf6;font-weight:bold">00 01</div><div style="font-size:12px;margin-top:4px">Quantity</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#d9770618;color:#d97706;font-weight:bold">84 39</div><div style="font-size:12px;margin-top:4px">CRC</div></div></div></div>

Meaning: Read one holding register starting from address 0, from slave 2.

#### Slave response

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="display:flex;flex-wrap:wrap;gap:4px"><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#3b82f618;color:#3b82f6;font-weight:bold">02</div><div style="font-size:12px;margin-top:4px">Slave</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#16a34a18;color:#16a34a;font-weight:bold">03</div><div style="font-size:12px;margin-top:4px">Function</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#8b5cf618;color:#8b5cf6;font-weight:bold">02</div><div style="font-size:12px;margin-top:4px">Byte count</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#8b5cf618;color:#8b5cf6;font-weight:bold">00 FA</div><div style="font-size:12px;margin-top:4px">Data</div></div><div style="flex:1;min-width:68px;text-align:center"><div style="padding:8px;border-radius:5px;background:#d9770618;color:#d97706;font-weight:bold">7C 07</div><div style="font-size:12px;margin-top:4px">CRC</div></div></div><div style="text-align:center;margin-top:12px"><div>Register value: 0x00FA = 250</div><strong style="font-size:1.25em;color:#16a34a">Temperature = 25.0°C</strong><div>250 × 0.1°C</div></div></div>

Modbus itself does not define temperature units or scaling. These are specified in the device's register map.

## 11. Modbus RTU timing

Unlike many protocols, Modbus RTU uses silent intervals to identify frame boundaries.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0">
<svg viewBox="0 0 340 145" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="RTU request and response separated by silent interval of at least 3.5 character times">
<path d="M5 80 H335" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<rect x="12" y="47" width="17" height="33" rx="2" fill="#3b82f6" fill-opacity=".2" stroke="#3b82f6"/><path d="M14 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#3b82f6" fill="none"/><rect x="30" y="47" width="17" height="33" rx="2" fill="#3b82f6" fill-opacity=".2" stroke="#3b82f6"/><path d="M32 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#3b82f6" fill="none"/><rect x="48" y="47" width="17" height="33" rx="2" fill="#3b82f6" fill-opacity=".2" stroke="#3b82f6"/><path d="M50 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#3b82f6" fill="none"/><rect x="66" y="47" width="17" height="33" rx="2" fill="#3b82f6" fill-opacity=".2" stroke="#3b82f6"/><path d="M68 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#3b82f6" fill="none"/><rect x="190" y="47" width="17" height="33" rx="2" fill="#16a34a" fill-opacity=".2" stroke="#16a34a"/><path d="M192 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#16a34a" fill="none"/><rect x="208" y="47" width="17" height="33" rx="2" fill="#16a34a" fill-opacity=".2" stroke="#16a34a"/><path d="M210 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#16a34a" fill="none"/><rect x="226" y="47" width="17" height="33" rx="2" fill="#16a34a" fill-opacity=".2" stroke="#16a34a"/><path d="M228 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#16a34a" fill="none"/><rect x="244" y="47" width="17" height="33" rx="2" fill="#16a34a" fill-opacity=".2" stroke="#16a34a"/><path d="M246 54 v18 h4 v-18 h5 v18 h4 v-18" stroke="#16a34a" fill="none"/>
<text x="48" y="34" fill="#3b82f6" text-anchor="middle" font-size="11" font-weight="bold">Request</text><text x="225" y="34" fill="#16a34a" text-anchor="middle" font-size="11" font-weight="bold">Response</text>
<path d="M86 95 H186 M86 90 V100 M186 90 V100" stroke="currentColor" fill="none"/><text x="136" y="113" fill="currentColor" text-anchor="middle" font-size="11">≥ 3.5 characters</text><text x="136" y="128" fill="currentColor" text-anchor="middle" font-size="10">Silent interval</text><path d="M5 140 H332 l-6 -4 m6 4 l-6 4" stroke="currentColor" fill="none"/><text x="320" y="130" fill="currentColor" font-size="9">Time</text>
</svg>
</div>

- **T3.5:** Minimum silence between consecutive frames.
- **T1.5:** An inter-character gap greater than this within an RTU frame makes the frame invalid under character-based timing.
- For baud rates above 19200, fixed timers of 750 µs and 1.75 ms are recommended.

#### Interactive Modbus timing calculator

<div data-modbus-calc style="border:1px solid #94a3b8;border-radius:8px;padding:16px;margin:16px 0">
<label style="display:block;margin-bottom:10px">Baud rate <select data-baud><option value="9600">9600</option><option value="19200">19200</option><option value="115200">115200</option></select></label>
<label style="display:block;margin-bottom:10px">UART character format <select data-bits><option value="11">8E1 or 8N2 — 11 bits</option><option value="10">8N1 — 10 bits (device-specific)</option></select></label>
<div style="display:flex;gap:8px;flex-wrap:wrap">
<div style="flex:1;min-width:95px;border:1px solid #94a3b8;border-radius:6px;padding:10px"><div>Character time</div><strong data-ct style="font-size:1.2em">1.146 ms</strong></div><div style="flex:1;min-width:95px;border:1px solid #94a3b8;border-radius:6px;padding:10px"><div>T1.5</div><strong data-t15 style="font-size:1.2em">1.719 ms</strong></div><div style="flex:1;min-width:95px;border:1px solid #94a3b8;border-radius:6px;padding:10px"><div>T3.5</div><strong data-t35 style="font-size:1.2em">4.010 ms</strong></div>
</div>
<p data-note style="font-size:13px;margin-bottom:0">Timers calculated from UART character duration.</p>
</div>

## 12. How does CRC work in Modbus?

Modbus RTU uses **CRC-16** to detect corrupted frames.

- Initial value: `0xFFFF`
- Polynomial: `0x8005`
- Reflected polynomial: `0xA001`
- CRC transmission: Low byte first, high byte second.

#### CRC implementation in C

```c
#include <stdint.h>
#include <stddef.h>

uint16_t modbus_crc16(const uint8_t *data, size_t len)
{
    uint16_t crc = 0xFFFF;

    for (size_t i = 0; i < len; i++) {
        crc ^= data[i];

        for (int j = 0; j < 8; j++) {
            if (crc & 1)
                crc = (crc >> 1) ^ 0xA001;
            else
                crc >>= 1;
        }
    }

    return crc;
}
```

The receiver calculates the CRC again and compares it against the received CRC. If they do not match, the frame is discarded.

## 13. Modbus TCP

Modbus TCP carries Modbus messages over TCP/IP networks, typically Ethernet.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0">
<svg viewBox="0 0 340 155" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Modbus TCP client connected via Ethernet switch to three servers">
<rect x="8" y="47" width="90" height="57" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".1"/><text x="53" y="70" fill="currentColor" text-anchor="middle" font-size="12" font-weight="bold">Client</text><text x="53" y="87" fill="currentColor" text-anchor="middle" font-size="9">SCADA / PC</text><rect x="125" y="47" width="90" height="57" rx="6" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".1"/><text x="170" y="70" fill="currentColor" text-anchor="middle" font-size="11" font-weight="bold">Ethernet</text><text x="170" y="86" fill="currentColor" text-anchor="middle" font-size="10">Switch</text>
<rect x="242" y="4" width="94" height="42" rx="5" stroke="#16a34a" fill="#16a34a" fill-opacity=".1"/><text x="289" y="21" font-size="11" fill="currentColor" text-anchor="middle" font-weight="bold">Server 1</text><text x="289" y="36" font-size="9" fill="currentColor" text-anchor="middle">192.168.1.10</text><path d="M215 75 H228 V25 H242" stroke="#94a3b8" fill="none" stroke-width="1.5"/><rect x="242" y="56" width="94" height="42" rx="5" stroke="#16a34a" fill="#16a34a" fill-opacity=".1"/><text x="289" y="73" font-size="11" fill="currentColor" text-anchor="middle" font-weight="bold">Server 2</text><text x="289" y="88" font-size="9" fill="currentColor" text-anchor="middle">192.168.1.11</text><path d="M215 75 H228 V77 H242" stroke="#94a3b8" fill="none" stroke-width="1.5"/><rect x="242" y="108" width="94" height="42" rx="5" stroke="#16a34a" fill="#16a34a" fill-opacity=".1"/><text x="289" y="125" font-size="11" fill="currentColor" text-anchor="middle" font-weight="bold">Server 3</text><text x="289" y="140" font-size="9" fill="currentColor" text-anchor="middle">192.168.1.12</text><path d="M215 75 H228 V129 H242" stroke="#94a3b8" fill="none" stroke-width="1.5"/>
<path d="M98 75 H125" stroke="#3b82f6" stroke-width="2"/><text x="170" y="137" font-size="10" fill="currentColor" text-anchor="middle">TCP port 502</text>
</svg>
</div>

Unlike Modbus RTU, Modbus TCP adds an MBAP (Modbus Application Protocol) header.

| Field | Size |
|---|---:|
| Transaction ID | 2 bytes |
| Protocol ID | 2 bytes |
| Length | 2 bytes |
| Unit ID | 1 byte |
| Function code | 1 byte |
| Data | Variable |

The MBAP header is 7 bytes.

Modbus TCP uses transaction IDs to associate requests with responses. It does not append the Modbus RTU CRC and can support multiple clients, depending on the server implementation.

## 14. Modbus exception codes

When a slave receives a valid request but cannot execute it, it returns an exception response.

| Exception code | Meaning |
|---|---|
| 0x01 | Illegal function |
| 0x02 | Illegal data address |
| 0x03 | Illegal data value |
| 0x04 | Server device failure |
| 0x05 | Acknowledge |
| 0x06 | Server device busy |
| 0x0A | Gateway path unavailable |
| 0x0B | Gateway target failed to respond |

The exception function code is calculated as:

```c
exception_function = function_code | 0x80;
```

For example, if function `0x03` accesses an invalid register:

```text
01 83 02 C0 F1
```

`83` indicates a function 03 exception, and `02` indicates an illegal data address.

## 15. Modbus embedded software architecture

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0">
<div style="text-align:center;background:#8b5cf618;border-radius:6px;padding:10px"><strong style="color:#8b5cf6">Application</strong><div>Temperature, motor control, sensor data</div></div><div style="text-align:center">↕</div><div style="text-align:center;background:#3b82f618;border-radius:6px;padding:10px"><strong style="color:#3b82f6">Modbus stack</strong><div>Function codes, register mapping, CRC</div></div><div style="text-align:center">↕</div><div style="text-align:center;background:#0891b218;border-radius:6px;padding:10px"><strong style="color:#0891b2">UART driver + timer</strong><div>Interrupts, DMA, frame timing</div></div><div style="text-align:center">↕</div><div style="text-align:center;background:#16a34a18;border-radius:6px;padding:10px"><strong style="color:#16a34a">RS-485 transceiver</strong><div>MAX485 / equivalent, DE and RE control</div></div><div style="text-align:center">↕</div><div style="text-align:center;background:#d9770618;border-radius:6px;padding:10px"><strong style="color:#d97706">Physical bus</strong><div>Differential A/B lines</div></div>
</div>

#### Slave software execution flow

```text
UART RX Interrupt / DMA
          |
          v
Store bytes in RX buffer
          |
          v
Detect frame boundary using timer
          |
          v
Validate frame length and CRC
          |
          v
Check Slave ID
          |
          v
Decode function code
          |
          v
Validate register address
          |
          v
Read / Write register
          |
          v
Prepare response + CRC
          |
          v
Enable RS-485 transmitter (DE)
          |
          v
Transmit response using UART
          |
          v
Wait for UART transmission complete
          |
          v
Disable DE and return to RX mode
```

Broadcast write requests are processed without transmitting a response.

## 16. Modbus vs UART vs RS-485 vs CAN

| Feature | UART | RS-485 | Modbus | CAN |
|---|---|---|---|---|
| Purpose | Serial framing | Electrical signalling | Data exchange protocol | Communication bus protocol |
| Addressing | No | No | Yes | Message identifiers |
| Multiple devices | Not inherently | Yes | Yes | Yes |
| Error detection | Optional parity | Not inherent | CRC/LRC in serial variants | CRC and other checks |
| Arbitration | No | No | Master-controlled in RTU | Priority-based |
| Communication | Usually point-to-point | Multipoint | Request-response | Multi-master |
| Usage | Debug, peripherals | Industrial physical bus | Industrial automation | Automotive, industrial |

**UART transmits bytes, RS-485 transmits differential electrical signals, and Modbus defines what those bytes mean.**

---

# Top 35 Modbus interview questions and answers

## Basic interview questions

**1. What is Modbus?**

An application-layer communication protocol used for exchanging data between industrial devices.

**2. Why is Modbus used in industrial systems?**

It is simple, open, interoperable, inexpensive to implement and suitable for industrial communication.

**3. What are the different types of Modbus?**

Modbus RTU, Modbus ASCII and Modbus TCP are the most common variants.

**4. Is Modbus the same as RS-485?**

No. Modbus defines message semantics, while RS-485 defines electrical signalling.

**5. Is Modbus synchronous or asynchronous?**

Modbus RTU commonly uses asynchronous UART communication without a separate clock line.

**6. Is Modbus full-duplex or half-duplex?**

Modbus RTU over two-wire RS-485 normally uses half-duplex communication. Four-wire RS-485 supports full-duplex electrical communication.

**7. How many slaves can Modbus support?**

247 individually addressable slaves on a serial Modbus network, subject to electrical limitations.

**8. What is broadcast addressing?**

Address 0 is used to send supported write commands to all serial slaves. Slaves do not respond to broadcasts.

**9. Can a slave initiate communication?**

No, not in standard serial Modbus. The master initiates transactions.

**10. Can multiple masters communicate on the same Modbus RTU bus?**

Standard Modbus RTU supports one active master. Multiple masters require an additional arbitration or gateway mechanism.

## Protocol-level interview questions

**11. What is a Modbus function code?**

An 8-bit field specifying the requested operation.

**12. What is the difference between function codes 03 and 04?**

03 reads holding registers, while 04 reads input registers.

**13. What is the difference between a coil and a register?**

A coil contains one bit, while a register contains 16 bits.

**14. What is the maximum Modbus RTU frame size?**

256 bytes.

**15. What is the maximum number of holding registers that can be read in one request?**

125 registers using function code 03.

**16. What is the maximum number of registers that can be written in one request?**

123 registers using function code 16.

**17. What is the difference between ADU and PDU?**

```text
PDU = Function Code + Data

RTU ADU = Slave Address + PDU + CRC

TCP ADU = MBAP Header + PDU
```

**18. What is T3.5 in Modbus RTU?**

A minimum silent interval used to separate RTU frames, based on 3.5 character times at lower baud rates.

**19. Which CRC algorithm is used?**

CRC-16/MODBUS, using reflected polynomial `0xA001` and initial value `0xFFFF`.

**20. What happens if the received CRC is incorrect?**

The slave discards the request without responding. The master may retry after its response timeout.

**21. What is the byte order in Modbus?**

Standard 16-bit register values are transmitted most-significant byte first. The RTU CRC is transmitted low byte first.

**22. How do you transfer a 32-bit integer or floating-point value?**

Use two consecutive 16-bit registers. The order of the two registers depends on the manufacturer's mapping.

For example, IEEE 754 floating-point value `1.0`:

```text
32-bit value: 0x3F800000

Register 1: 0x3F80
Register 2: 0x0000
```

Some devices use the opposite register order.

**23. What is the difference between register 40001 and address 0?**

40001 is a conventional human-readable holding-register reference. The corresponding protocol address is normally zero.

**24. What is the default Modbus TCP port?**

TCP port 502.

**25. Does Modbus provide encryption and authentication?**

Traditional Modbus RTU and TCP do not provide built-in cryptographic authentication or encryption. Modbus Security adds TLS-based protection and uses port 802.

## Advanced embedded software interview questions

**26. Why are termination resistors required in RS-485?**

To match the cable impedance and reduce signal reflections. Typically, 120 Ω resistors are used at both physical ends.

**27. What are RS-485 biasing resistors?**

They establish a known idle bus state when no transmitter is driving the bus. Some modern transceivers provide integrated fail-safe receivers.

**28. What are DE and RE pins?**

DE is Driver Enable, and RE is Receiver Enable, commonly active-low on RS-485 transceivers.

| Operation | DE | Active-low RE |
|---|---:|---:|
| Receive | 0 | 0 |
| Transmit | 1 | 1 |
| Transmit with receiver enabled | 1 | 0 |

**29. When should DE be disabled after transmission?**

After the UART transmission-complete flag indicates that the final stop bit has left the shift register. DMA completion or TX buffer-empty alone is insufficient.

**30. How do you implement Modbus using DMA?**

Configure UART RX DMA with a suitable buffer, detect frame completion using a timer or UART events, validate the received frame and use TX DMA for the response.

UART IDLE detection alone may not guarantee the required T3.5 interval.

**31. How does Modbus handle bus collisions?**

Standard RTU avoids collisions through master-controlled sequential communication. It does not provide CAN-like hardware arbitration.

**32. What happens if two slaves have the same ID?**

Both may respond simultaneously, resulting in electrical contention, corrupted data, CRC errors or unreliable communication.

**33. How do you implement Modbus in FreeRTOS?**

Use UART interrupts or DMA, a ring buffer, hardware timing, a dedicated Modbus task, and queues or notifications. Protect shared register data using appropriate synchronization.

**34. How do you debug a Modbus communication failure?**

| Problem | Possible cause |
|---|---|
| No response | Wrong slave ID, baud rate, wiring or DE control |
| CRC errors | Noise, incorrect UART configuration or timing |
| Incorrect register value | Endianness, scaling or register offset |
| Intermittent errors | Poor termination, grounding or collisions |
| Exception 02 | Invalid register address |
| Last byte missing | DE disabled before UART transmission completes |
| Multiple corrupted responses | Duplicate slave IDs |

Common debugging tools include oscilloscopes, logic analyzers, USB-to-RS485 converters, QModMaster, libmodbus and Wireshark for Modbus TCP.

**35. What are the limitations of Modbus?**

- No native security in traditional variants.
- Polling creates communication overhead.
- Serial Modbus has no multi-master arbitration.
- No unsolicited event reporting in standard RTU.
- Register meanings and scaling are manufacturer-specific.
- No guaranteed hard real-time response deadlines.
- Limited native data types.

## 17. Important Modbus specifications to remember

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px;margin:16px 0">
<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">247</strong><div>Maximum serial slave addresses</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">256 bytes</strong><div>Maximum RTU frame</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">253 bytes</strong><div>Maximum PDU size</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">16 bits</strong><div>Register size</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">502</strong><div>TCP port</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">120 Ω</strong><div>Typical termination resistance</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">125</strong><div>Maximum registers per read</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">123</strong><div>Maximum registers per multiple-register write</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">3.5 chars</strong><div>RTU inter-frame interval at lower baud rates</div></div><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px"><strong style="font-size:1.3em">0xA001</strong><div>Reflected CRC polynomial</div></div>
</div>

Official reference: [Modbus Organization – Protocol Specifications and Implementation Guides](https://www.modbus.org/modbus-specifications).

## 18. Best short interview answer

**Modbus is an application-layer industrial communication protocol based on a request-response architecture. Modbus RTU typically uses UART over RS-485, where one master communicates with multiple uniquely addressed slaves. Each RTU frame contains a slave address, function code, data and CRC-16. Modbus supports reading and writing coils and 16-bit registers. It uses silent intervals for frame synchronization, while Modbus TCP uses TCP/IP, an MBAP header and port 502. Its simplicity, interoperability and reliability make it widely used in industrial automation and embedded systems.**

<script>
(function(){
document.querySelectorAll('[data-modbus-calc]').forEach(function(el){
 if(el.dataset.ready)return;el.dataset.ready='1';
 var baud=el.querySelector('[data-baud]'),bits=el.querySelector('[data-bits]');
 function draw(){
  var b=Number(baud.value),ct=Number(bits.value)*1000/b,fixed=b>19200;
  el.querySelector('[data-ct]').textContent=ct.toFixed(3)+' ms';
  el.querySelector('[data-t15]').textContent=(fixed?.75:ct*1.5).toFixed(3)+' ms';
  el.querySelector('[data-t35]').textContent=(fixed?1.75:ct*3.5).toFixed(3)+' ms';
  el.querySelector('[data-note]').textContent=fixed?'Recommended fixed RTU timers are used above 19200 baud.':'Timers calculated from UART character duration.';
 }
 baud.addEventListener('change',draw);bits.addEventListener('change',draw);draw();
});
})();
</script>




### Write UART baremetal deiver for STM32 {M}

# STM32 UART Bare-Metal Driver (Without HAL)

Let's implement a UART driver from scratch using direct register access, without STM32 HAL or LL libraries.

We will use **STM32F411 (ARM Cortex-M4)** and **USART2** as an example. Other STM32 families may have different register layouts.

## 1. UART configuration

| Parameter | Configuration |
|---|---|
| Microcontroller | STM32F411 |
| Peripheral | USART2 |
| TX pin | PA2 |
| RX pin | PA3 |
| Alternate function | AF7 |
| Peripheral clock | APB1 – assumed 16 MHz |
| Baud rate | 115200 |
| Data bits | 8 |
| Stop bits | 1 |
| Parity | None |
| Mode | Full-duplex |
| Driver type | Bare-metal polling |

## 2. UART hardware connection

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 180" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Connect TX to RX, RX to TX, and share a common ground. Use a 3.3 V logic-level USB-to-UART adapter, not a direct RS-232 connection."><rect x="5" y="12" width="105" height="152" rx="8" fill="#2563eb" fill-opacity=".08" stroke="#6291d4"/><rect x="230" y="12" width="105" height="152" rx="8" fill="#16a34a" fill-opacity=".08" stroke="#16a34a"/><text x="57" y="34" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">STM32F411</text><text x="282" y="34" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">USB–UART</text><text x="61" y="64" text-anchor="middle" font-size="10"  fill="currentColor">PA2 / TX</text><text x="251" y="64" text-anchor="middle" font-size="10"  fill="currentColor">RX</text><text x="61" y="104" text-anchor="middle" font-size="10"  fill="currentColor">PA3 / RX</text><text x="251" y="104" text-anchor="middle" font-size="10"  fill="currentColor">TX</text><path d="M110 60H230M222 55L230 60L222 65" fill="none" stroke="#16a34a" stroke-width="2" /><path d="M230 100H110M118 95L110 100L118 105" fill="none" stroke="#2563eb" stroke-width="2" /><path d="M110 140H230" fill="none" stroke="#94a3b8" stroke-width="2" /><text x="61" y="144" text-anchor="middle" font-size="10"  fill="currentColor">GND</text><text x="251" y="144" text-anchor="middle" font-size="10"  fill="currentColor">GND</text><text x="170" y="52" text-anchor="middle" font-size="10"  fill="currentColor">Transmit</text><text x="170" y="92" text-anchor="middle" font-size="10"  fill="currentColor">Receive</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Connect TX to RX, RX to TX, and share a common ground. Use a 3.3 V logic-level USB-to-UART adapter, not a direct RS-232 connection.</div></div>

## 3. Important UART registers

| Register | Purpose |
|---|---|
| `RCC_AHB1ENR` | Enable GPIOA clock |
| `RCC_APB1ENR` | Enable USART2 clock |
| `GPIOA_MODER` | Configure alternate function mode |
| `GPIOA_AFRL` | Select AF7 for PA2 and PA3 |
| `USART_SR` | UART status flags |
| `USART_DR` | Transmit and receive data |
| `USART_BRR` | Configure baud rate |
| `USART_CR1` | Enable UART, TX, RX and word length |
| `USART_CR2` | Configure stop bits |
| `USART_CR3` | Configure DMA, flow control and other features |

The register layout follows the STM32F411 reference manual RM0383.

## 4. Complete bare-metal UART driver

#### uart.h

```c
#ifndef UART_H
#define UART_H

#include <stdint.h>

void uart_init(void);
void uart_write(uint8_t data);
uint8_t uart_read(void);
void uart_write_string(const char *str);
void uart_flush(void);

#endif
```

#### uart.c

This implementation does not even require STM32-specific header files.

```c
#include "uart.h"

#define REG32(addr) (*(volatile uint32_t *)(addr))

/* Base addresses */
#define RCC_BASE      0x40023800UL
#define GPIOA_BASE    0x40020000UL
#define USART2_BASE   0x40004400UL

/* RCC registers */
#define RCC_AHB1ENR   REG32(RCC_BASE + 0x30)
#define RCC_APB1ENR   REG32(RCC_BASE + 0x40)

/* GPIO registers */
#define GPIOA_MODER   REG32(GPIOA_BASE + 0x00)
#define GPIOA_OTYPER  REG32(GPIOA_BASE + 0x04)
#define GPIOA_OSPEEDR REG32(GPIOA_BASE + 0x08)
#define GPIOA_PUPDR   REG32(GPIOA_BASE + 0x0C)
#define GPIOA_AFRL    REG32(GPIOA_BASE + 0x20)

/* USART registers */
#define USART2_SR     REG32(USART2_BASE + 0x00)
#define USART2_DR     REG32(USART2_BASE + 0x04)
#define USART2_BRR    REG32(USART2_BASE + 0x08)
#define USART2_CR1    REG32(USART2_BASE + 0x0C)
#define USART2_CR2    REG32(USART2_BASE + 0x10)
#define USART2_CR3    REG32(USART2_BASE + 0x14)

/* USART status bits */
#define USART_SR_TXE  (1U << 7)
#define USART_SR_TC   (1U << 6)
#define USART_SR_RXNE (1U << 5)

/* USART control bits */
#define USART_CR1_UE  (1U << 13)
#define USART_CR1_TE  (1U << 3)
#define USART_CR1_RE  (1U << 2)

#define PCLK1         16000000U
#define BAUD_RATE     115200U

void uart_init(void)
{
    /* 1. Enable GPIOA clock */
    RCC_AHB1ENR |= (1U << 0);

    /* 2. Enable USART2 clock */
    RCC_APB1ENR |= (1U << 17);

    /* Ensure peripheral clock enables take effect */
    (void)RCC_AHB1ENR;
    (void)RCC_APB1ENR;

    /* Disable USART during configuration */
    USART2_CR1 = 0;

    /* 3. Configure PA2 and PA3 in AF mode */
    GPIOA_MODER &= ~((3U << 4) | (3U << 6));
    GPIOA_MODER |=  ((2U << 4) | (2U << 6));

    /* 4. Select AF7 for PA2 and PA3 */
    GPIOA_AFRL &= ~((0xFU << 8) | (0xFU << 12));
    GPIOA_AFRL |=  ((7U << 8) | (7U << 12));

    /* 5. Configure push-pull */
    GPIOA_OTYPER &= ~((1U << 2) | (1U << 3));

    /* 6. Configure high-speed GPIO */
    GPIOA_OSPEEDR &= ~((3U << 4) | (3U << 6));
    GPIOA_OSPEEDR |=  ((2U << 4) | (2U << 6));

    /* 7. Enable pull-up on RX pin */
    GPIOA_PUPDR &= ~((3U << 4) | (3U << 6));
    GPIOA_PUPDR |= (1U << 6);

    /* 8. Configure 1 stop bit */
    USART2_CR2 = 0;

    /* 9. Disable hardware flow control and DMA */
    USART2_CR3 = 0;

    /* 10. Configure baud rate, oversampling by 16 */
    USART2_BRR = (PCLK1 + BAUD_RATE / 2U) / BAUD_RATE;

    /* 11. Enable transmitter and receiver */
    USART2_CR1 = USART_CR1_TE | USART_CR1_RE;

    /* 12. Enable USART */
    USART2_CR1 |= USART_CR1_UE;
}

void uart_write(uint8_t data)
{
    /* Wait until transmit data register is empty */
    while (!(USART2_SR & USART_SR_TXE));

    /* Write data into transmit register */
    USART2_DR = data;
}

uint8_t uart_read(void)
{
    /* Wait until received data is available */
    while (!(USART2_SR & USART_SR_RXNE));

    /* Read received data */
    return (uint8_t)(USART2_DR & 0xFFU);
}

void uart_write_string(const char *str)
{
    while (*str)
    {
        uart_write((uint8_t)*str++);
    }
}

void uart_flush(void)
{
    /* Wait until complete transmission finishes */
    while (!(USART2_SR & USART_SR_TC));
}
```

#### main.c

```c
#include "uart.h"

int main(void)
{
    uart_init();

    uart_write_string("STM32 UART Initialized\r\n");
    uart_write_string("Enter any character:\r\n");

    while (1)
    {
        /* Receive character */
        uint8_t data = uart_read();

        /* Echo character back */
        uart_write(data);
    }
}
```

**Expected serial terminal output:**

```text
STM32 UART Initialized
Enter any character:

Hello World
```

Whatever character you type in the serial terminal will be transmitted back by STM32.

## 5. How does the UART driver work internally?

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 350" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustrative transmission of ASCII 'A' (0x41), LSB first."><rect x="65" y="5" width="210" height="40" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="21" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">CPU / Application</text><text x="170" y="36" text-anchor="middle" font-size="10"  fill="currentColor">uart_write('A')</text><rect x="65" y="65" width="210" height="40" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="81" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">USART Data Register</text><text x="170" y="96" text-anchor="middle" font-size="10"  fill="currentColor">DR = 0x41</text><rect x="65" y="125" width="210" height="40" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="141" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Transmit Shift Register</text><text x="170" y="156" text-anchor="middle" font-size="10"  fill="currentColor">Parallel to serial conversion</text><rect x="65" y="185" width="210" height="40" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="201" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">GPIO PA2 – TX</text><text x="170" y="216" text-anchor="middle" font-size="10"  fill="currentColor">Alternate function AF7</text><rect x="65" y="299" width="210" height="40" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="315" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Receiver</text><text x="170" y="330" text-anchor="middle" font-size="10"  fill="currentColor">Reconstructs character 'A'</text><path d="M170 45V65M170 105V125M170 165V185M170 225V241M170 278V299" fill="none" stroke="#16a34a" stroke-width="2" /><text x="35" y="242" text-anchor="middle" font-size="10"  fill="currentColor">START</text><text x="305" y="242" text-anchor="middle" font-size="10"  fill="currentColor">STOP</text><rect x="20" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="34" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="50" y="250" width="29" height="27" rx="3" fill="#16a34a" fill-opacity=".25" stroke="#16a34a"/><text x="64" y="268" text-anchor="middle" font-size="12"  fill="currentColor">1</text><rect x="80" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="94" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="110" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="124" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="140" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="154" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="170" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="184" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="200" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="214" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="230" y="250" width="29" height="27" rx="3" fill="#16a34a" fill-opacity=".25" stroke="#16a34a"/><text x="244" y="268" text-anchor="middle" font-size="12"  fill="currentColor">1</text><rect x="260" y="250" width="29" height="27" rx="3" fill="#64748b" fill-opacity=".25" stroke="#94a3b8"/><text x="274" y="268" text-anchor="middle" font-size="12"  fill="currentColor">0</text><rect x="290" y="250" width="29" height="27" rx="3" fill="#16a34a" fill-opacity=".25" stroke="#16a34a"/><text x="304" y="268" text-anchor="middle" font-size="12"  fill="currentColor">1</text><g><rect x="-17" y="-8" width="34" height="16" rx="4" fill="#16a34a"/><text text-anchor="middle" y="3" font-size="9" fill="white">0x41</text><animateMotion dur="4s" repeatCount="indefinite" path="M170 25V319"/></g></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Illustrative transmission of ASCII 'A' (0x41), LSB first.</div></div>

When the CPU calls `uart_write('A')`:

1. CPU checks the TXE flag.
2. CPU writes `0x41` into the data register.
3. UART hardware transfers data to the shift register.
4. TXE becomes set when the data register becomes empty.
5. UART hardware generates start, data and stop bits.
6. Bits are transmitted through PA2.
7. TC becomes set after the final stop bit is transmitted.

The CPU does not manually toggle the GPIO for every bit. The UART peripheral handles the complete transmission.

## 6. UART waveform

ASCII character `'A'` = `0x41` = `01000001` in binary.

<div data-stm32-uart-wave style="border:1px solid #94a3b8;border-radius:8px;padding:16px;margin:16px 0"><strong>Interactive UART waveform generator</strong><p><label>ASCII byte (0–255): <strong data-uart-hex>0x41</strong> <input type="range" min="0" max="255" step="1" value="65" data-uart-byte style="width:100%"></label></p><p>Character: <span data-uart-char>A</span> · 8N1 · LSB first</p><svg viewBox="0 0 340 150" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="UART 8N1 waveform"><rect x="30" y="28" width="28" height="82" fill="#d97706" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="44" y="17" text-anchor="middle" font-size="9"  fill="currentColor">Start</text><text data-uart-bit="0" x="44" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="58" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="72" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D0</text><text data-uart-bit="1" x="72" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">1</text><rect x="86" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="100" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D1</text><text data-uart-bit="2" x="100" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="114" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="128" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D2</text><text data-uart-bit="3" x="128" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="142" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="156" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D3</text><text data-uart-bit="4" x="156" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="170" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="184" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D4</text><text data-uart-bit="5" x="184" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="198" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="212" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D5</text><text data-uart-bit="6" x="212" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="226" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="240" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D6</text><text data-uart-bit="7" x="240" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">1</text><rect x="254" y="28" width="28" height="82" fill="#2563eb" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="268" y="17" text-anchor="middle" font-size="9"  fill="currentColor">D7</text><text data-uart-bit="8" x="268" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">0</text><rect x="282" y="28" width="28" height="82" fill="#16a34a" fill-opacity=".06" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="296" y="17" text-anchor="middle" font-size="9"  fill="currentColor">Stop</text><text data-uart-bit="9" x="296" y="126" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">1</text><path data-uart-wave-path d="M4 43H30V96H58V43H86V96H114V96H142V96H170V96H198V96H226V43H254V96H282V43H310H335" fill="none" stroke="#16a34a" stroke-width="2.8" stroke-linejoin="round"/><text x="18" y="39" text-anchor="middle" font-size="10"  fill="currentColor">1</text><text x="18" y="106" text-anchor="middle" font-size="10"  fill="currentColor">0</text><text x="170" y="145" text-anchor="middle" font-size="10"  fill="currentColor">Time →</text></svg><p style="font-size:12px">At 115200 baud, each bit takes approximately 8.68 µs, and an entire 8N1 frame takes 86.8 µs.</p></div>

<script>
(function(){document.querySelectorAll('[data-stm32-uart-wave]').forEach(function(el){var input=el.querySelector('[data-uart-byte]');function update(){var v=Number(input.value),bits=[0];for(var i=0;i<8;i++)bits.push((v>>i)&1);bits.push(1);el.querySelector('[data-uart-hex]').textContent='0x'+v.toString(16).toUpperCase().padStart(2,'0');el.querySelector('[data-uart-char]').textContent=v>=32&&v<=126?String.fromCharCode(v):'Non-printable';var d='M4 43H30';bits.forEach(function(b,i){el.querySelector('[data-uart-bit="'+i+'"]').textContent=b;d+='V'+(b?43:96)+'H'+(58+i*28);});el.querySelector('[data-uart-wave-path]').setAttribute('d',d+'H335');}input.addEventListener('input',update);update();});})();
</script>

## 7. Baud rate calculation

For STM32F411 with oversampling by 16:

**USARTDIV = PCLK / (16 × BaudRate)**

**USARTDIV = 16000000 / (16 × 115200)**

**USARTDIV = 8.6805**

The BRR register contains the mantissa and fractional parts.

- Mantissa = 8
- Fraction = round(0.6805 × 16) = 11
- BRR = `0x008B`

<div data-stm32-uart-brr style="border:1px solid #94a3b8;border-radius:8px;padding:16px;margin:16px 0"><strong>UART BRR calculator</strong><p><label>Peripheral clock <select data-uart-clock><option value="8000000" >8 MHz</option><option value="16000000" selected>16 MHz</option><option value="25000000" >25 MHz</option><option value="42000000" >42 MHz</option><option value="50000000" >50 MHz</option></select></label> <label>Baud rate <select data-uart-baud><option value="9600" >9600</option><option value="19200" >19200</option><option value="38400" >38400</option><option value="57600" >57600</option><option value="115200" selected>115200</option><option value="921600" >921600</option></select></label></p><p>BRR register: <strong data-uart-brr>0x008B</strong> · Actual baud rate: <strong data-uart-actual>115,108</strong></p><p>Mantissa: <strong data-uart-mantissa>8</strong> · Fraction: <strong data-uart-frac>11</strong></p><p style="font-size:12px">Baud rate error: <span data-uart-error>-0.080</span>%. Oversampling by 16.</p><p data-uart-invalid style="display:none;color:#b45309">Invalid BRR for oversampling by 16: select a higher clock or lower baud rate.</p></div>

<script>
(function(){document.querySelectorAll('[data-stm32-uart-brr]').forEach(function(el){var clock=el.querySelector('[data-uart-clock]'),baud=el.querySelector('[data-uart-baud]');function update(){var c=Number(clock.value),b=Number(baud.value),r=Math.round(c/b);el.querySelector('[data-uart-brr]').textContent='0x'+r.toString(16).toUpperCase().padStart(4,'0');el.querySelector('[data-uart-actual]').textContent=Math.round(c/r).toLocaleString('en-US');el.querySelector('[data-uart-mantissa]').textContent=r>>4;el.querySelector('[data-uart-frac]').textContent=r&15;el.querySelector('[data-uart-error]').textContent=(100*(c/r-b)/b).toFixed(3);el.querySelector('[data-uart-invalid]').style.display=r<16||r>65535?'':'none';}clock.addEventListener('change',update);baud.addEventListener('change',update);update();});})();
</script>

In C, the BRR calculation can be simplified to:

```c
USART2_BRR = (PCLK1 + BAUD_RATE / 2U) / BAUD_RATE;
```

Always use the actual APB1 peripheral clock, not necessarily the CPU clock.

## 8. Difference between TXE, TC and RXNE

| Flag | Bit in SR | Meaning |
|---|---:|---|
| TXE | 7 | Transmit data register empty |
| TC | 6 | Complete transmission finished |
| RXNE | 5 | Receive data register not empty |
| IDLE | 4 | Idle line detected |
| ORE | 3 | Overrun error |
| NE | 2 | Noise error |
| FE | 1 | Framing error |
| PE | 0 | Parity error |

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 210" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="TXE becomes set when DR is empty; TC becomes set after the stop bit has been sent."><rect x="7" y="10" width="103" height="44" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="58.5" y="28" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Data register</text><text x="58.5" y="43" text-anchor="middle" font-size="10"  fill="currentColor">DR</text><rect x="126" y="10" width="114" height="44" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="183" y="28" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Shift register</text><text x="183" y="43" text-anchor="middle" font-size="10"  fill="currentColor">Serial output</text><path d="M110 32H126M240 32H327" fill="none" stroke="#94a3b8" stroke-width="2" /><text x="280" y="23" text-anchor="middle" font-size="10"  fill="currentColor">TX pin</text><text x="19" y="94" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">TXE</text><text x="19" y="141" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">TC</text><path d="M50 76H80V99H120V76H326" fill="none" stroke="#2563eb" stroke-width="2" /><path d="M50 123H80V146H290V123H326" fill="none" stroke="#16a34a" stroke-width="2" /><path d="M80 61V174M120 61V174M290 61V174" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/><text x="80" y="186" text-anchor="middle" font-size="9"  fill="currentColor">DR write</text><text x="142" y="166" text-anchor="middle" font-size="9"  fill="currentColor">DR empty</text><text x="290" y="186" text-anchor="middle" font-size="9"  fill="currentColor">Stop bit sent</text><text x="170" y="205" text-anchor="middle" font-size="10"  fill="currentColor">Time →</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">TXE becomes set when DR is empty; TC becomes set after the stop bit has been sent.</div></div>

**Important interview point:** TXE does not mean that transmission is complete. It only means that the CPU can write the next byte. TC means the complete frame has been transmitted.

TC is particularly important when controlling the RS-485 transmit-enable pin.

## 9. Interrupt-based UART driver

Polling wastes CPU cycles. We can instead enable the receive interrupt.

The following extension uses the CMSIS device header for NVIC configuration.

```c
#include "stm32f411xe.h"

volatile uint8_t rx_data;
volatile uint8_t rx_ready = 0;

void uart_enable_interrupt(void)
{
    /* Enable RXNE interrupt */
    USART2->CR1 |= (1U << 5);

    /* Enable USART2 interrupt in NVIC */
    NVIC_SetPriority(USART2_IRQn, 5);
    NVIC_EnableIRQ(USART2_IRQn);
}

void USART2_IRQHandler(void)
{
    uint32_t status = USART2->SR;

    /* Check RXNE or receive errors */
    if (status & ((1U << 5) | 0xFU))
    {
        uint8_t data = (uint8_t)USART2->DR;

        /* Discard data if receive error occurred */
        if (!(status & 0xFU))
        {
            rx_data = data;
            rx_ready = 1;
        }
    }
}
```

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 350" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Receive interrupt flow."><rect x="44" y="5" width="252" height="34" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="26" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">UART receives a byte</text><path d="M170 39V55M166 51L170 55L174 51" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="44" y="55" width="252" height="34" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="76" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">RXNE flag becomes 1</text><path d="M170 89V105M166 101L170 105L174 101" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="44" y="105" width="252" height="34" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="126" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">USART2 generates interrupt</text><path d="M170 139V155M166 151L170 155L174 151" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="44" y="155" width="252" height="34" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="176" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">NVIC interrupts the CPU</text><path d="M170 189V205M166 201L170 205L174 201" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="44" y="205" width="252" height="34" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="226" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">USART2_IRQHandler() executes</text><path d="M170 239V255M166 251L170 255L174 251" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="44" y="255" width="252" height="34" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="276" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Read DR and store received data</text><path d="M170 289V305M166 301L170 305L174 301" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="44" y="305" width="252" height="34" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="326" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">CPU returns to application</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Receive interrupt flow.</div></div>

This is a simple single-byte interrupt example. For continuous reception, use a ring buffer to avoid overwriting unread data.

## 10. Polling vs Interrupt vs DMA

| Feature | Polling | Interrupt | DMA |
|---|---|---|---|
| CPU involvement | High | Medium | Low |
| Implementation | Easy | Medium | Complex |
| Blocking | Typically yes | No | No |
| Data transfer | CPU | CPU inside ISR | DMA hardware |
| High-speed transfers | Less efficient | Moderate | Excellent |
| Typical usage | Bootloader/debug | Commands/sensors | Continuous data streaming |

## 11. Important UART driver interview questions

| Question | Answer |
|---|---|
| Why is `volatile` required? | Hardware can change register values independently of CPU execution. |
| Why enable RCC clocks? | Peripheral registers and hardware require clock access. |
| Why use AF7? | It connects the GPIO pins to the USART2 peripheral. |
| Why clear bits before setting them? | To avoid retaining previous configuration bits. |
| Why is RX pulled high? | UART idle state is logic high. |
| What is oversampling? | Sampling at a multiple of the baud rate to improve reception and synchronization. |
| What happens if baud rates mismatch? | Incorrect reception or framing errors. |
| What causes an overrun error? | New data arrives before the previous received data is read. |
| How do you clear ORE on STM32F411? | Read SR followed by DR. |
| Why use a ring buffer? | To buffer incoming data while the application performs other tasks. |
| Why use DMA? | To transfer data between UART and RAM with minimal CPU intervention. |
| Can UART transmit and receive simultaneously? | Yes, in full-duplex mode. |
| Why use TC instead of TXE before disabling UART? | To ensure the last frame has completely left the transmitter. |
| How do you implement a nonblocking driver? | Interrupts or DMA with software buffers and status tracking. |
| How do you debug UART? | Oscilloscope, logic analyzer, register inspection and loopback testing. |

**Note:** The driver is intended for an STM32F411 project with an existing startup file and linker script, and a 16 MHz APB1 clock. It is an educational register-level implementation, not hardware-tested here. A production driver should additionally implement timeouts, error handling, interrupt-safe ring buffers and configurable baud rates.



### Write SPI baremetal driver for STM32 {M}

# STM32 SPI Bare-Metal Driver (Register Level)

Let's implement an SPI master driver for **STM32F411 (ARM Cortex-M4)** using direct register access in Embedded C.

We will not use HAL, LL or STM32Cube-generated peripheral initialization functions. We will use the CMSIS device header only for register definitions.

## 1. SPI configuration

| Parameter | Configuration |
|---|---|
| Microcontroller | STM32F411 |
| Peripheral | SPI1 |
| Mode | Master |
| Communication | Full-duplex |
| Data size | 8 bits |
| Bit order | MSB first |
| Clock polarity (CPOL) | 0 |
| Clock phase (CPHA) | 0 |
| SPI mode | Mode 0 |
| Slave selection | Software-controlled GPIO |
| Prescaler | 16 |
| Transfer mechanism | Polling |

## 2. Hardware connections

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 225" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="5" y="12" width="104" height="180" rx="6" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><rect x="241" y="12" width="104" height="180" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="57" y="33" font-size="10" text-anchor="middle" fill="currentColor">STM32F411</text><text x="57" y="49" font-size="10" text-anchor="middle" fill="currentColor">SPI1 Master</text><text x="293" y="33" font-size="10" text-anchor="middle" fill="currentColor">SPI Slave</text><path d="M109 75 H241" stroke="#d97706" stroke-width="2" fill="none"/><path d="M233 71 L241 75 L233 79" stroke="#d97706" stroke-width="2" fill="none"/><text x="77" y="79" font-size="10" text-anchor="middle" fill="currentColor">PA5</text><text x="276" y="79" font-size="10" text-anchor="middle" fill="currentColor">SCK</text><text x="175" y="70" font-size="10" text-anchor="middle" fill="currentColor">Clock</text><path d="M109 105 H241" stroke="#2563eb" stroke-width="2" fill="none"/><path d="M233 101 L241 105 L233 109" stroke="#2563eb" stroke-width="2" fill="none"/><text x="77" y="109" font-size="10" text-anchor="middle" fill="currentColor">PA7</text><text x="276" y="109" font-size="10" text-anchor="middle" fill="currentColor">MOSI</text><text x="175" y="100" font-size="10" text-anchor="middle" fill="currentColor">MOSI</text><path d="M109 135 H241" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M117 131 L109 135 L117 139" stroke="#16a34a" stroke-width="2" fill="none"/><text x="77" y="139" font-size="10" text-anchor="middle" fill="currentColor">PA6</text><text x="276" y="139" font-size="10" text-anchor="middle" fill="currentColor">MISO</text><text x="175" y="130" font-size="10" text-anchor="middle" fill="currentColor">MISO</text><path d="M109 165 H241" stroke="#9333ea" stroke-width="2" fill="none"/><path d="M233 161 L241 165 L233 169" stroke="#9333ea" stroke-width="2" fill="none"/><text x="77" y="169" font-size="10" text-anchor="middle" fill="currentColor">PA4</text><text x="276" y="169" font-size="10" text-anchor="middle" fill="currentColor">CS#</text><text x="175" y="160" font-size="10" text-anchor="middle" fill="currentColor">Chip select</text><path d="M57 192V208H293V192" stroke="#64748b" stroke-width="2" fill="none"/><text x="175" y="219" font-size="10" text-anchor="middle" fill="currentColor">Common ground</text></svg></div>

| STM32 pin | SPI signal | Configuration |
|---|---|---|
| PA4 | CS/NSS | GPIO output |
| PA5 | SCK | Alternate Function 5 |
| PA6 | MISO | Alternate Function 5 |
| PA7 | MOSI | Alternate Function 5 |

## 3. Important STM32 SPI registers

| Register | Purpose |
|---|---|
| `RCC_AHB1ENR` | Enable GPIOA clock |
| `RCC_APB2ENR` | Enable SPI1 clock |
| `GPIOA_MODER` | Configure GPIO mode |
| `GPIOA_AFRL` | Select alternate function |
| `GPIOA_BSRR` | Set/reset chip-select pin |
| `SPI_CR1` | Master, clock and SPI configuration |
| `SPI_CR2` | Interrupt, DMA and additional controls |
| `SPI_SR` | SPI status flags |
| `SPI_DR` | Transmit and receive data |

The SPI1 peripheral is connected to the APB2 bus.

## 4. Complete SPI bare-metal driver code

The following driver supports initialization, transmission, reception, full-duplex communication, chip selection and timeout handling.

#### spi.h

```c
#ifndef SPI_H
#define SPI_H

#include <stdint.h>
#include <stddef.h>

#define SPI_OK       0
#define SPI_TIMEOUT -1
#define SPI_ERROR   -2

void SPI1_Init(void);

int SPI1_Transfer(const uint8_t *tx,
                  uint8_t *rx,
                  size_t len);

#endif
```

#### spi.c

```c
#include "stm32f411xe.h"
#include "spi.h"

#define SPI_WAIT_LIMIT  100000U
#define SPI_CS_PIN      4U

/* Select SPI slave */
static void SPI_CS_Low(void)
{
    GPIOA->BSRR = (1U << (SPI_CS_PIN + 16U));
}

/* Deselect SPI slave */
static void SPI_CS_High(void)
{
    GPIOA->BSRR = (1U << SPI_CS_PIN);
}

/* Initialize SPI1 peripheral */
void SPI1_Init(void)
{
    /* 1. Enable GPIOA and SPI1 clocks */
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;
    RCC->APB2ENR |= RCC_APB2ENR_SPI1EN;

    /* Ensure peripheral clocks are enabled */
    (void)RCC->AHB1ENR;
    (void)RCC->APB2ENR;

    /* 2. Reset SPI1 peripheral */
    RCC->APB2RSTR |= RCC_APB2RSTR_SPI1RST;
    RCC->APB2RSTR &= ~RCC_APB2RSTR_SPI1RST;

    /* 3. Keep CS high before enabling GPIO output */
    SPI_CS_High();

    /* Configure PA4 as GPIO output */
    GPIOA->MODER &= ~(3U << (4U * 2U));
    GPIOA->MODER |=  (1U << (4U * 2U));

    /* 4. Configure PA5, PA6, PA7 as AF mode */
    for (uint32_t pin = 5; pin <= 7; pin++)
    {
        GPIOA->MODER &= ~(3U << (pin * 2U));
        GPIOA->MODER |=  (2U << (pin * 2U));

        /* Select alternate function AF5 */
        GPIOA->AFR[0] &= ~(0xFU << (pin * 4U));
        GPIOA->AFR[0] |=  (5U << (pin * 4U));
    }

    /* 5. Configure GPIO electrical properties */
    for (uint32_t pin = 4; pin <= 7; pin++)
    {
        /* Push-pull */
        GPIOA->OTYPER &= ~(1U << pin);

        /* High-speed GPIO */
        GPIOA->OSPEEDR &= ~(3U << (pin * 2U));
        GPIOA->OSPEEDR |=  (2U << (pin * 2U));

        /* No internal pull-up or pull-down */
        GPIOA->PUPDR &= ~(3U << (pin * 2U));
    }

    /* 6. Disable SPI before configuration */
    SPI1->CR1 = 0;
    SPI1->CR2 = 0;

    /* Master mode */
    SPI1->CR1 |= SPI_CR1_MSTR;

    /* Baud rate = APB2 clock / 16 */
    SPI1->CR1 |= (3U << 3);

    /* Software slave management */
    SPI1->CR1 |= SPI_CR1_SSM;
    SPI1->CR1 |= SPI_CR1_SSI;

    /*
     * CPOL     = 0
     * CPHA     = 0
     * DFF      = 0: 8-bit data
     * LSBFIRST = 0: MSB first
     * BIDIMODE = 0: Two-line communication
     * RXONLY   = 0: Full duplex
     */

    /* 7. Enable SPI peripheral */
    SPI1->CR1 |= SPI_CR1_SPE;
}

/* Wait for a status flag */
static int SPI1_Wait(uint32_t flag, uint32_t state)
{
    uint32_t timeout = SPI_WAIT_LIMIT;

    while (((SPI1->SR & flag) != 0U) != (state != 0U))
    {
        if (SPI1->SR & (SPI_SR_MODF | SPI_SR_OVR))
            return SPI_ERROR;

        if (--timeout == 0U)
            return SPI_TIMEOUT;
    }

    if (SPI1->SR & (SPI_SR_MODF | SPI_SR_OVR))
        return SPI_ERROR;

    return SPI_OK;
}

/* Transmit and receive one byte */
static int SPI1_TransferByte(uint8_t tx, uint8_t *rx)
{
    int ret;

    /* Wait until transmit buffer is empty */
    ret = SPI1_Wait(SPI_SR_TXE, 1);
    if (ret != SPI_OK)
        return ret;

    /* Write data into SPI data register */
    *(volatile uint8_t *)&SPI1->DR = tx;

    /* Wait until received data is available */
    ret = SPI1_Wait(SPI_SR_RXNE, 1);
    if (ret != SPI_OK)
        return ret;

    /* Read received data */
    *rx = *(volatile uint8_t *)&SPI1->DR;

    return SPI_OK;
}

/* Complete full-duplex SPI transaction */
int SPI1_Transfer(const uint8_t *tx,
                  uint8_t *rx,
                  size_t len)
{
    uint8_t received;
    int ret = SPI_OK;

    if (len == 0U)
        return SPI_OK;

    /* Select slave */
    SPI_CS_Low();

    for (size_t i = 0; i < len; i++)
    {
        /* Send dummy data during receive-only operation */
        uint8_t data = tx ? tx[i] : 0xFF;

        ret = SPI1_TransferByte(data, &received);

        if (ret != SPI_OK)
            goto error;

        if (rx != NULL)
            rx[i] = received;
    }

    /* Wait until transmit buffer is empty */
    ret = SPI1_Wait(SPI_SR_TXE, 1);
    if (ret != SPI_OK)
        goto error;

    /* Wait until physical transmission completes */
    ret = SPI1_Wait(SPI_SR_BSY, 0);
    if (ret != SPI_OK)
        goto error;

    /* Deselect slave */
    SPI_CS_High();

    return SPI_OK;

error:
    /* Abort transaction and recover peripheral */
    SPI_CS_High();
    SPI1_Init();

    return ret;
}
```

This implementation uses the STM32F411 register definitions provided by ST's CMSIS device header.

## 5. Application code — main.c

```c
#include "spi.h"

int main(void)
{
    uint8_t tx[] = {0xAA, 0xBB, 0xCC};
    uint8_t rx[3] = {0};

    SPI1_Init();

    /* Transmit and receive three bytes */
    int status = SPI1_Transfer(tx, rx, 3);

    if (status != SPI_OK)
    {
        /* Handle communication error */
    }

    while (1)
    {
    }
}
```

#### Transmit only

```c
uint8_t tx[] = {0x12, 0x34, 0x56};

SPI1_Transfer(tx, NULL, 3);
```

#### Receive only

```c
uint8_t rx[3];

SPI1_Transfer(NULL, rx, 3);
```

#### Full-duplex communication

```c
uint8_t tx[] = {0x12, 0x34};
uint8_t rx[2];

SPI1_Transfer(tx, rx, 2);
```

Even during receive-only communication, the SPI master needs to transmit dummy bytes to generate clock pulses.

## 6. Internal SPI hardware data flow

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 340" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="8" y="8" width="334" height="245" rx="10" fill="#64748b" fill-opacity=".05" stroke="#94a3b8"/><rect x="119" y="21" width="112" height="33" rx="6" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="175" y="41.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CPU / APB2</text><rect x="25" y="82" width="129" height="36" rx="6" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="89.5" y="104" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">TX Buffer (DR)</text><rect x="196" y="82" width="129" height="36" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="260.5" y="104" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">RX Buffer (DR)</text><rect x="65" y="156" width="220" height="43" rx="6" fill="#8b5cf6" fill-opacity=".10" stroke="#8b5cf6"/><text x="175" y="174.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">SPI Shift Register</text><text x="175" y="188.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">8-bit serial transfer</text><rect x="65" y="282" width="220" height="43" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="175" y="307.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">External SPI Slave</text><path d="M140 54V65H89V82M89 118V156M100 199V282" stroke="#2563eb" stroke-width="2" fill="none"/><path d="M260 156V118M260 82V65H210V54M250 282V199" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M175 199V282" stroke="#d97706" stroke-width="2" fill="none"/><text x="45" y="139" font-size="10" text-anchor="middle" fill="currentColor">TXE</text><text x="284" y="139" font-size="10" text-anchor="middle" fill="currentColor">RXNE</text><text x="78" y="266" font-size="10" text-anchor="middle" fill="currentColor">MOSI</text><text x="270" y="266" font-size="10" text-anchor="middle" fill="currentColor">MISO</text><text x="190" y="266" font-size="10" text-anchor="middle" fill="currentColor">SCK</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="9" text-anchor="middle" fill="white">0xAA</text><animateMotion path="M140 54 V65 H89 V118 V156 H100 V282" dur="3.5s" repeatCount="indefinite"/></g><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#16a34a"/><text y="3" font-size="9" text-anchor="middle" fill="white">0x55</text><animateMotion path="M250 282 V199 H260 V118 V65 H210 V54" dur="3.5s" repeatCount="indefinite"/></g><circle r="4" fill="#d97706"><animateMotion path="M175 199V282" dur=".65s" repeatCount="indefinite"/></circle></svg></div>

<span style="color:#2563eb">● Transmit data</span> · <span style="color:#16a34a">● Receive data</span> · <span style="color:#d97706">● Clock</span>

The CPU writes data into `SPI_DR`. The SPI hardware moves it into the shift register and transmits it bit by bit over MOSI. Simultaneously, the hardware receives bits over MISO and places the received byte into the receive buffer.

## 7. SPI driver execution flow

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0;text-align:center"><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">SPI1_Init()</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">CS = LOW</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Wait until TXE = 1</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Write data into SPI_DR</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Hardware generates 8 SCK pulses</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Wait until RXNE = 1</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Read data from SPI_DR</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Repeat for remaining bytes</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Wait until TXE = 1 and BSY = 0</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">CS = HIGH</div></div>

## 8. SPI_CR1 register explained

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 145" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="10" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="20" y="16" font-size="10" text-anchor="middle" fill="currentColor">15</text><text transform="translate(23 91) rotate(-90)" font-size="9" fill="currentColor">BIDIMODE</text><text x="20" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="30" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="40" y="16" font-size="10" text-anchor="middle" fill="currentColor">14</text><text transform="translate(43 91) rotate(-90)" font-size="9" fill="currentColor">BIDIOE</text><text x="40" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="50" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="60" y="16" font-size="10" text-anchor="middle" fill="currentColor">13</text><text transform="translate(63 91) rotate(-90)" font-size="9" fill="currentColor">CRCEN</text><text x="60" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="70" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="80" y="16" font-size="10" text-anchor="middle" fill="currentColor">12</text><text transform="translate(83 91) rotate(-90)" font-size="9" fill="currentColor">CRCNEXT</text><text x="80" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="90" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="100" y="16" font-size="10" text-anchor="middle" fill="currentColor">11</text><text transform="translate(103 91) rotate(-90)" font-size="9" fill="currentColor">DFF</text><text x="100" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="110" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="120" y="16" font-size="10" text-anchor="middle" fill="currentColor">10</text><text transform="translate(123 91) rotate(-90)" font-size="9" fill="currentColor">RXONLY</text><text x="120" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="130" y="25" width="20" height="73" fill="#16a34a20" stroke="#94a3b8" stroke-width=".6"/><text x="140" y="16" font-size="10" text-anchor="middle" fill="currentColor">9</text><text transform="translate(143 91) rotate(-90)" font-size="9" fill="currentColor">SSM</text><text x="140" y="113" font-size="10" text-anchor="middle" fill="#16a34a">1</text><rect x="150" y="25" width="20" height="73" fill="#16a34a20" stroke="#94a3b8" stroke-width=".6"/><text x="160" y="16" font-size="10" text-anchor="middle" fill="currentColor">8</text><text transform="translate(163 91) rotate(-90)" font-size="9" fill="currentColor">SSI</text><text x="160" y="113" font-size="10" text-anchor="middle" fill="#16a34a">1</text><rect x="170" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="180" y="16" font-size="10" text-anchor="middle" fill="currentColor">7</text><text transform="translate(183 91) rotate(-90)" font-size="9" fill="currentColor">LSBFIRST</text><text x="180" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="190" y="25" width="20" height="73" fill="#16a34a20" stroke="#94a3b8" stroke-width=".6"/><text x="200" y="16" font-size="10" text-anchor="middle" fill="currentColor">6</text><text transform="translate(203 91) rotate(-90)" font-size="9" fill="currentColor">SPE</text><text x="200" y="113" font-size="10" text-anchor="middle" fill="#16a34a">1</text><rect x="210" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="220" y="16" font-size="10" text-anchor="middle" fill="currentColor">5</text><text transform="translate(223 91) rotate(-90)" font-size="9" fill="currentColor">BR2</text><text x="220" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="230" y="25" width="20" height="73" fill="#16a34a20" stroke="#94a3b8" stroke-width=".6"/><text x="240" y="16" font-size="10" text-anchor="middle" fill="currentColor">4</text><text transform="translate(243 91) rotate(-90)" font-size="9" fill="currentColor">BR1</text><text x="240" y="113" font-size="10" text-anchor="middle" fill="#16a34a">1</text><rect x="250" y="25" width="20" height="73" fill="#16a34a20" stroke="#94a3b8" stroke-width=".6"/><text x="260" y="16" font-size="10" text-anchor="middle" fill="currentColor">3</text><text transform="translate(263 91) rotate(-90)" font-size="9" fill="currentColor">BR0</text><text x="260" y="113" font-size="10" text-anchor="middle" fill="#16a34a">1</text><rect x="270" y="25" width="20" height="73" fill="#16a34a20" stroke="#94a3b8" stroke-width=".6"/><text x="280" y="16" font-size="10" text-anchor="middle" fill="currentColor">2</text><text transform="translate(283 91) rotate(-90)" font-size="9" fill="currentColor">MSTR</text><text x="280" y="113" font-size="10" text-anchor="middle" fill="#16a34a">1</text><rect x="290" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="300" y="16" font-size="10" text-anchor="middle" fill="currentColor">1</text><text transform="translate(303 91) rotate(-90)" font-size="9" fill="currentColor">CPOL</text><text x="300" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><rect x="310" y="25" width="20" height="73" fill="#64748b09" stroke="#94a3b8" stroke-width=".6"/><text x="320" y="16" font-size="10" text-anchor="middle" fill="currentColor">0</text><text transform="translate(323 91) rotate(-90)" font-size="9" fill="currentColor">CPHA</text><text x="320" y="113" font-size="10" text-anchor="middle" fill="currentColor">0</text><text x="175" y="135" font-size="12" text-anchor="middle" fill="#16a34a">Configured CR1 value: 0x035C</text></svg></div>

| Bit | Name | Purpose |
|---:|---|---|
| 15 | BIDIMODE | Bidirectional mode |
| 14 | BIDIOE | Bidirectional output enable |
| 13 | CRCEN | Hardware CRC enable |
| 12 | CRCNEXT | Next transfer is CRC |
| 11 | DFF | 8-bit or 16-bit data |
| 10 | RXONLY | Receive-only mode |
| 9 | SSM | Software slave management |
| 8 | SSI | Internal slave select |
| 7 | LSBFIRST | Bit transmission order |
| 6 | SPE | SPI enable |
| 5:3 | BR | Baud-rate prescaler |
| 2 | MSTR | Master selection |
| 1 | CPOL | Clock polarity |
| 0 | CPHA | Clock phase |

## 9. SPI_SR register explained

| Bit | Flag | Description |
|---:|---|---|
| 0 | RXNE | Receive buffer not empty |
| 1 | TXE | Transmit buffer empty |
| 4 | CRCERR | CRC error |
| 5 | MODF | Mode fault |
| 6 | OVR | Receive overrun |
| 7 | BSY | SPI peripheral busy |
| 8 | FRE | Frame format error |

#### Difference between TXE and BSY

This is a very common interview question.

- **TXE = 1:** The transmit buffer is empty and ready for new data.
- **BSY = 1:** The SPI hardware is still performing a transfer.

TXE can become 1 while data is still being transmitted on the MOSI line. Therefore, checking TXE alone before releasing chip select is not sufficient.

## 10. SPI clock calculation

**SPI clock = APB2 clock / Prescaler**

<div data-stm32-spi-calc style="border:1px solid #94a3b8;border-radius:8px;padding:14px;margin:16px 0">
<strong>STM32 SPI clock calculator</strong>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin:12px 0"><label>APB2 peripheral clock (MHz)<br><input type="number" min="0" step="any" value="16" data-spi-clock style="width:140px;padding:6px;color:inherit;background:transparent;border:1px solid #94a3b8;border-radius:5px"></label><label>SPI baud-rate prescaler<br><select data-spi-prescale style="padding:6px;color:inherit;background:transparent;border:1px solid #94a3b8;border-radius:5px"><option value="2">2</option><option value="4">4</option><option value="8">8</option><option value="16" selected>16</option><option value="32">32</option><option value="64">64</option><option value="128">128</option><option value="256">256</option></select></label></div>
<div>SPI clock frequency: <strong data-spi-result style="color:#16a34a">1 MHz</strong></div><div>BR[2:0]: <strong data-spi-br>011</strong></div><div>Time to transfer one byte (ideal): <strong data-spi-time>8.000 µs</strong></div>
</div>
<script>
(function(){document.querySelectorAll('[data-stm32-spi-calc]').forEach(function(el){var c=el.querySelector('[data-spi-clock]'),p=el.querySelector('[data-spi-prescale]');function update(){var clk=Math.max(0,Number(c.value)||0),div=Number(p.value);el.querySelector('[data-spi-result]').textContent=(clk/div).toLocaleString('en-US',{maximumFractionDigits:6})+' MHz';el.querySelector('[data-spi-br]').textContent=(Math.log2(div)-1).toString(2).padStart(3,'0');el.querySelector('[data-spi-time]').textContent=clk>0?(8*div/clk).toFixed(3)+' µs':'—';}c.addEventListener('input',update);p.addEventListener('change',update);update();});})();
</script>

| BR[2:0] | Prescaler |
|---|---:|
| 000 | 2 |
| 001 | 4 |
| 010 | 8 |
| 011 | 16 |
| 100 | 32 |
| 101 | 64 |
| 110 | 128 |
| 111 | 256 |

## 11. SPI modes and timing diagram

<div data-stm32-spi-mode style="margin:16px 0"><div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" data-spi-mode-button="0" aria-pressed="true" style="border:1px solid #94a3b8;border-radius:5px;padding:8px;background:transparent;color:inherit;cursor:pointer">Mode 0</button><button type="button" data-spi-mode-button="1" aria-pressed="false" style="border:1px solid #94a3b8;border-radius:5px;padding:8px;background:transparent;color:inherit;cursor:pointer">Mode 1</button><button type="button" data-spi-mode-button="2" aria-pressed="false" style="border:1px solid #94a3b8;border-radius:5px;padding:8px;background:transparent;color:inherit;cursor:pointer">Mode 2</button><button type="button" data-spi-mode-button="3" aria-pressed="false" style="border:1px solid #94a3b8;border-radius:5px;padding:8px;background:transparent;color:inherit;cursor:pointer">Mode 3</button></div><div data-spi-mode-panel="0"><p>CPOL: <strong>0</strong> · CPHA: <strong>0</strong> · Sampling edge: <strong>Rising</strong></p><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 190" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><g font-size="10" fill="currentColor"><text x="3" y="31">CS</text><text x="3" y="79">SCK</text><text x="3" y="134">MOSI</text></g><path d="M35 15H42V34H330V15H345" stroke="#9333ea" stroke-width="2" fill="none"/><path d="M35 87 H49 V60 H65 V87 H83 V60 H99 V87 H117 V60 H133 V87 H151 V60 H167 V87 H185 V60 H201 V87 H219 V60 H235 V87 H253 V60 H269 V87 H287 V60 H303 V87 H321 H345" stroke="#d97706" stroke-width="2" fill="none"/><path d="M49 119 L55 109 H77 L83 119 L77 139 H55 L49 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="66" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M49 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M83 119 L89 109 H111 L117 119 L111 139 H89 L83 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="100" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M83 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M117 119 L123 109 H145 L151 119 L145 139 H123 L117 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="134" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M117 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M151 119 L157 109 H179 L185 119 L179 139 H157 L151 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="168" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M151 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M185 119 L191 109 H213 L219 119 L213 139 H191 L185 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="202" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M185 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M219 119 L225 109 H247 L253 119 L247 139 H225 L219 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="236" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M219 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M253 119 L259 109 H281 L287 119 L281 139 H259 L253 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="270" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M253 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M287 119 L293 109 H315 L321 119 L315 139 H293 L287 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="304" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M287 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><text x="175" y="166" font-size="10" text-anchor="middle" fill="currentColor">0xAA = 10101010 (MSB first)</text><text x="175" y="184" font-size="10" text-anchor="middle" fill="#16a34a">Green dashed lines: sampling edges</text></svg></div></div><div data-spi-mode-panel="1" style="display:none"><p>CPOL: <strong>0</strong> · CPHA: <strong>1</strong> · Sampling edge: <strong>Falling</strong></p><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 190" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><g font-size="10" fill="currentColor"><text x="3" y="31">CS</text><text x="3" y="79">SCK</text><text x="3" y="134">MOSI</text></g><path d="M35 15H42V34H330V15H345" stroke="#9333ea" stroke-width="2" fill="none"/><path d="M35 87 H49 V60 H65 V87 H83 V60 H99 V87 H117 V60 H133 V87 H151 V60 H167 V87 H185 V60 H201 V87 H219 V60 H235 V87 H253 V60 H269 V87 H287 V60 H303 V87 H321 H345" stroke="#d97706" stroke-width="2" fill="none"/><path d="M49 119 L55 109 H77 L83 119 L77 139 H55 L49 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="66" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M65 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M83 119 L89 109 H111 L117 119 L111 139 H89 L83 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="100" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M99 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M117 119 L123 109 H145 L151 119 L145 139 H123 L117 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="134" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M133 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M151 119 L157 109 H179 L185 119 L179 139 H157 L151 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="168" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M167 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M185 119 L191 109 H213 L219 119 L213 139 H191 L185 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="202" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M201 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M219 119 L225 109 H247 L253 119 L247 139 H225 L219 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="236" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M235 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M253 119 L259 109 H281 L287 119 L281 139 H259 L253 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="270" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M269 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M287 119 L293 109 H315 L321 119 L315 139 H293 L287 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="304" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M303 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><text x="175" y="166" font-size="10" text-anchor="middle" fill="currentColor">0xAA = 10101010 (MSB first)</text><text x="175" y="184" font-size="10" text-anchor="middle" fill="#16a34a">Green dashed lines: sampling edges</text></svg></div></div><div data-spi-mode-panel="2" style="display:none"><p>CPOL: <strong>1</strong> · CPHA: <strong>0</strong> · Sampling edge: <strong>Falling</strong></p><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 190" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><g font-size="10" fill="currentColor"><text x="3" y="31">CS</text><text x="3" y="79">SCK</text><text x="3" y="134">MOSI</text></g><path d="M35 15H42V34H330V15H345" stroke="#9333ea" stroke-width="2" fill="none"/><path d="M35 60 H49 V87 H65 V60 H83 V87 H99 V60 H117 V87 H133 V60 H151 V87 H167 V60 H185 V87 H201 V60 H219 V87 H235 V60 H253 V87 H269 V60 H287 V87 H303 V60 H321 H345" stroke="#d97706" stroke-width="2" fill="none"/><path d="M49 119 L55 109 H77 L83 119 L77 139 H55 L49 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="66" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M49 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M83 119 L89 109 H111 L117 119 L111 139 H89 L83 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="100" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M83 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M117 119 L123 109 H145 L151 119 L145 139 H123 L117 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="134" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M117 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M151 119 L157 109 H179 L185 119 L179 139 H157 L151 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="168" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M151 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M185 119 L191 109 H213 L219 119 L213 139 H191 L185 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="202" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M185 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M219 119 L225 109 H247 L253 119 L247 139 H225 L219 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="236" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M219 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M253 119 L259 109 H281 L287 119 L281 139 H259 L253 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="270" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M253 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M287 119 L293 109 H315 L321 119 L315 139 H293 L287 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="304" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M287 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><text x="175" y="166" font-size="10" text-anchor="middle" fill="currentColor">0xAA = 10101010 (MSB first)</text><text x="175" y="184" font-size="10" text-anchor="middle" fill="#16a34a">Green dashed lines: sampling edges</text></svg></div></div><div data-spi-mode-panel="3" style="display:none"><p>CPOL: <strong>1</strong> · CPHA: <strong>1</strong> · Sampling edge: <strong>Rising</strong></p><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 190" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><g font-size="10" fill="currentColor"><text x="3" y="31">CS</text><text x="3" y="79">SCK</text><text x="3" y="134">MOSI</text></g><path d="M35 15H42V34H330V15H345" stroke="#9333ea" stroke-width="2" fill="none"/><path d="M35 60 H49 V87 H65 V60 H83 V87 H99 V60 H117 V87 H133 V60 H151 V87 H167 V60 H185 V87 H201 V60 H219 V87 H235 V60 H253 V87 H269 V60 H287 V87 H303 V60 H321 H345" stroke="#d97706" stroke-width="2" fill="none"/><path d="M49 119 L55 109 H77 L83 119 L77 139 H55 L49 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="66" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M65 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M83 119 L89 109 H111 L117 119 L111 139 H89 L83 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="100" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M99 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M117 119 L123 109 H145 L151 119 L145 139 H123 L117 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="134" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M133 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M151 119 L157 109 H179 L185 119 L179 139 H157 L151 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="168" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M167 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M185 119 L191 109 H213 L219 119 L213 139 H191 L185 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="202" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M201 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M219 119 L225 109 H247 L253 119 L247 139 H225 L219 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="236" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M235 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M253 119 L259 109 H281 L287 119 L281 139 H259 L253 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="270" y="128" font-size="10" text-anchor="middle" fill="currentColor">1</text><path d="M269 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><path d="M287 119 L293 109 H315 L321 119 L315 139 H293 L287 119" stroke="#2563eb" stroke-width="1" fill="#2563eb" fill-opacity=".1"/><text x="304" y="128" font-size="10" text-anchor="middle" fill="currentColor">0</text><path d="M303 45V145" stroke="#16a34a" stroke-dasharray="3 3" stroke-width="1.3" opacity=".75"/><text x="175" y="166" font-size="10" text-anchor="middle" fill="currentColor">0xAA = 10101010 (MSB first)</text><text x="175" y="184" font-size="10" text-anchor="middle" fill="#16a34a">Green dashed lines: sampling edges</text></svg></div></div></div>
<script>
(function(){document.querySelectorAll('[data-stm32-spi-mode]').forEach(function(el){el.querySelectorAll('[data-spi-mode-button]').forEach(function(btn){btn.addEventListener('click',function(){var n=btn.getAttribute('data-spi-mode-button');el.querySelectorAll('[data-spi-mode-panel]').forEach(function(p){p.style.display=p.getAttribute('data-spi-mode-panel')===n?'':'none';});el.querySelectorAll('[data-spi-mode-button]').forEach(function(b){b.setAttribute('aria-pressed',String(b===btn));});});});});})();
</script>

*Illustrative clock and data timing; actual setup and hold intervals depend on hardware.*

To configure SPI mode 3 instead of mode 0, set the following bits before enabling SPI:

```c
SPI1->CR1 |= SPI_CR1_CPOL;
SPI1->CR1 |= SPI_CR1_CPHA;
```

| SPI mode | CPOL | CPHA | Sampling edge |
|---|---:|---:|---|
| Mode 0 | 0 | 0 | Rising |
| Mode 1 | 0 | 1 | Falling |
| Mode 2 | 1 | 0 | Falling |
| Mode 3 | 1 | 1 | Rising |

## 12. Practical example — read SPI Flash JEDEC ID

Suppose an SPI NOR flash supports command `0x9F` to read its manufacturer and device identification.

```c
uint8_t tx[4] = {0x9F, 0xFF, 0xFF, 0xFF};
uint8_t rx[4];

if (SPI1_Transfer(tx, rx, 4) == SPI_OK)
{
    uint8_t manufacturer = rx[1];
    uint8_t memory_type  = rx[2];
    uint8_t capacity     = rx[3];
}
```

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 200" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="8" y="10" width="112" height="35" rx="6" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="64" y="31.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">STM32</text><rect x="230" y="10" width="112" height="35" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="286" y="31.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">SPI Flash</text><path d="M64 45V177M286 45V177" stroke="#94a3b8" stroke-dasharray="3 3"/><text x="175" y="64" font-size="10" text-anchor="middle" fill="currentColor">Read ID command</text><text x="175" y="113" font-size="10" text-anchor="middle" fill="currentColor">Dummy bytes / clocks</text><text x="175" y="162" font-size="10" text-anchor="middle" fill="currentColor">Manufacturer / Type / Capacity</text><path d="M64 78H286L279 72M286 78L279 84" stroke="#2563eb" stroke-width="2" fill="none"/><path d="M64 126H286L279 120M286 126L279 132" stroke="#2563eb" stroke-width="2" fill="none"/><path d="M286 177H64L71 171M64 177L71 183" stroke="#16a34a" stroke-width="2" fill="none"/><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="9" text-anchor="middle" fill="white">9F</text><animateMotion path="M64 78H286" dur="3s" repeatCount="indefinite"/></g><g><rect x="-29" y="-8" width="58" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="9" text-anchor="middle" fill="white">FF FF FF</text><animateMotion path="M64 126H286" dur="3s" repeatCount="indefinite"/></g><g><rect x="-29" y="-8" width="58" height="16" rx="4" fill="#16a34a"/><text y="3" font-size="9" text-anchor="middle" fill="white">EF 40 17</text><animateMotion path="M286 177H64" dur="3s" repeatCount="indefinite"/></g></svg></div>

*Illustrative JEDEC ID: EF 40 17*

CS must remain low throughout the command and response transaction. The actual response depends on the connected flash chip.

## 13. Multiple SPI slave connections

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 265" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="95" y="5" width="160" height="44" rx="6" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="175" y="24" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">STM32 SPI1 Master</text><text x="175" y="38" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">SCK / MOSI / MISO</text><path d="M142 49V72 M30 72H320 M40 72V183 M153 72V183 M266 72V183" stroke="#d97706" stroke-width="1.7" fill="none"/><text x="18" y="68" font-size="9" text-anchor="middle" fill="#d97706">SCK</text><path d="M175 49V92 M30 92H320 M54 92V183 M167 92V183 M280 92V183" stroke="#2563eb" stroke-width="1.7" fill="none"/><text x="18" y="88" font-size="9" text-anchor="middle" fill="#2563eb">MOSI</text><path d="M208 49V112 M30 112H320 M68 112V183 M181 112V183 M294 112V183" stroke="#16a34a" stroke-width="1.7" fill="none"/><text x="18" y="108" font-size="9" text-anchor="middle" fill="#16a34a">MISO</text><g stroke="#9333ea" fill="none" stroke-width="1.5" stroke-dasharray="4 3"><path d="M95 33H12V165H85V183"/><path d="M235 49V148H198V183"/><path d="M255 33H338V165H311V183"/></g><rect x="5" y="183" width="110" height="66" rx="6" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="60" y="206" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CS1 (PA4)</text><text x="60" y="220" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Flash</text><text x="60" y="234" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">SPI Slave</text><rect x="118" y="183" width="110" height="66" rx="6" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="173" y="206" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CS2 (PB0)</text><text x="173" y="220" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Display</text><text x="173" y="234" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">SPI Slave</text><rect x="231" y="183" width="110" height="66" rx="6" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="286" y="206" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CS3 (PB1)</text><text x="286" y="220" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Sensor</text><text x="286" y="234" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">SPI Slave</text></svg></div>

All slaves share SCK, MOSI and MISO. Each slave has a separate chip-select GPIO.

```c
/* Select flash connected to PA4 */
GPIOA->BSRR = (1U << 20);

/* Deselect flash */
GPIOA->BSRR = (1U << 4);

/* Select display connected to PB0 */
GPIOB->BSRR = (1U << 16);

/* Deselect display */
GPIOB->BSRR = (1U << 0);
```

GPIOB must also be clock-enabled and configured as an output for these additional chip-select pins. The main driver above uses PA4; a multi-slave driver should accept the chip-select port and pin as parameters.

Unselected slaves must keep their MISO outputs in a high-impedance state to prevent bus contention.

## 14. Polling vs interrupt vs DMA-based SPI driver

| Feature | Polling | Interrupt | DMA |
|---|---|---|---|
| CPU utilization | High | Medium | Low |
| Implementation | Simple | Moderate | Complex |
| Blocking | Usually yes | Can be non-blocking | Can be non-blocking |
| Large data transfers | Inefficient | Moderate | Excellent |
| Use case | Small sensor commands | Asynchronous communication | Displays, flash, audio |
| Important registers | SR, DR | CR2, SR, DR | CR2, DMA registers |

For interrupt-based SPI:

```c
/* Enable TX empty interrupt */
SPI1->CR2 |= SPI_CR2_TXEIE;

/* Enable RX not empty interrupt */
SPI1->CR2 |= SPI_CR2_RXNEIE;

NVIC_EnableIRQ(SPI1_IRQn);
```

For DMA-based SPI:

```c
/* Enable SPI transmit DMA requests */
SPI1->CR2 |= SPI_CR2_TXDMAEN;

/* Enable SPI receive DMA requests */
SPI1->CR2 |= SPI_CR2_RXDMAEN;
```

These are only the interrupt and DMA request enable steps. A complete implementation also requires interrupt handlers or DMA stream configuration, buffer management and completion handling.

## 15. Important SPI driver interview questions

| Question | Answer |
|---|---|
| Why enable RCC clocks? | To provide clocks to GPIO and SPI peripherals. |
| Why configure AF5? | To connect GPIO pins to SPI1 hardware. |
| Why set MSTR? | To configure SPI as master. |
| Why set SSM and SSI? | To manage internal NSS through software and prevent master mode fault from a low internal NSS. |
| Why use BSRR instead of ODR? | BSRR allows atomic GPIO set/reset operations. |
| Why use volatile registers? | Hardware register values can change independently of software. |
| Who generates SCK? | SPI master. |
| Why wait for TXE? | To ensure the transmit buffer can accept new data. |
| Why wait for RXNE? | To ensure received data is available. |
| Why wait for BSY to clear? | To ensure physical transmission has completed. |
| Why transmit dummy bytes? | To generate clock pulses for receiving data. |
| What is an overrun error? | New data arrives before previous received data is read. |
| How to clear OVR? | Read SPI_DR followed by SPI_SR. |
| What is MODF? | Master mode fault, commonly associated with NSS configuration. |
| Why use timeout? | To prevent indefinite blocking if expected hardware flags never arrive. |
| Does SPI provide ACK/NACK? | No, not natively. |
| Does SPI provide slave addressing? | No, slaves are typically selected using CS. |
| Can SPI transmit and receive simultaneously? | Yes, in full-duplex mode. |
| Why use DMA? | To transfer large amounts of data with reduced CPU involvement. |
| How to debug SPI? | Check RCC, GPIO alternate functions, CR1, SR, CS and signals using a logic analyzer. |

## 16. Important SPI register addresses — STM32F411

| Register | Physical address |
|---|---|
| GPIOA base | `0x40020000` |
| RCC base | `0x40023800` |
| SPI1 base | `0x40013000` |
| SPI1_CR1 | `0x40013000` |
| SPI1_CR2 | `0x40013004` |
| SPI1_SR | `0x40013008` |
| SPI1_DR | `0x4001300C` |

Even without the CMSIS header, these registers can be accessed directly:

```c
#define SPI1_CR1 \
    (*(volatile uint32_t *)0x40013000U)

#define SPI1_SR \
    (*(volatile uint32_t *)0x40013008U)

#define SPI1_DR \
    (*(volatile uint32_t *)0x4001300CU)
```

## 17. How to test the SPI driver without a slave?

Perform a **loopback test** by connecting PA7 (MOSI) directly to PA6 (MISO), with no external device driving those lines.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 350 145" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="65" y="10" width="165" height="125" rx="6" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="147" y="32" font-size="10" text-anchor="middle" fill="currentColor">STM32F411</text><text x="175" y="66" font-size="10" text-anchor="middle" fill="currentColor">PA7 / MOSI</text><text x="175" y="112" font-size="10" text-anchor="middle" fill="currentColor">PA6 / MISO</text><path d="M230 62H295V108H230L237 102M230 108L237 114" stroke="#16a34a" stroke-width="2.5" fill="none"/><text x="263" y="53" font-size="10" text-anchor="middle" fill="#16a34a">Jumper</text><text x="263" y="128" font-size="10" text-anchor="middle" fill="currentColor">0xA5</text></svg></div>

```c
uint8_t tx = 0xA5;
uint8_t rx = 0;

SPI1_Init();

int ret = SPI1_Transfer(&tx, &rx, 1);

if (ret == SPI_OK && rx == tx)
{
    /* SPI loopback test passed */
}
else
{
    /* SPI loopback test failed */
}
```

**Expected result:** TX = `0xA5`, RX = `0xA5`.

## 18. Quick interview revision

```text
Enable RCC clocks
        ↓
Configure GPIO alternate functions
        ↓
Configure SPI_CR1 and SPI_CR2
        ↓
Enable SPI
        ↓
Assert chip select
        ↓
Wait for TXE
        ↓
Write SPI_DR
        ↓
Wait for RXNE
        ↓
Read SPI_DR
        ↓
Wait for TXE and BSY = 0
        ↓
Deassert chip select
```

**Reference:** [STM32F411 Reference Manual — RM0383](https://www.st.com/resource/en/reference_manual/rm0383-stm32f411xce-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)

**Implementation note:** This driver targets STM32F411 in polling mode, without HAL, LL or an RTOS. It assumes exclusive ownership of SPI1 and an existing CMSIS startup and linker configuration. The timeout is iteration-based, not calibrated in milliseconds. The code has not been compiled or tested on physical hardware.


### Write baremetal driver for I2C driver for STM32 {M}

# Bare-metal I2C driver for STM32

Let's implement an **I2C master driver for STM32F407 using direct register programming**, without HAL, LL or RTOS.

We will implement:

- GPIO and I2C peripheral initialization.
- START, repeated START and STOP conditions.
- Slave address transmission.
- Single-byte and multiple-byte register writes.
- Single-byte and multiple-byte register reads.
- ACK/NACK, timeout and error handling.

We will use CMSIS device headers only for register definitions.

## 1. Hardware configuration

| Parameter | Configuration |
|---|---|
| Microcontroller | STM32F407 |
| Peripheral | I2C1 |
| SCL | PB6 |
| SDA | PB7 |
| Alternate function | AF4 |
| APB1 clock | 42 MHz |
| I2C speed | 100 kHz |
| Addressing | 7-bit |
| Transfer method | Polling |
| GPIO mode | Alternate function, open-drain |

#### Hardware connection

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 245" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img" aria-label="STM32 I2C1 connected to MPU6050"><rect x="6" y="66" width="100" height="130" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".09"/><rect x="234" y="66" width="100" height="130" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".09"/><text x="56" y="87" text-anchor="middle" font-size="12" fill="#3b82f6">STM32F407</text><text x="56" y="103" text-anchor="middle" font-size="10" fill="currentColor">I2C1 Master</text><text x="284" y="87" text-anchor="middle" font-size="12" fill="#16a34a">MPU6050</text><text x="284" y="103" text-anchor="middle" font-size="10" fill="currentColor">Slave: 0x68</text><path d="M106 120 H234" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M106 156 H234" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M106 184 H234" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M135 26 H205" stroke="#d97706" stroke-width="2" fill="none"/><text x="170" y="16" text-anchor="middle" font-size="11" fill="#d97706">3.3 V</text><path d="M145 26 V43 l-5 5 10 6 -10 6 10 6 -10 6 5 5 V120" stroke="#d97706" stroke-width="2" fill="none"/><path d="M195 26 V43 l-5 5 10 6 -10 6 10 6 -10 6 5 5 V114 M195 126 V156" stroke="#d97706" stroke-width="2" fill="none"/><circle cx="145" cy="120" r="3" fill="#3b82f6"/><circle cx="195" cy="156" r="3" fill="#16a34a"/><text x="120" y="57" text-anchor="middle" font-size="9" fill="currentColor">4.7kΩ</text><text x="220" y="57" text-anchor="middle" font-size="9" fill="currentColor">4.7kΩ</text><text x="90" y="123" text-anchor="middle" font-size="10" fill="currentColor">PB6</text><text x="90" y="159" text-anchor="middle" font-size="10" fill="currentColor">PB7</text><text x="90" y="187" text-anchor="middle" font-size="10" fill="currentColor">GND</text><text x="250" y="123" text-anchor="middle" font-size="10" fill="currentColor">SCL</text><text x="250" y="159" text-anchor="middle" font-size="10" fill="currentColor">SDA</text><text x="250" y="187" text-anchor="middle" font-size="10" fill="currentColor">GND</text><text x="170" y="112" text-anchor="middle" font-size="10" fill="#3b82f6">SCL</text><text x="170" y="148" text-anchor="middle" font-size="10" fill="#16a34a">SDA</text><text x="170" y="222" text-anchor="middle" font-size="11" fill="currentColor">External pull-up resistors</text></svg></div>

Both SDA and SCL are open-drain signals. External pull-up resistors pull the lines HIGH when no device drives them LOW. A typical starting value is 4.7 kΩ.

## 2. Important STM32 I2C registers

| Register | Purpose |
|---|---|
| `RCC_AHB1ENR` | Enable GPIO clock |
| `RCC_APB1ENR` | Enable I2C peripheral clock |
| `GPIO_MODER` | Configure alternate function |
| `GPIO_OTYPER` | Configure open-drain |
| `GPIO_AFRL` | Select AF4 |
| `I2C_CR1` | START, STOP, ACK, peripheral enable |
| `I2C_CR2` | Peripheral input clock and interrupt configuration |
| `I2C_SR1` | Transfer status and error flags |
| `I2C_SR2` | BUSY, master and transmitter status |
| `I2C_DR` | Transmit/receive data |
| `I2C_CCR` | Configure SCL frequency |
| `I2C_TRISE` | Configure maximum rise time |

#### Important status flags

| Flag | Meaning |
|---|---|
| `SB` | START condition generated |
| `ADDR` | Slave address acknowledged |
| `TXE` | Transmit data register empty |
| `RXNE` | Receive data register not empty |
| `BTF` | Byte transfer finished |
| `BUSY` | I2C bus busy |
| `AF` | Acknowledge failure |
| `BERR` | Bus error |
| `ARLO` | Arbitration lost |
| `OVR` | Overrun/underrun |

## 3. Live internal I2C hardware data flow

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 285" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img" aria-label="Animated CPU to I2C slave data flow"><rect x="4" y="5" width="236" height="238" rx="8" stroke="#94a3b8" stroke-dasharray="5 3" fill="none"/><text x="122" y="23" text-anchor="middle" font-size="11" fill="currentColor">STM32F407</text><rect x="20" y="33" width="204" height="33" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".09"/><text x="122" y="53" text-anchor="middle" font-size="11" fill="currentColor">CPU / Bare-metal driver</text><rect x="20" y="88" width="204" height="34" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".09"/><text x="122" y="108" text-anchor="middle" font-size="11" fill="currentColor">APB1 bus → I2C_DR</text><rect x="20" y="144" width="204" height="35" rx="6" stroke="#8b5cf6" fill="#8b5cf6" fill-opacity=".09"/><text x="122" y="158" text-anchor="middle" font-size="11" fill="currentColor">I2C shift register</text><text x="122" y="171" text-anchor="middle" font-size="9" fill="currentColor">Parallel to serial conversion</text><rect x="20" y="201" width="204" height="30" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".09"/><text x="122" y="220" text-anchor="middle" font-size="11" fill="currentColor">GPIO PB6 / PB7</text><rect x="255" y="181" width="81" height="64" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".09"/><text x="295" y="199" text-anchor="middle" font-size="11" fill="currentColor">Slave</text><text x="295" y="215" text-anchor="middle" font-size="11" fill="currentColor">0x68</text><text x="295" y="232" text-anchor="middle" font-size="10" fill="currentColor">Register</text><path d="M122 66 V88 M122 122 V144 M122 179 V201" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M224 211 H255" stroke="#3b82f6" stroke-width="2" fill="none"/><path d="M224 222 H255" stroke="#16a34a" stroke-width="2" fill="none"/><text x="239" y="205" text-anchor="middle" font-size="8" fill="currentColor">SCL</text><text x="239" y="235" text-anchor="middle" font-size="8" fill="currentColor">SDA</text><circle r="5" fill="#3b82f6"><animateMotion path="M122 49 V216 H295" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;1;0" dur="4s" repeatCount="indefinite"/></circle><circle r="5" fill="#16a34a"><animateMotion path="M295 216 H122 V49" begin="2s" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;1;0" begin="2s" dur="4s" repeatCount="indefinite"/></circle><text x="170" y="266" text-anchor="middle" font-size="10" fill="currentColor">START → 0xD0 → ACK → DATA</text><text x="170" y="281" text-anchor="middle" font-size="9" fill="currentColor">Illustrative hardware data flow</text></svg></div>

The CPU writes a byte into `I2C_DR`. The I2C hardware moves the byte into its internal shift register and generates the necessary SCL and SDA signals automatically. The CPU does not need to toggle the GPIO pins manually.

## 4. Complete bare-metal I2C driver

#### File 1: `i2c_driver.h`

```c
#ifndef I2C_DRIVER_H
#define I2C_DRIVER_H

#include <stdint.h>

typedef enum
{
    I2C_OK = 0,
    I2C_TIMEOUT = -1,
    I2C_NACK = -2,
    I2C_BUS_ERROR = -3,
    I2C_ARB_LOST = -4,
    I2C_INVALID_ARG = -5
} I2C_Status;

void I2C1_Init(void);

I2C_Status I2C1_WriteReg(uint8_t slave,
                        uint8_t reg,
                        const uint8_t *data,
                        uint32_t len);

I2C_Status I2C1_ReadReg(uint8_t slave,
                       uint8_t reg,
                       uint8_t *data,
                       uint32_t len);

#endif
```

#### File 2: `i2c_driver.c`

#### Step 1: Initialize GPIO and I2C peripheral

```c
#include "stm32f407xx.h"
#include "i2c_driver.h"

#define I2C_WAIT_LIMIT 100000U

#define I2C_ERROR_FLAGS (I2C_SR1_AF   | \
                         I2C_SR1_BERR | \
                         I2C_SR1_ARLO | \
                         I2C_SR1_OVR)

static void I2C1_ConfigPeripheral(void)
{
    // Reset I2C1 peripheral
    RCC->APB1RSTR |= RCC_APB1RSTR_I2C1RST;
    RCC->APB1RSTR &= ~RCC_APB1RSTR_I2C1RST;

    // Disable peripheral before configuration
    I2C1->CR1 = 0;

    // APB1 peripheral clock = 42 MHz
    I2C1->CR2 = 42;

    // Standard mode: SCL = 100 kHz
    I2C1->CCR = 210;

    // Maximum rise time configuration
    I2C1->TRISE = 43;

    // Required reserved bit configuration
    I2C1->OAR1 = (1U << 14);

    // Enable I2C peripheral
    I2C1->CR1 = I2C_CR1_PE | I2C_CR1_ACK;
}

void I2C1_Init(void)
{
    // Enable GPIOB clock
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOBEN;
    (void)RCC->AHB1ENR;

    // Enable I2C1 clock
    RCC->APB1ENR |= RCC_APB1ENR_I2C1EN;
    (void)RCC->APB1ENR;

    // PB6 and PB7: Alternate function mode
    GPIOB->MODER &= ~((3U << 12) |
                      (3U << 14));

    GPIOB->MODER |= ((2U << 12) |
                     (2U << 14));

    // Configure open-drain output
    GPIOB->OTYPER |= (1U << 6) | (1U << 7);

    // Configure high-speed GPIO
    GPIOB->OSPEEDR |= (3U << 12) |
                     (3U << 14);

    // Disable internal pull-up/down
    // External pull-up resistors are used
    GPIOB->PUPDR &= ~((3U << 12) |
                      (3U << 14));

    // Select AF4 for PB6 and PB7
    GPIOB->AFR[0] &= ~((0xFU << 24) |
                       (0xFU << 28));

    GPIOB->AFR[0] |= ((4U << 24) |
                      (4U << 28));

    I2C1_ConfigPeripheral();
}
```

#### How are CCR and TRISE calculated?

For standard-mode I2C:

**CCR = F(PCLK1) / (2 × F(SCL))**

**CCR = 42000000 / (2 × 100000) = 210**

For standard mode, the maximum specified rise time is 1000 ns.

**TRISE = 42 + 1 = 43**

#### Interactive I2C clock calculator

<div data-stm32-i2c-calc style="border:1px solid #94a3b8;border-radius:8px;padding:16px;margin:16px 0"><label>APB1 clock (MHz) <select data-pclk><option>16</option><option>21</option><option selected>42</option></select></label> <label>I2C clock speed <select data-speed><option value="100">100 kHz</option><option value="400">400 kHz</option></select></label><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><div style="flex:1;border:1px solid #94a3b8;border-radius:6px;padding:10px">CR2.FREQ<br><strong data-freq>42</strong></div><div style="flex:1;border:1px solid #94a3b8;border-radius:6px;padding:10px">CCR value<br><strong data-ccr>210</strong></div><div style="flex:1;border:1px solid #94a3b8;border-radius:6px;padding:10px">TRISE<br><strong data-trise>43</strong></div></div><pre data-code>I2C1-&gt;CR2 = 42;
I2C1-&gt;CCR = 210;
I2C1-&gt;TRISE = 43;</pre><p data-note>Actual nominal SCL: 100.00 kHz. Standard mode.</p></div>

#### Step 2: Wait for status flags and handle errors

```c
static I2C_Status I2C1_WaitFlag(uint32_t flag)
{
    uint32_t timeout = I2C_WAIT_LIMIT;

    while (timeout--)
    {
        uint32_t sr = I2C1->SR1;

        if (sr & I2C_SR1_ARLO)
            return I2C_ARB_LOST;

        if (sr & (I2C_SR1_BERR | I2C_SR1_OVR))
            return I2C_BUS_ERROR;

        if (sr & I2C_SR1_AF)
            return I2C_NACK;

        if (sr & flag)
            return I2C_OK;
    }

    return I2C_TIMEOUT;
}

static I2C_Status I2C1_WaitBusFree(void)
{
    uint32_t timeout = I2C_WAIT_LIMIT;

    while (timeout--)
    {
        if (!(I2C1->SR2 & I2C_SR2_BUSY))
            return I2C_OK;
    }

    return I2C_TIMEOUT;
}
```

Without timeout handling, the CPU could remain stuck forever when a slave is disconnected or does not respond.

#### Step 3: Generate START condition

```c
static I2C_Status I2C1_Start(void)
{
    // Generate START or repeated START
    I2C1->CR1 |= I2C_CR1_START;

    // Wait until START is generated
    return I2C1_WaitFlag(I2C_SR1_SB);
}
```

The hardware generates a START condition by pulling SDA LOW while SCL is HIGH.

#### Step 4: Send slave address

```c
static I2C_Status I2C1_SendAddress(uint8_t address,
                                  uint8_t read)
{
    // Shift 7-bit address and append R/W bit
    I2C1->DR = (address << 1) | (read & 1U);

    // Wait for slave acknowledgement
    return I2C1_WaitFlag(I2C_SR1_ADDR);
}

static void I2C1_ClearADDR(void)
{
    // ADDR is cleared by reading SR1 then SR2
    (void)I2C1->SR1;
    (void)I2C1->SR2;
}
```

For slave address `0x68`:

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div>Write address: 0xD0</div><div style="display:flex;gap:4px;margin:6px 0 12px"><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>1</strong><div style="font-size:11px">A6</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>1</strong><div style="font-size:11px">A5</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A4</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>1</strong><div style="font-size:11px">A3</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A2</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A1</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A0</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#16a34a20"><strong>0</strong><div style="font-size:11px">W</div></div></div><div>Read address: 0xD1</div><div style="display:flex;gap:4px;margin:6px 0 12px"><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>1</strong><div style="font-size:11px">A6</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>1</strong><div style="font-size:11px">A5</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A4</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>1</strong><div style="font-size:11px">A3</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A2</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A1</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#3b82f620"><strong>0</strong><div style="font-size:11px">A0</div></div><div style="flex:1;text-align:center;padding:7px;border-radius:5px;background:#16a34a20"><strong>1</strong><div style="font-size:11px">R</div></div></div></div>

#### Step 5: Transmit one byte

```c
static I2C_Status I2C1_WriteByte(uint8_t data)
{
    I2C_Status ret;

    // Wait until data register is empty
    ret = I2C1_WaitFlag(I2C_SR1_TXE);

    if (ret != I2C_OK)
        return ret;

    // Write data into transmit register
    I2C1->DR = data;

    // Wait until byte transmission completes
    return I2C1_WaitFlag(I2C_SR1_BTF);
}
```

#### Step 6: Generate STOP and handle failed transfers

```c
static void I2C1_Stop(void)
{
    // Generate STOP condition
    I2C1->CR1 |= I2C_CR1_STOP;
}

static I2C_Status I2C1_Abort(I2C_Status error)
{
    // Generate STOP only if we still own the bus
    if (error != I2C_ARB_LOST &&
        (I2C1->SR2 & I2C_SR2_MSL))
    {
        I2C1_Stop();
    }

    // Clear error flags
    I2C1->SR1 &= ~I2C_ERROR_FLAGS;

    // Allow the bus to become free
    (void)I2C1_WaitBusFree();

    // Restore peripheral configuration
    I2C1_ConfigPeripheral();

    return error;
}
```

## 5. Complete I2C register write function

This function writes one or more bytes into a slave's register.

```c
I2C_Status I2C1_WriteReg(uint8_t slave,
                        uint8_t reg,
                        const uint8_t *data,
                        uint32_t len)
{
    I2C_Status ret;

    if (slave > 0x7F || data == 0 || len == 0)
        return I2C_INVALID_ARG;

    // Wait until bus is free
    ret = I2C1_WaitBusFree();

    if (ret != I2C_OK)
        return ret;

    // Generate START
    ret = I2C1_Start();

    if (ret != I2C_OK)
        goto error;

    // Send slave address with write bit
    ret = I2C1_SendAddress(slave, 0);

    if (ret != I2C_OK)
        goto error;

    // Clear ADDR flag
    I2C1_ClearADDR();

    // Send slave register address
    ret = I2C1_WriteByte(reg);

    if (ret != I2C_OK)
        goto error;

    // Send data bytes
    for (uint32_t i = 0; i < len; i++)
    {
        ret = I2C1_WriteByte(data[i]);

        if (ret != I2C_OK)
            goto error;
    }

    // Generate STOP condition
    I2C1_Stop();

    ret = I2C1_WaitBusFree();

    if (ret != I2C_OK)
        goto error;

    return I2C_OK;

error:
    return I2C1_Abort(ret);
}
```

#### Write transaction data flow

Suppose we want to write `0x01` into register `0x6B` of slave `0x68`.

<div data-stm32-i2c-transaction="write" style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 170" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img" aria-label="Animated register write"><rect x="5" y="10" width="100" height="62" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".09"/><rect x="235" y="10" width="100" height="62" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".09"/><text x="55" y="30" text-anchor="middle" font-size="11" fill="currentColor">STM32</text><text x="55" y="46" text-anchor="middle" font-size="11" fill="currentColor">Master</text><text data-result x="55" y="61" text-anchor="middle" font-size="10" fill="currentColor"></text><text x="285" y="29" text-anchor="middle" font-size="11" fill="currentColor">Slave 0x68</text><text x="285" y="45" text-anchor="middle" font-size="11" fill="currentColor">REG 0x6B</text><text x="285" y="61" text-anchor="middle" font-size="10" fill="#16a34a">DATA 0x01</text><path d="M105 33 H235 M105 52 H235" stroke="#94a3b8" stroke-width="2" fill="none"/><g data-packet transform="translate(125 43)"><rect x="-20" y="-10" width="40" height="20" rx="5" fill="#3b82f6"/><text data-value y="4" font-size="10" text-anchor="middle" fill="white">S</text></g><text data-status x="170" y="94" text-anchor="middle" fill="currentColor" font-size="11" font-weight="bold">START</text><rect data-slot x="5" y="110" width="38" height="27" rx="4" fill="#d97706" fill-opacity=".15" stroke="#d97706"/><text x="24" y="128" text-anchor="middle" font-size="11" fill="currentColor">S</text><rect data-slot x="47" y="110" width="38" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="66" y="128" text-anchor="middle" font-size="11" fill="currentColor">D0</text><rect data-slot x="89" y="110" width="38" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="108" y="128" text-anchor="middle" font-size="11" fill="currentColor">A</text><rect data-slot x="131" y="110" width="38" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="150" y="128" text-anchor="middle" font-size="11" fill="currentColor">6B</text><rect data-slot x="173" y="110" width="38" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="192" y="128" text-anchor="middle" font-size="11" fill="currentColor">A</text><rect data-slot x="215" y="110" width="38" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="234" y="128" text-anchor="middle" font-size="11" fill="currentColor">01</text><rect data-slot x="257" y="110" width="38" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="276" y="128" text-anchor="middle" font-size="11" fill="currentColor">A</text><rect data-slot x="299" y="110" width="38" height="27" rx="4" fill="#d97706" fill-opacity=".15" stroke="#d97706"/><text x="318" y="128" text-anchor="middle" font-size="11" fill="currentColor">P</text><text x="170" y="162" text-anchor="middle" font-size="10" fill="currentColor">Register write: 0x6B = 0x01</text></svg><div style="text-align:center;font-size:12px"><span style="color:#3b82f6">● Master TX</span> · <span style="color:#16a34a">● Slave TX</span> · <span style="color:#d97706">● START / STOP</span></div></div>

```text
START
  |
  v
0xD0  Slave address + Write
  |
 ACK
  |
0x6B  Register address
  |
 ACK
  |
0x01  Data
  |
 ACK
  |
STOP
```

## 6. Complete I2C register read function

Reading is slightly more complicated than writing. First, the master writes the register address, generates a repeated START and then reads the data.

On the STM32F407, receiving one byte, two bytes and three or more bytes requires different ACK and STOP handling sequences.

```c
I2C_Status I2C1_ReadReg(uint8_t slave,
                       uint8_t reg,
                       uint8_t *data,
                       uint32_t len)
{
    I2C_Status ret;
    uint32_t primask;

    if (slave > 0x7F || data == 0 || len == 0)
        return I2C_INVALID_ARG;

    ret = I2C1_WaitBusFree();

    if (ret != I2C_OK)
        return ret;

    // Restore default ACK configuration
    I2C1->CR1 |= I2C_CR1_ACK;
    I2C1->CR1 &= ~I2C_CR1_POS;

    // Generate START
    ret = I2C1_Start();

    if (ret != I2C_OK)
        goto error;

    // Send slave address with write bit
    ret = I2C1_SendAddress(slave, 0);

    if (ret != I2C_OK)
        goto error;

    I2C1_ClearADDR();

    // Send register address
    ret = I2C1_WriteByte(reg);

    if (ret != I2C_OK)
        goto error;

    // Generate repeated START
    ret = I2C1_Start();

    if (ret != I2C_OK)
        goto error;

    // Send slave address with read bit
    ret = I2C1_SendAddress(slave, 1);

    if (ret != I2C_OK)
        goto error;

    if (len == 1)
    {
        // Single-byte reception
        primask = __get_PRIMASK();
        __disable_irq();

        // Disable ACK before clearing ADDR
        I2C1->CR1 &= ~I2C_CR1_ACK;

        I2C1_ClearADDR();

        // Schedule STOP before receiving data
        I2C1_Stop();

        __set_PRIMASK(primask);

        ret = I2C1_WaitFlag(I2C_SR1_RXNE);

        if (ret != I2C_OK)
            goto error;

        data[0] = (uint8_t)I2C1->DR;
    }
    else if (len == 2)
    {
        // Two-byte reception
        primask = __get_PRIMASK();
        __disable_irq();

        // NACK must apply to the second byte
        I2C1->CR1 |= I2C_CR1_POS;
        I2C1->CR1 &= ~I2C_CR1_ACK;

        I2C1_ClearADDR();

        __set_PRIMASK(primask);

        // Wait until both bytes are available
        ret = I2C1_WaitFlag(I2C_SR1_BTF);

        if (ret != I2C_OK)
            goto error;

        primask = __get_PRIMASK();
        __disable_irq();

        I2C1_Stop();

        data[0] = (uint8_t)I2C1->DR;
        data[1] = (uint8_t)I2C1->DR;

        __set_PRIMASK(primask);
    }
    else
    {
        // Three or more bytes
        I2C1->CR1 |= I2C_CR1_ACK;
        I2C1_ClearADDR();

        // Read until only three bytes remain
        while (len > 3)
        {
            ret = I2C1_WaitFlag(I2C_SR1_RXNE);

            if (ret != I2C_OK)
                goto error;

            *data++ = (uint8_t)I2C1->DR;
            len--;
        }

        // Handle last three bytes
        ret = I2C1_WaitFlag(I2C_SR1_BTF);

        if (ret != I2C_OK)
            goto error;

        // NACK the final byte
        I2C1->CR1 &= ~I2C_CR1_ACK;

        *data++ = (uint8_t)I2C1->DR;

        // Wait for last two bytes
        ret = I2C1_WaitFlag(I2C_SR1_BTF);

        if (ret != I2C_OK)
            goto error;

        primask = __get_PRIMASK();
        __disable_irq();

        // Generate STOP and read final bytes
        I2C1_Stop();

        *data++ = (uint8_t)I2C1->DR;
        *data   = (uint8_t)I2C1->DR;

        __set_PRIMASK(primask);
    }

    ret = I2C1_WaitBusFree();

    if (ret != I2C_OK)
        goto error;

    // Restore ACK and POS for next transaction
    I2C1->CR1 |= I2C_CR1_ACK;
    I2C1->CR1 &= ~I2C_CR1_POS;

    return I2C_OK;

error:
    return I2C1_Abort(ret);
}
```

#### Live register read transaction

Reading the `WHO_AM_I` register (`0x75`) from MPU6050.

<div data-stm32-i2c-transaction="read" style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 205" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img" aria-label="Animated repeated START register read"><rect x="5" y="10" width="100" height="62" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".09"/><rect x="235" y="10" width="100" height="62" rx="6" stroke="#16a34a" fill="#16a34a" fill-opacity=".09"/><text x="55" y="30" text-anchor="middle" font-size="11" fill="currentColor">STM32</text><text x="55" y="46" text-anchor="middle" font-size="11" fill="currentColor">Master</text><text data-result x="55" y="61" text-anchor="middle" font-size="10" fill="currentColor">Waiting</text><text x="285" y="29" text-anchor="middle" font-size="11" fill="currentColor">MPU6050</text><text x="285" y="45" text-anchor="middle" font-size="11" fill="currentColor">REG 0x75</text><text x="285" y="61" text-anchor="middle" font-size="10" fill="#16a34a">Value: 0x68</text><path d="M105 33 H235 M105 52 H235" stroke="#94a3b8" stroke-width="2" fill="none"/><g data-packet transform="translate(125 43)"><rect x="-20" y="-10" width="40" height="20" rx="5" fill="#3b82f6"/><text data-value y="4" font-size="10" text-anchor="middle" fill="white">S</text></g><text data-status x="170" y="94" text-anchor="middle" fill="currentColor" font-size="11" font-weight="bold">START</text><rect data-slot x="5" y="110" width="51" height="27" rx="4" fill="#d97706" fill-opacity=".15" stroke="#d97706"/><text x="30.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">S</text><rect data-slot x="60" y="110" width="51" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="85.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">D0</text><rect data-slot x="115" y="110" width="51" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="140.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">A</text><rect data-slot x="170" y="110" width="51" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="195.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">75</text><rect data-slot x="225" y="110" width="51" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="250.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">A</text><rect data-slot x="280" y="110" width="51" height="27" rx="4" fill="#d97706" fill-opacity=".15" stroke="#d97706"/><text x="305.5" y="128" text-anchor="middle" font-size="11" fill="currentColor">Sr</text><rect data-slot x="5" y="148" width="51" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="30.5" y="166" text-anchor="middle" font-size="11" fill="currentColor">D1</text><rect data-slot x="60" y="148" width="51" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="85.5" y="166" text-anchor="middle" font-size="11" fill="currentColor">A</text><rect data-slot x="115" y="148" width="51" height="27" rx="4" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="140.5" y="166" text-anchor="middle" font-size="11" fill="currentColor">68</text><rect data-slot x="170" y="148" width="51" height="27" rx="4" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="195.5" y="166" text-anchor="middle" font-size="11" fill="currentColor">N</text><rect data-slot x="225" y="148" width="51" height="27" rx="4" fill="#d97706" fill-opacity=".15" stroke="#d97706"/><text x="250.5" y="166" text-anchor="middle" font-size="11" fill="currentColor">P</text><text x="170" y="198" text-anchor="middle" font-size="10" fill="currentColor">Repeated START keeps control of the bus</text></svg><div style="text-align:center;font-size:12px"><span style="color:#3b82f6">● Master TX</span> · <span style="color:#16a34a">● Slave TX</span> · <span style="color:#d97706">● START / STOP</span></div></div>

```text
START
  |
0xD0  Slave address + Write
  |
 ACK
  |
0x75  Register address
  |
 ACK
  |
Repeated START
  |
0xD1  Slave address + Read
  |
 ACK
  |
0x68  Data from slave
  |
 NACK (generated by master)
  |
STOP
```

**Why does the master send NACK at the end?** To inform the slave that it does not want to receive any more bytes.

## 7. Application code – `main.c`

```c
#include "stm32f407xx.h"
#include "i2c_driver.h"

#define MPU6050_ADDR       0x68
#define MPU6050_PWR_MGMT   0x6B
#define MPU6050_WHO_AM_I   0x75
#define MPU6050_ACCEL_XOUT 0x3B

volatile uint8_t device_id;
volatile int16_t accel_x;
volatile int16_t accel_y;
volatile int16_t accel_z;

volatile I2C_Status status;

int main(void)
{
    uint8_t data;
    uint8_t buffer[6];

    // Initialize I2C1
    I2C1_Init();

    // Read WHO_AM_I register
    status = I2C1_ReadReg(MPU6050_ADDR,
                          MPU6050_WHO_AM_I,
                          &data, 1);

    if (status != I2C_OK)
        while (1);

    device_id = data;

    // Wake up MPU6050
    data = 0x00;

    status = I2C1_WriteReg(MPU6050_ADDR,
                           MPU6050_PWR_MGMT,
                           &data, 1);

    if (status != I2C_OK)
        while (1);

    while (1)
    {
        // Read 6 accelerometer bytes
        status = I2C1_ReadReg(MPU6050_ADDR,
                              MPU6050_ACCEL_XOUT,
                              buffer, 6);

        if (status == I2C_OK)
        {
            // Combine high and low bytes
            accel_x = (int16_t)
                ((buffer[0] << 8) | buffer[1]);

            accel_y = (int16_t)
                ((buffer[2] << 8) | buffer[3]);

            accel_z = (int16_t)
                ((buffer[4] << 8) | buffer[5]);
        }
    }
}
```

Connect an MPU6050 with AD0 LOW and inspect `device_id` using the debugger.

The expected value is `0x68`. For actual sensor measurements, allow the device's required startup time after waking it.

## 8. Complete driver execution flow

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="text-align:center;background:#16a34a12;border-radius:6px;padding:10px"><strong>Application</strong><div>I2C1_ReadReg(0x68, 0x75, &amp;data, 1)</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>I2C1_Start()</strong><div>CR1.START = 1 → Wait for SB</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>I2C1_SendAddress()</strong><div>DR = 0xD0 → Wait for ADDR</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>I2C1_WriteByte()</strong><div>DR = 0x75 → Wait for BTF</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>I2C1_Start()</strong><div>Generate repeated START</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>I2C1_SendAddress()</strong><div>DR = 0xD1 → Wait for ADDR</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>Configure NACK and STOP</strong><div>ACK = 0 → Clear ADDR → STOP = 1</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#3b82f612;border-radius:6px;padding:10px"><strong>Receive data</strong><div>Wait for RXNE → Read DR</div></div><div style="text-align:center">↓</div><div style="text-align:center;background:#16a34a12;border-radius:6px;padding:10px"><strong>Application</strong><div>Return data = 0x68</div></div></div>

---

# 9. Important bare-metal I2C driver interview questions

**1. Why do we enable the RCC clock before accessing peripheral registers?**

The clock enables the peripheral's internal operation and register interface. Without it, the peripheral cannot operate correctly.

**2. Why do we configure GPIO as alternate function?**

To connect the physical GPIO pins to the internal I2C controller instead of controlling them through GPIO software registers.

**3. Why is GPIO configured as open-drain?**

Multiple devices share the same bus. Open-drain allows any device to pull the line LOW without creating push-pull electrical contention.

**4. Why is `volatile` required for hardware registers?**

Hardware can modify registers independently of the CPU. `volatile` prevents the compiler from optimizing away required register accesses.

**5. What is the difference between TXE and BTF?**

| TXE | BTF |
|---|---|
| Data register is empty | Byte transfer has finished |
| CPU can write the next byte | Current transfer has reached completion or a hardware wait condition |
| Transmission may still be ongoing | Suitable for sequencing final transmit operations |

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 155" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" role="img" aria-label="TXE versus BTF"><rect x="6" y="17" width="115" height="49" rx="6" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".09"/><text x="63" y="36" text-anchor="middle" font-size="11" fill="currentColor">Data register</text><text x="63" y="52" text-anchor="middle" font-size="10" fill="#3b82f6">Empty: TXE = 1</text><rect x="154" y="17" width="180" height="49" rx="6" stroke="#8b5cf6" fill="#8b5cf6" fill-opacity=".09"/><text x="244" y="35" text-anchor="middle" font-size="11" fill="currentColor">Shift register</text><rect x="169" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="177.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">1</text><rect x="188" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="196.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">0</text><rect x="207" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="215.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">1</text><rect x="226" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="234.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">0</text><rect x="245" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="253.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">0</text><rect x="264" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="272.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">1</text><rect x="283" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="291.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">0</text><rect x="302" y="42" width="17" height="17" rx="2" stroke="#8b5cf6" fill="none"/><text x="310.5" y="54" text-anchor="middle" font-size="10" fill="currentColor">1</text><path d="M121 42 H151 l-6 -4 m6 4 l-6 4" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="170" y="91" text-anchor="middle" font-size="11" fill="#3b82f6">TXE = 1, BTF = 0</text><text x="170" y="106" text-anchor="middle" font-size="10" fill="currentColor">Byte still being transmitted</text><path d="M170 112 V127 l-4 -5 m4 5 l4 -5" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="170" y="142" text-anchor="middle" font-size="11" fill="#16a34a">TXE = 1, BTF = 1 → Transfer complete</text></svg></div>

**6. Why must ADDR be cleared by reading SR1 followed by SR2?**

This is the hardware-defined flag-clearing sequence for this STM32 I2C controller. Clearing ADDR allows the transaction to progress.

**7. Why is repeated START required?**

It allows the master to change from write mode to read mode without releasing ownership of the bus.

**8. Why is ACK disabled before receiving the final byte?**

The hardware must know in advance that it should generate NACK for the final byte.

**9. What happens when the slave does not respond?**

The acknowledge failure flag (`AF`) is set. The driver should terminate the transaction appropriately and return an error.

**10. What happens if SDA is stuck LOW?**

The bus may remain busy. A recovery procedure can temporarily configure SCL as open-drain GPIO, generate up to nine clock pulses, attempt a STOP condition and reinitialize I2C. This should be performed only when it is safe to take control of the bus.

**11. How do you convert this polling driver into an interrupt-based driver?**

Enable the peripheral's event, buffer and error interrupts using:

```c
I2C1->CR2 |= I2C_CR2_ITEVTEN |
             I2C_CR2_ITBUFEN |
             I2C_CR2_ITERREN;

NVIC_EnableIRQ(I2C1_EV_IRQn);
NVIC_EnableIRQ(I2C1_ER_IRQn);
```

Implement an interrupt-driven state machine for START, ADDRESS, TX, RX, STOP and error states.

**12. How do you implement an I2C DMA driver?**

Configure DMA for transfers between memory and `I2C_DR`. The I2C controller still handles protocol signalling, while DMA reduces CPU involvement in data movement. START, addressing, end-of-transfer and error handling still require appropriate software and peripheral configuration.

**13. How do multiple slaves communicate using this driver?**

All slaves connect to the same SDA and SCL lines. Pass the corresponding slave address to the driver.

```c
I2C1_ReadReg(0x68, 0x75, &data, 1);
I2C1_ReadReg(0x50, 0x10, &data, 1);
I2C1_ReadReg(0x48, 0x00, &data, 1);
```

**14. How do you debug an I2C driver?**

Check RCC configuration, GPIO alternate functions, pull-up resistors, peripheral clock frequency, slave address, ACK/NACK, START/STOP conditions and status registers. Use an oscilloscope or logic analyzer to capture SDA and SCL.

## 10. Polling vs interrupt vs DMA

| Feature | Polling | Interrupt | DMA |
|---|---|---|---|
| CPU utilization | High | Medium | Low |
| Implementation complexity | Low | Medium | High |
| Blocking | Yes | Can be non-blocking | Can be non-blocking |
| Small transactions | Good | Good | Setup overhead |
| Large transactions | Inefficient | Moderate | Excellent |
| Typical usage | Bootloader, board bring-up | RTOS applications | Bulk sensor transfers |

## 11. Production-level improvements

The above driver is an educational, blocking implementation. Before using it in production, add real timer-based deadlines, GPIO bus recovery, synchronization for concurrent callers, device-specific register addressing, and handling of applicable STM32 silicon errata.

It assumes that APB1 is already configured to **42 MHz**, uses an 8-bit slave register address, and targets the STM32F407's older I2C peripheral architecture. Newer STM32 families may use different registers such as `TIMINGR`, `TXDR`, `RXDR` and `ISR`.

The code has not been compiled or tested on physical hardware.

Official reference: [STM32F407 RM0090 Reference Manual](https://www.st.com/resource/en/reference_manual/dm00031020.pdf).

<script>
(function(){
document.querySelectorAll('[data-stm32-i2c-calc]').forEach(function(el){
 if(el.dataset.ready)return;el.dataset.ready='1';
 var p=el.querySelector('[data-pclk]'),s=el.querySelector('[data-speed]');
 function draw(){var f=Number(p.value),speed=Number(s.value),fast=speed===400,ccr=Math.max(fast?1:4,Math.ceil(f*1000/((fast?3:2)*speed))),trise=Math.floor(f*(fast?0.3:1))+1;
 el.querySelector('[data-freq]').textContent=f;el.querySelector('[data-ccr]').textContent=ccr;el.querySelector('[data-trise]').textContent=trise;
 el.querySelector('[data-code]').textContent='I2C1->CR2 = '+f+';\nI2C1->CCR = '+(fast?'I2C_CCR_FS | ':'')+ccr+';\nI2C1->TRISE = '+trise+';';
 el.querySelector('[data-note]').textContent='Actual nominal SCL: '+(f*1000/((fast?3:2)*ccr)).toFixed(2)+' kHz. '+(fast?'Fast mode, duty cycle 2:1.':'Standard mode.');}
 p.addEventListener('change',draw);s.addEventListener('change',draw);draw();
});
document.querySelectorAll('[data-stm32-i2c-transaction]').forEach(function(el){
 if(el.dataset.ready)return;el.dataset.ready='1';
 var read=el.dataset.stm32I2cTransaction==='read',seq=read?[["S","START",0],["D0","Slave address + Write",0],["A","Slave ACK",1],["75","Register address",0],["A","Slave ACK",1],["Sr","Repeated START",0],["D1","Slave address + Read",0],["A","Slave ACK",1],["68","Slave sends register value",1],["N","Master NACK: final byte",0],["P","STOP",0]]:[["S","START",0],["D0","Slave address + Write",0],["A","Slave ACK",1],["6B","Register address",0],["A","Slave ACK",1],["01","Write data",0],["A","Slave ACK",1],["P","STOP",0]],packet=el.querySelector('[data-packet]'),slots=el.querySelectorAll('[data-slot]'),start=performance.now();
 function draw(now){var n=(now-start)/(read?900:850),i=Math.floor(n)%seq.length,p=n%1,s=seq[i],color=['S','Sr','P'].includes(s[0])?'#d97706':s[2]?'#16a34a':'#3b82f6';
 packet.setAttribute('transform','translate('+(s[2]?215-90*p:125+90*p)+' 43)');packet.firstElementChild.setAttribute('fill',color);el.querySelector('[data-value]').textContent=s[0];el.querySelector('[data-status]').textContent=s[1];if(read)el.querySelector('[data-result]').textContent=i>=9?'RX: 0x68':'Waiting';slots.forEach(function(slot,j){slot.setAttribute('fill-opacity',i===j?'.65':'.15');});requestAnimationFrame(draw);}
 requestAnimationFrame(draw);
});
})();
</script>


### all about PCI {M}

# All About PCI (Peripheral Component Interconnect)

## 1. What is PCI?

**PCI (Peripheral Component Interconnect)** is a hardware communication bus standard used to connect peripheral devices to a processor-based system.

It allows the CPU and peripheral devices to exchange data, access registers, generate interrupts and perform DMA transfers.

Common PCI devices include graphics cards, Ethernet controllers, sound cards, storage controllers and USB controllers.

PCI is commonly associated with two technologies:

- **PCI:** Traditional parallel, shared-bus communication.
- **PCIe (PCI Express):** Modern, high-speed, serial, point-to-point communication.

## 2. Why do we need PCI?

- High-speed communication between CPU and peripherals.
- Automatic device detection and configuration.
- Support for multiple peripheral devices.
- Direct Memory Access (DMA).
- Memory-mapped device registers.
- Standardized hardware and driver interface.
- Interrupt support.
- Platform-independent device discovery.

Unlike UART, SPI and I2C, PCI provides a complete architecture for peripheral discovery, configuration and high-speed data transfer.

## 3. PCI architecture and multiple device connections

Traditional PCI uses a **shared parallel bus**. All devices are connected to the same address, data and control lines.

An arbiter decides which bus master can initiate a transaction.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 270" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="112" y="8" width="116" height="32" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="28" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CPU</text><path d="M170 40V61" stroke="#64748b" stroke-width="2" fill="none"/><rect x="102" y="61" width="136" height="40" rx="6" fill="#6366f1" fill-opacity=".12" stroke="#6366f1"/><text x="170" y="78" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">PCI Host Bridge</text><text x="170" y="92" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Bus arbiter</text><path d="M170 101V139M55 139H285M55 139V184M170 139V184M285 139V184" stroke="#64748b" stroke-width="3" fill="none"/><text x="170" y="129" font-size="10" text-anchor="middle" fill="currentColor">Shared PCI bus</text><rect x="8" y="184" width="94" height="44" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="55" y="203" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Device 1</text><text x="55" y="217" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Ethernet</text><rect x="123" y="184" width="94" height="44" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="203" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Device 2</text><text x="170" y="217" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Audio</text><rect x="238" y="184" width="94" height="44" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="285" y="203" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Device 3</text><text x="285" y="217" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Storage</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="8" fill="white" text-anchor="middle">0xA5</text><animateMotion path="M170 102 V139 H55 V180" dur="2.5s" repeatCount="indefinite"/></g><text x="170" y="253" font-size="10" text-anchor="middle" fill="currentColor">Data moving to selected target</text></svg></div>

**Modern PCI Express (PCIe)**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 260" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="22" y="9" width="113" height="33" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="78.5" y="29.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CPU</text><rect x="205" y="9" width="113" height="33" rx="6" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="261.5" y="29.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">System RAM</text><path d="M78 42V55H170V67M261 42V55H170" stroke="#64748b" stroke-width="2" fill="none"/><rect x="100" y="67" width="140" height="36" rx="6" fill="#6366f1" fill-opacity=".12" stroke="#6366f1"/><text x="170" y="89" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Root Complex</text><path d="M170 103V114H55V186M170 114H229V130M229 163V173H170V186M229 173H285V186" stroke="#64748b" stroke-width="2" fill="none"/><text x="70" y="150" font-size="10" text-anchor="middle" fill="currentColor">x16</text><rect x="174" y="130" width="110" height="33" rx="6" fill="#6366f1" fill-opacity=".12" stroke="#6366f1"/><text x="229" y="150.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">PCIe Switch</text><rect x="8" y="186" width="94" height="38" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="55" y="209" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">GPU</text><rect x="123" y="186" width="94" height="38" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="209" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">NVMe SSD</text><rect x="238" y="186" width="94" height="38" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="285" y="209" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Ethernet</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="8" fill="white" text-anchor="middle">TLP</text><animateMotion path="M170 104 V114 H55 V182" dur="2.2s" repeatCount="indefinite"/></g><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#059669"/><text y="3" font-size="8" fill="white" text-anchor="middle">DMA</text><animateMotion path="M285 185 V173 H229 V114 H170 V55 H261 V42" dur="3s" repeatCount="indefinite"/></g><text x="170" y="248" font-size="10" text-anchor="middle" fill="currentColor">Independent point-to-point links</text></svg></div>

Blue: CPU transaction. Green: device DMA.

#### How are multiple slaves connected?

In traditional PCI:

- All devices share the same communication bus.
- Each device has its own configuration space.
- Devices recognize transactions based on address decoding.
- Arbitration prevents multiple masters from controlling the bus simultaneously.
- A peripheral can also become a bus master to perform DMA.

In PCIe, devices are called **endpoints**. Multiple endpoints are connected through root ports and PCIe switches using independent links.

## 4. Important PCI hardware signals

| Signal | Purpose |
|---|---|
| CLK | Bus clock |
| RST# | Reset |
| AD[31:0] | Multiplexed address and data |
| C/BE#[3:0] | Command and byte enable |
| FRAME# | Indicates transaction start and duration |
| IRDY# | Initiator ready |
| TRDY# | Target ready |
| DEVSEL# | Target selected |
| REQ# | Bus ownership request |
| GNT# | Bus ownership granted |
| IDSEL | Configuration device selection |
| STOP# | Target requests transaction termination |
| PAR | Parity |
| INTA#–INTD# | Legacy interrupts |

The `#` indicates an active-low signal.

## 5. How does traditional PCI work?

Suppose the CPU wants to write `0xA5` to an Ethernet controller register.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0;text-align:center"><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">1. Bus arbitration — Initiator obtains bus ownership</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">2. Address phase — FRAME# = 0, address on AD lines</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">3. Target selection — Ethernet asserts DEVSEL#</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">4. Data phase — IRDY# = 0 and TRDY# = 0</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">5. Transaction completes — Data accepted and bus released</div></div>

A data transfer occurs on a rising clock edge when both `IRDY#` and `TRDY#` are asserted. PCI also supports burst transfers, in which multiple data words follow a single address phase.

## 6. PCI vs PCI Express

| Feature | PCI | PCIe |
|---|---|---|
| Communication | Parallel | Serial |
| Architecture | Shared bus | Point-to-point |
| Direction | Half-duplex | Full-duplex |
| Arbitration | Shared-bus arbitration | Packet and port arbitration |
| Data format | Address/data phases | Packets |
| Connections | Multiple shared devices | Dedicated links |
| Interrupts | Mainly INTx, optional MSI | MSI/MSI-X, legacy INTx emulation |
| Configuration space | 256 bytes | 4 KB per function |
| DMA | Supported | Supported |
| Performance | Lower | Much higher |

## 7. PCIe lanes and speed

One PCIe lane contains two differential pairs: one for transmission and one for reception.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 122" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="7" y="13" width="85" height="91" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="49.5" y="55.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Root</text><text x="49.5" y="69.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Complex</text><rect x="248" y="13" width="85" height="91" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="290.5" y="62.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Endpoint</text><path d="M92 30H248M92 40H248M238 27L247 35L238 43" stroke="#2563eb" stroke-width="2" fill="none"/><path d="M92 78H248M92 88H248M102 75L93 83L102 91" stroke="#059669" stroke-width="2" fill="none"/><text x="170" y="23" font-size="10" text-anchor="middle" fill="currentColor">TX+ / TX−</text><text x="170" y="72" font-size="10" text-anchor="middle" fill="currentColor">RX+ / RX−</text><text x="170" y="115" font-size="10" text-anchor="middle" fill="currentColor">One PCIe lane</text></svg></div>

Common link widths are x1, x2, x4, x8 and x16.

| Generation | Transfer rate/lane | Approx. bandwidth x16, one direction |
|---|---:|---:|
| PCIe 1.0 | 2.5 GT/s | 4 GB/s |
| PCIe 2.0 | 5 GT/s | 8 GB/s |
| PCIe 3.0 | 8 GT/s | 15.75 GB/s |
| PCIe 4.0 | 16 GT/s | 31.5 GB/s |
| PCIe 5.0 | 32 GT/s | 63 GB/s |
| PCIe 6.0 | 64 GT/s | Up to 128 GB/s |
| PCIe 7.0 | 128 GT/s | Up to 256 GB/s |

These are theoretical rates; actual application throughput is lower due to protocol overhead.

Traditional 32-bit, 33 MHz PCI provides approximately 133 MB/s of shared theoretical bandwidth.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 232" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><text x="5" y="20" font-size="10" fill="currentColor">PCI</text><rect x="58" y="9" height="14" width="1" rx="2" fill="#2563eb"/><text x="62.11689453125" y="20" font-size="9" fill="currentColor">0.133</text><text x="5" y="45" font-size="10" fill="currentColor">PCIe 1</text><rect x="58" y="34" height="14" width="3.515625" rx="2" fill="#2563eb"/><text x="65.515625" y="45" font-size="9" fill="currentColor">4</text><text x="5" y="70" font-size="10" fill="currentColor">PCIe 2</text><rect x="58" y="59" height="14" width="7.03125" rx="2" fill="#2563eb"/><text x="69.03125" y="70" font-size="9" fill="currentColor">8</text><text x="5" y="95" font-size="10" fill="currentColor">PCIe 3</text><rect x="58" y="84" height="14" width="13.8427734375" rx="2" fill="#2563eb"/><text x="75.8427734375" y="95" font-size="9" fill="currentColor">15.75</text><text x="5" y="120" font-size="10" fill="currentColor">PCIe 4</text><rect x="58" y="109" height="14" width="27.685546875" rx="2" fill="#2563eb"/><text x="89.685546875" y="120" font-size="9" fill="currentColor">31.5</text><text x="5" y="145" font-size="10" fill="currentColor">PCIe 5</text><rect x="58" y="134" height="14" width="55.37109375" rx="2" fill="#2563eb"/><text x="117.37109375" y="145" font-size="9" fill="currentColor">63</text><text x="5" y="170" font-size="10" fill="currentColor">PCIe 6</text><rect x="58" y="159" height="14" width="112.5" rx="2" fill="#2563eb"/><text x="174.5" y="170" font-size="9" fill="currentColor">128</text><text x="5" y="195" font-size="10" fill="currentColor">PCIe 7</text><rect x="58" y="184" height="14" width="225" rx="2" fill="#2563eb"/><text x="287" y="195" font-size="9" fill="currentColor">256</text><text x="170" y="222" font-size="10" text-anchor="middle" fill="currentColor">GB/s, one direction</text></svg></div>

*Traditional PCI 32-bit/33 MHz versus PCIe x16 theoretical bandwidth, one direction.*

## 8. What is PCI configuration space?

Every PCI function has a standard configuration space that allows the BIOS and operating system to identify and configure it, even before its device driver is loaded.

**PCI configuration space — Type 0 header**

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 373" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><text x="4" y="17" font-size="10" fill="currentColor">0x00</text><rect x="40" y="2" width="146" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="113" y="17" font-size="10" text-anchor="middle" fill="currentColor">Device ID</text><rect x="188" y="2" width="148" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="262" y="17" font-size="10" text-anchor="middle" fill="currentColor">Vendor ID</text><text x="4" y="40" font-size="10" fill="currentColor">0x04</text><rect x="40" y="25" width="146" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="113" y="40" font-size="10" text-anchor="middle" fill="currentColor">Status</text><rect x="188" y="25" width="148" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="262" y="40" font-size="10" text-anchor="middle" fill="currentColor">Command</text><text x="4" y="63" font-size="10" fill="currentColor">0x08</text><rect x="40" y="48" width="146" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="113" y="63" font-size="10" text-anchor="middle" fill="currentColor">Class Code</text><rect x="188" y="48" width="148" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="262" y="63" font-size="10" text-anchor="middle" fill="currentColor">Revision ID</text><text x="4" y="86" font-size="10" fill="currentColor">0x0C</text><rect x="40" y="71" width="146" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="113" y="86" font-size="10" text-anchor="middle" fill="currentColor">Header Type / BIST</text><rect x="188" y="71" width="148" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="262" y="86" font-size="10" text-anchor="middle" fill="currentColor">Latency / Cache</text><text x="4" y="109" font-size="10" fill="currentColor">0x10</text><rect x="40" y="94" width="296" height="21" rx="3" fill="#16a34a" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="109" font-size="10" text-anchor="middle" fill="currentColor">BAR 0</text><text x="4" y="132" font-size="10" fill="currentColor">0x14</text><rect x="40" y="117" width="296" height="21" rx="3" fill="#16a34a" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="132" font-size="10" text-anchor="middle" fill="currentColor">BAR 1</text><text x="4" y="155" font-size="10" fill="currentColor">0x18</text><rect x="40" y="140" width="296" height="21" rx="3" fill="#16a34a" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="155" font-size="10" text-anchor="middle" fill="currentColor">BAR 2</text><text x="4" y="178" font-size="10" fill="currentColor">0x1C</text><rect x="40" y="163" width="296" height="21" rx="3" fill="#16a34a" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="178" font-size="10" text-anchor="middle" fill="currentColor">BAR 3</text><text x="4" y="201" font-size="10" fill="currentColor">0x20</text><rect x="40" y="186" width="296" height="21" rx="3" fill="#16a34a" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="201" font-size="10" text-anchor="middle" fill="currentColor">BAR 4</text><text x="4" y="224" font-size="10" fill="currentColor">0x24</text><rect x="40" y="209" width="296" height="21" rx="3" fill="#16a34a" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="224" font-size="10" text-anchor="middle" fill="currentColor">BAR 5</text><text x="4" y="247" font-size="10" fill="currentColor">0x28</text><rect x="40" y="232" width="296" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="247" font-size="10" text-anchor="middle" fill="currentColor">CardBus CIS pointer</text><text x="4" y="270" font-size="10" fill="currentColor">0x2C</text><rect x="40" y="255" width="146" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="113" y="270" font-size="10" text-anchor="middle" fill="currentColor">Subsystem ID</text><rect x="188" y="255" width="148" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="262" y="270" font-size="10" text-anchor="middle" fill="currentColor">Subsystem Vendor ID</text><text x="4" y="293" font-size="10" fill="currentColor">0x30</text><rect x="40" y="278" width="296" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="293" font-size="10" text-anchor="middle" fill="currentColor">Expansion ROM BAR</text><text x="4" y="316" font-size="10" fill="currentColor">0x34</text><rect x="40" y="301" width="296" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="316" font-size="10" text-anchor="middle" fill="currentColor">Reserved / Capability pointer</text><text x="4" y="339" font-size="10" fill="currentColor">0x38</text><rect x="40" y="324" width="296" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="188" y="339" font-size="10" text-anchor="middle" fill="currentColor">Reserved</text><text x="4" y="362" font-size="10" fill="currentColor">0x3C</text><rect x="40" y="347" width="146" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="113" y="362" font-size="10" text-anchor="middle" fill="currentColor">Timing fields</text><rect x="188" y="347" width="148" height="21" rx="3" fill="#64748b" fill-opacity=".10" stroke="#94a3b8" stroke-opacity=".5"/><text x="262" y="362" font-size="10" text-anchor="middle" fill="currentColor">Interrupt pin / line</text></svg></div>

*First 64 bytes of the configuration space for a normal PCI endpoint, simplified.*

| Register | Purpose |
|---|---|
| Vendor ID | Identifies manufacturer |
| Device ID | Identifies device |
| Command | Enables MMIO, I/O and bus mastering |
| Status | Device status |
| Class Code | Identifies device category |
| BAR | Describes device address resources |
| Capability Pointer | Locates optional PCI capabilities |

## 9. What is BAR (Base Address Register)?

BAR tells the operating system about the address space required by a PCI device.

For example, an Ethernet controller requires 4 KB of MMIO address space.

The OS assigns the following illustrative address range:

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 214" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="15" y="8" width="310" height="34" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="29" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CPU physical address space</text><path d="M170 42V63L165 56M170 63L175 56" stroke="#64748b" stroke-width="2" fill="none"/><rect x="15" y="64" width="310" height="34" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="85" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">BAR0 = 0xF0000000</text><path d="M170 98V119L165 112M170 119L175 112" stroke="#64748b" stroke-width="2" fill="none"/><rect x="15" y="120" width="310" height="22" fill="#64748b" fill-opacity=".07" stroke="#94a3b8" stroke-opacity=".5"/><text x="28" y="135" font-size="10" fill="currentColor">0xF0000000</text><text x="185" y="135" font-size="10" fill="currentColor">Control register</text><rect x="15" y="142" width="310" height="22" fill="#64748b" fill-opacity=".07" stroke="#94a3b8" stroke-opacity=".5"/><text x="28" y="157" font-size="10" fill="currentColor">0xF0000004</text><text x="185" y="157" font-size="10" fill="currentColor">Status register</text><rect x="15" y="164" width="310" height="22" fill="#64748b" fill-opacity=".07" stroke="#94a3b8" stroke-opacity=".5"/><text x="28" y="179" font-size="10" fill="currentColor">0xF0000008</text><text x="185" y="179" font-size="10" fill="currentColor">Data register</text><rect x="15" y="186" width="310" height="22" fill="#64748b" fill-opacity=".07" stroke="#94a3b8" stroke-opacity=".5"/><text x="28" y="201" font-size="10" fill="currentColor">0xF0000FFF</text><text x="185" y="201" font-size="10" fill="currentColor">End of 4 KB region</text></svg></div>

The driver maps this address space into kernel virtual memory and accesses device registers using `readl()` and `writel()`.

```c
void __iomem *regs = pci_iomap(pdev, 0, 0);

// Write control register
writel(0x01, regs);

// Read status register
uint32_t status = readl(regs + 0x04);
```

A BAR can describe 32-bit memory, 64-bit memory or I/O port space.

## 10. What is PCI enumeration?

PCI enumeration is the process of discovering and configuring connected PCI devices.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0;text-align:center"><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Power ON / BIOS / UEFI</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Discover PCI buses and functions</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Read Vendor ID and Device ID</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Determine BAR size and assign resources</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Linux PCI subsystem matches driver</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Driver probe() → Device initialization</div></div>

PCI devices are identified using **BDF (Bus, Device, Function)**.

Example:

```text
0000:03:02.1

0000 : PCI domain
03   : Bus number
02   : Device number
1    : Function number
```

| Field | Bits | Maximum count |
|---|---:|---:|
| Bus | 8 | 256 |
| Device | 5 | 32 |
| Function | 3 | 8 |

This is conventional BDF addressing. PCIe ARI extends function addressing.

A Vendor ID of `0xFFFF` normally indicates that no function is present at the queried address.

## 11. PCIe protocol layers

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0;text-align:center"><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c"><strong>Transaction Layer (TL)</strong><br>Memory, I/O and configuration requests<br>Creates TLPs</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c"><strong>Data Link Layer (DLL)</strong><br>Reliable delivery, error detection and replay<br>DLLPs, sequence numbers, ACK/NAK</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c"><strong>Physical Layer (PHY)</strong><br>Serialization, encoding and link training<br>Electrical transmission through differential pairs</div></div>

- **TLP:** Transaction Layer Packet, carries requests, data and completions.
- **DLLP:** Data Link Layer Packet, carries link management information.

## 12. How does PCIe read and write data?

<div data-pci-simulator style="margin:16px 0"><div style="display:flex;flex-wrap:wrap;gap:8px"><button type="button" data-pci-op="read" aria-pressed="true" style="padding:8px;border:1px solid #94a3b8;border-radius:6px;background:transparent;color:inherit;cursor:pointer">Memory read</button><button type="button" data-pci-op="write" aria-pressed="false" style="padding:8px;border:1px solid #94a3b8;border-radius:6px;background:transparent;color:inherit;cursor:pointer">Memory write</button><button type="button" data-pci-op="dma" aria-pressed="false" style="padding:8px;border:1px solid #94a3b8;border-radius:6px;background:transparent;color:inherit;cursor:pointer">DMA write</button></div><div data-pci-panel="read"><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 205" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="8" y="10" width="126" height="45" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="71" y="36.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Root Complex</text><rect x="206" y="10" width="126" height="45" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="269" y="36.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">PCIe Endpoint</text><path d="M71 55V195M269 55V195" stroke="#94a3b8" stroke-dasharray="4 4"/><path d="M71 91H269L261 85M269 91L261 97" stroke="#2563eb" stroke-width="2" fill="none"/><text x="170" y="78" font-size="10" text-anchor="middle" fill="currentColor">Memory Read TLP</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="8" fill="white" text-anchor="middle">TLP</text><animateMotion path="M71 91H269" dur="1.8s" repeatCount="indefinite"/></g><path d="M269 147H71L79 141M71 147L79 153" stroke="#059669" stroke-width="2" fill="none"/><text x="170" y="134" font-size="10" text-anchor="middle" fill="currentColor">Completion with Data</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#059669"/><text y="3" font-size="8" fill="white" text-anchor="middle">CplD</text><animateMotion path="M269 147H71" dur="1.8s" repeatCount="indefinite"/></g><text x="170" y="188" font-size="10" text-anchor="middle" fill="currentColor">Non-posted transaction</text></svg></div><p><strong>Memory read:</strong> CPU sends a read request. The endpoint returns a completion containing the requested data.</p></div><div data-pci-panel="write" style="display:none"><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 205" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="8" y="10" width="126" height="45" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="71" y="36.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Root Complex</text><rect x="206" y="10" width="126" height="45" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="269" y="36.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">PCIe Endpoint</text><path d="M71 55V195M269 55V195" stroke="#94a3b8" stroke-dasharray="4 4"/><path d="M71 91H269L261 85M269 91L261 97" stroke="#2563eb" stroke-width="2" fill="none"/><text x="170" y="78" font-size="10" text-anchor="middle" fill="currentColor">Memory Write TLP + Data</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="8" fill="white" text-anchor="middle">TLP</text><animateMotion path="M71 91H269" dur="1.8s" repeatCount="indefinite"/></g><text x="170" y="188" font-size="10" text-anchor="middle" fill="currentColor">Posted transaction: no completion TLP</text></svg></div><p><strong>Memory write:</strong> CPU sends the address and data in a write TLP. No transaction-layer completion is required.</p></div><div data-pci-panel="dma" style="display:none"><div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 205" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="8" y="10" width="126" height="45" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="71" y="36.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Host RAM via RC</text><rect x="206" y="10" width="126" height="45" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="269" y="36.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">PCIe Endpoint</text><path d="M71 55V195M269 55V195" stroke="#94a3b8" stroke-dasharray="4 4"/><path d="M269 91H71L79 85M71 91L79 97" stroke="#2563eb" stroke-width="2" fill="none"/><text x="170" y="78" font-size="10" text-anchor="middle" fill="currentColor">DMA Memory Write TLP</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="8" fill="white" text-anchor="middle">TLP</text><animateMotion path="M269 91H71" dur="1.8s" repeatCount="indefinite"/></g><text x="170" y="188" font-size="10" text-anchor="middle" fill="currentColor">Posted transaction: no completion TLP</text></svg></div><p><strong>DMA write:</strong> The endpoint initiates a memory write to system RAM without the CPU copying the data.</p></div></div>
<script>
(function(){document.querySelectorAll('[data-pci-simulator]').forEach(function(el){el.querySelectorAll('[data-pci-op]').forEach(function(btn){btn.addEventListener('click',function(){var op=btn.getAttribute('data-pci-op');el.querySelectorAll('[data-pci-panel]').forEach(function(panel){panel.style.display=panel.getAttribute('data-pci-panel')===op?'':'none';});el.querySelectorAll('[data-pci-op]').forEach(function(b){b.setAttribute('aria-pressed',String(b===btn));});});});});})();
</script>

PCIe supports three important transaction categories:

| Transaction | Description |
|---|---|
| Posted | No completion required, e.g. memory write |
| Non-posted | Completion required, e.g. memory read |
| Completion | Response to a non-posted request |

## 13. How does DMA work in PCI?

Suppose an Ethernet controller receives a network packet.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 190" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="115" y="8" width="110" height="35" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="29.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">CPU / Driver</text><rect x="7" y="117" width="126" height="43" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="70" y="135.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Ethernet</text><text x="70" y="149.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">DMA Engine</text><rect x="207" y="117" width="126" height="43" rx="6" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="270" y="135.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">RAM</text><text x="270" y="149.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">DMA Buffer</text><path d="M130 43L60 117" stroke="#2563eb" stroke-width="2" stroke-dasharray="4 3"/><path d="M83 117L160 43" stroke="#9333ea" stroke-width="2" stroke-dasharray="4 3"/><path d="M133 139H207" stroke="#16a34a" stroke-width="3" fill="none"/><text x="53" y="64" font-size="10" text-anchor="middle" fill="currentColor">1. Configure</text><text x="185" y="91" font-size="10" text-anchor="middle" fill="currentColor">3. Interrupt</text><text x="170" y="177" font-size="10" text-anchor="middle" fill="currentColor">2. Direct data transfer</text><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#2563eb"/><text y="3" font-size="8" fill="white" text-anchor="middle">CFG</text><animateMotion path="M130 43L60 117" dur="3s" repeatCount="indefinite"/></g><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#059669"/><text y="3" font-size="8" fill="white" text-anchor="middle">DATA</text><animateMotion path="M133 139H207" dur="1s" repeatCount="indefinite"/></g><g><rect x="-19" y="-8" width="38" height="16" rx="4" fill="#9333ea"/><text y="3" font-size="8" fill="white" text-anchor="middle">IRQ</text><animateMotion path="M83 117L160 43" dur="3s" repeatCount="indefinite"/></g></svg></div>

1. Driver allocates and maps a DMA buffer.
2. Driver programs the device with its DMA address.
3. Device initiates data transfer into system RAM.
4. Device generates an interrupt.
5. Driver processes the received data.

**Bus mastering** allows a PCI device to initiate transactions independently of the CPU.

In Linux:

```c
pci_set_master(pdev);
```

This enables bus mastering for the PCI device.

## 14. PCI interrupts: INTx, MSI and MSI-X

| Feature | INTx | MSI | MSI-X |
|---|---|---|---|
| Mechanism | Legacy interrupt signal | Memory write message | Memory write message |
| Shared interrupt | Possible | No | No |
| Maximum vectors per function | One active pin | 32 | 2048 |
| Independent vector configuration | No | Limited | Yes |
| Modern usage | Legacy devices | Common | High-performance devices |

MSI-X is particularly useful for GPUs, NVMe devices and Ethernet controllers with multiple hardware queues.

## 15. Linux PCI driver initialization flow

A typical Linux PCI driver uses the following APIs:

| Linux API | Purpose |
|---|---|
| `pci_register_driver()` | Registers PCI driver |
| `probe()` | Called when a matching device is found |
| `pci_enable_device()` | Enables device resources |
| `pci_request_regions()` | Reserves device resources |
| `dma_set_mask_and_coherent()` | Configures DMA addressing capability |
| `pci_set_master()` | Enables bus mastering |
| `pci_iomap()` | Maps BAR into kernel virtual memory |
| `pci_alloc_irq_vectors()` | Allocates interrupt vectors |
| `request_irq()` | Registers interrupt handler |
| `readl()` / `writel()` | Accesses hardware registers |
| `remove()` | Releases device resources |

#### Important Linux PCI source files

```text
drivers/pci/
├── probe.c          Device enumeration
├── pci.c            Core PCI functionality
├── pci-driver.c     Driver matching
├── access.c         Configuration access
├── setup-res.c      Resource assignment
├── setup-bus.c      Bus resource management
├── msi/             MSI/MSI-X management
├── controller/      Host controller drivers
└── pcie/            PCIe-specific services
```

## 16. Top 30 PCI and PCIe interview questions

| Question | Short answer |
|---|---|
| 1. What is PCI? | Standard peripheral interconnect. |
| 2. PCI vs PCIe? | Parallel shared bus versus serial point-to-point links. |
| 3. What is a root complex? | Connects the CPU/memory subsystem to PCIe. |
| 4. What is an endpoint? | A peripheral such as a GPU or NIC. |
| 5. What is a PCIe switch? | Routes transactions between PCIe ports. |
| 6. What is a PCI bridge? | Connects PCI bus segments or hierarchies. |
| 7. What is BAR? | Describes device memory or I/O resources. |
| 8. What is BDF? | Bus, Device and Function. |
| 9. What is enumeration? | Discovery and configuration of devices. |
| 10. What is configuration space? | Standard device identification and control registers. |
| 11. How does PCI detect devices? | Reads configuration space and Vendor IDs. |
| 12. What is bus mastering? | Allows devices to initiate transactions. |
| 13. What is DMA? | Direct data transfer between devices and memory. |
| 14. What is MMIO? | Accessing device registers using memory addresses. |
| 15. What is MSI? | Interrupt generated through a memory write message. |
| 16. MSI vs MSI-X? | MSI-X supports more independently configurable vectors. |
| 17. What is TLP? | Transaction Layer Packet. |
| 18. What is DLLP? | Data Link Layer Packet. |
| 19. What is a PCIe lane? | One TX and one RX differential pair. |
| 20. What is PCIe x16? | A link containing 16 lanes. |
| 21. What is LTSSM? | Link Training and Status State Machine. |
| 22. What is flow control? | Credit-based mechanism preventing receiver-buffer overflow. |
| 23. What is a posted transaction? | Transaction not requiring a completion. |
| 24. What is IOMMU? | Translates and restricts device DMA addresses. |
| 25. What is SR-IOV? | Exposes virtual functions from a physical PCIe function. |
| 26. What is hot-plug? | Adding or removing supported devices while running. |
| 27. What is AER? | Advanced Error Reporting. |
| 28. What is ECAM? | Memory-mapped PCIe configuration access mechanism. |
| 29. What is ASPM? | Active State Power Management. |
| 30. What is FLR? | Function Level Reset. |

## 17. Advanced scenario-based interview questions

#### How does the OS determine BAR size?

During resource discovery:

1. Save the original BAR value and disable relevant address decoding.
2. Write all ones into the BAR.
3. Read back the implemented address bits.
4. Mask the attribute bits.
5. Calculate the size using the inverted address mask plus one.
6. Restore or assign the BAR value.

Example:

```text
BAR address mask = 0xFFFFF000
Size             = ~0xFFFFF000 + 1
                 = 0x1000
                 = 4096 bytes
```

A 64-bit BAR requires processing both BAR registers.

#### What happens when two traditional PCI devices request the bus simultaneously?

The arbiter grants bus ownership to one initiator. The other device waits until it receives its grant.

PCIe does not use this shared electrical bus arbitration mechanism.

#### What is PCIe link training?

The LTSSM establishes communication, negotiates link width and speed, and brings the link into an operational state.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0;text-align:center"><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Detect</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Polling</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">Configuration</div><div style="padding:4px">↓</div><div style="border:1px solid #94a3b8;border-radius:6px;padding:9px;background:#64748b0c">L0 — Active communication</div></div>

*Simplified successful link-training path.*

Other important states include Recovery, L0s, L1, L2 and Disabled.

#### What is the difference between BAR and configuration space?

- **Configuration space:** Used for device discovery, identification and configuration.
- **BAR-mapped space:** Used for accessing device-specific registers and memory.

#### How does ECAM work?

Each PCIe function is allocated a 4 KB configuration-space window.

For an ECAM base corresponding to bus zero:

```c
address = ecam_base
        + (bus << 20)
        + (device << 15)
        + (function << 12)
        + offset;
```

The PCI host controller converts the access into a configuration transaction. Platform-specific addressing details may vary.

#### What is the difference between DMA and MMIO?

| MMIO | DMA |
|---|---|
| CPU initiates access | Device initiates access |
| Normally device registers or memory | Normally system-memory buffers |
| CPU executes load/store instructions | Device DMA engine performs transfer |
| Used for control and configuration | Used for bulk data movement |

#### How does IOMMU protect against faulty PCI devices?

The IOMMU restricts which memory pages a device is permitted to access through DMA.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 170" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="7" y="50" width="92" height="50" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="53" y="72" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">PCIe Device</text><text x="53" y="86" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">DMA request</text><rect x="124" y="50" width="92" height="50" rx="6" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="72" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">IOMMU</text><text x="170" y="86" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Translation</text><rect x="241" y="8" width="92" height="55" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="287" y="32.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Allowed RAM</text><text x="287" y="46.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Accessible</text><rect x="241" y="101" width="92" height="55" rx="6" fill="#dc2626" fill-opacity=".12" stroke="#dc2626"/><text x="287" y="125.5" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Protected RAM</text><text x="287" y="139.5" font-size="11" font-weight="normal" text-anchor="middle" fill="currentColor">Blocked</text><path d="M99 75H124L117 69M124 75L117 81" stroke="#64748b" stroke-width="2" fill="none"/><path d="M216 64L241 35L231 37M241 35L239 45" stroke="#16a34a" stroke-width="2" fill="none"/><path d="M216 86L235 121" stroke="#dc2626" stroke-dasharray="4 3" stroke-width="2"/><path d="M230 115L240 125M240 115L230 125" stroke="#dc2626" stroke-width="2"/></svg></div>

This is particularly important in virtualization, device passthrough and VFIO.

#### What is SR-IOV?

Single Root I/O Virtualization allows one physical PCIe function to expose multiple virtual functions.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 190" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img"><rect x="70" y="5" width="200" height="32" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="25" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Physical PCIe Ethernet Controller</text><path d="M170 37V47" stroke="#64748b" stroke-width="2" fill="none"/><rect x="90" y="47" width="160" height="30" rx="6" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="66" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">Physical Function (PF)</text><path d="M170 77V93M57 93H283M57 93V105M170 93V105M283 93V105" stroke="#64748b" stroke-width="2" fill="none"/><rect x="14" y="105" width="86" height="30" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="57" y="124" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">VF 1</text><path d="M57 135V151" stroke="#64748b" stroke-width="2" fill="none"/><rect x="14" y="151" width="86" height="30" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="57" y="170" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">VM 1</text><rect x="127" y="105" width="86" height="30" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="124" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">VF 2</text><path d="M170 135V151" stroke="#64748b" stroke-width="2" fill="none"/><rect x="127" y="151" width="86" height="30" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="170" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">VM 2</text><rect x="240" y="105" width="86" height="30" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="283" y="124" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">VF 3</text><path d="M283 135V151" stroke="#64748b" stroke-width="2" fill="none"/><rect x="240" y="151" width="86" height="30" rx="6" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="283" y="170" font-size="11" font-weight="bold" text-anchor="middle" fill="currentColor">VM 3</text></svg></div>

Each virtual machine can access its assigned virtual function with reduced hypervisor involvement.

## 18. How to debug PCI devices in Linux?

| Command | Purpose |
|---|---|
| `lspci` | List PCI devices |
| `lspci -nn` | Display Vendor and Device IDs |
| `lspci -vvv` | Detailed device capabilities |
| `lspci -t` | Display PCI topology |
| `lspci -k` | Show associated kernel drivers |
| `lspci -xxx` | Dump conventional configuration space |
| `lspci -xxxx` | Dump extended configuration space |
| `dmesg \| grep -i pci` | Check PCI kernel logs |
| `cat /proc/interrupts` | Check interrupt activity |
| `ls /sys/bus/pci/devices/` | List PCI sysfs devices |

#### Common PCI issues

| Issue | Possible reason |
|---|---|
| Device not detected | Power, reset, reference clock or link-training failure |
| Vendor ID returns `0xFFFF` | Device absent or configuration access failure |
| Driver probe not called | Driver ID mismatch |
| BAR allocation failed | Insufficient address space |
| DMA not working | Bus mastering disabled, DMA mapping or IOMMU issue |
| Interrupt not received | MSI configuration, masking or driver issue |
| Low throughput | Reduced lane width or link speed |
| Device intermittently disconnects | Signal integrity, power or link errors |
| MMIO read fails | Invalid BAR mapping, device state or memory decoding disabled |

## 19. PCI vs other communication protocols

| Feature | UART | I2C | SPI | CAN | PCIe |
|---|---|---|---|---|---|
| Communication | Serial | Serial | Serial | Serial | Serial |
| Topology | Point-to-point | Shared bus | Shared signals + CS | Multi-node bus | Switched hierarchy |
| Clock | Asynchronous | Synchronous | Synchronous | Asynchronous bit synchronization | Embedded clock |
| Addressing | None | Device address | Chip select | Message ID | BDF and memory address |
| Standard enumeration | No | No | No | No | Yes |
| Native bus mastering | No | No | No | No | Yes |
| Typical application | Debug console | Sensors | Flash | Automotive | GPU, SSD, NIC |

## 20. PCI — Quick interview revision

- **PCI:** Parallel shared bus.
- **PCIe:** Serial, full-duplex, point-to-point interconnect.
- **BAR:** Device address resources.
- **BDF:** Device identification.
- **Enumeration:** Device discovery and configuration.
- **MMIO:** CPU accessing device registers.
- **DMA:** Device transferring data directly to or from memory.
- **MSI/MSI-X:** Message-based interrupts.
- **TLP:** Transaction packet.
- **DLLP:** Link management packet.
- **LTSSM:** Link training state machine.
- **IOMMU:** DMA translation and protection.
- **SR-IOV:** Hardware-assisted I/O virtualization.
- **ECAM:** Configuration-space access.
- **AER:** Error reporting.

**One-line interview answer:** PCI is a standardized peripheral interconnect that provides device discovery, configuration, register access, DMA and interrupt support, while PCIe replaces the traditional shared parallel bus with high-speed serial, packet-based, point-to-point links.

*The animated diagrams are simplified conceptual simulations, rather than actual hardware signal captures. PCIe bandwidth figures are theoretical, consistent with PCI-SIG specifications.*

**References:** [PCI-SIG](https://pcisig.com/), [Linux PCI driver documentation](https://docs.kernel.org/PCI/pci.html), [Linux MSI driver guide](https://docs.kernel.org/PCI/msi-howto.html).



### all about Ethernet {M}

# Ethernet Protocol – Complete Interview Guide

## 1. What is Ethernet?

Ethernet is a wired networking technology standardized under **IEEE 802.3**, used to communicate between multiple devices over a Local Area Network (LAN).

Ethernet primarily operates at two layers of the OSI model:

- **Layer 1 (Physical layer):** Electrical or optical signal transmission.
- **Layer 2 (Data Link layer):** MAC addressing, Ethernet framing and error detection.

Unlike SPI, I2C or UART, Ethernet is designed for high-speed network communication between independent devices.

| Parameter | Ethernet |
|---|---|
| Standard | IEEE 802.3 |
| Communication | Frame-based |
| Addressing | 48-bit MAC address |
| Speed | 10 Mbps to hundreds of Gbps and beyond |
| Communication mode | Half-duplex or full-duplex |
| Topology | Typically switched star |
| Error detection | CRC-32 |
| Master/slave | No fixed master or slave |
| Medium | Twisted-pair copper, optical fiber |
| Standard MTU | 1500 bytes |

## 2. Why do we need Ethernet?

- High-speed data communication.
- Connect multiple independent devices.
- Longer communication distances than typical board-level protocols.
- Support for TCP/IP, UDP, HTTP and other networking protocols.
- Simultaneous transmission and reception in full-duplex mode.
- Scalable communication using Ethernet switches.
- Widely supported hardware and software.

Ethernet is used in computers, servers, industrial automation, automotive systems, embedded Linux, aerospace and IoT devices.

## 3. How do multiple devices connect in Ethernet?

Modern Ethernet uses a switch to connect multiple devices. Every device has its own MAC address and can independently transmit or receive data.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 325" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Green: PC → Sensor. Blue: MCU → Server. Independent links allow simultaneous frame transmission."><rect x="4" y="9" width="120" height="55" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="64" y="33.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device A: PC</text><text x="64" y="48.5" text-anchor="middle" font-size="9" fill="currentColor">MAC: ...:01</text><rect x="216" y="9" width="120" height="55" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="276" y="33.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device B: MCU</text><text x="276" y="48.5" text-anchor="middle" font-size="9" fill="currentColor">MAC: ...:02</text><rect x="100" y="143" width="140" height="48" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="164" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet switch</text><text x="170" y="179" text-anchor="middle" font-size="9" fill="currentColor">MAC forwarding table</text><rect x="4" y="265" width="120" height="53" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="64" y="288.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device C: Server</text><text x="64" y="303.5" text-anchor="middle" font-size="9" fill="currentColor">MAC: ...:03</text><rect x="216" y="265" width="120" height="53" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="276" y="288.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device D: Sensor</text><text x="276" y="303.5" text-anchor="middle" font-size="9" fill="currentColor">MAC: ...:04</text><path d="M64 64V112H121V143L170 167L219 191V227H276V265" fill="none" stroke="#16a34a" stroke-width="2" /><path d="M276 64V112H219V143L170 167L121 191V227H64V265" fill="none" stroke="#3b82f6" stroke-width="2" stroke-dasharray="4 4"/><g><rect x="-15" y="-7" width="30" height="14" rx="3" fill="#16a34a"/><text y="3" text-anchor="middle" font-size="8" fill="white" font-weight="bold">DATA</text><animateMotion path="M64 64V112H121V143L170 167L219 191V227H276V265" dur="3s" begin="0s" repeatCount="indefinite"/></g><g><rect x="-15" y="-7" width="30" height="14" rx="3" fill="#2563eb"/><text y="3" text-anchor="middle" font-size="8" fill="white" font-weight="bold">DATA</text><animateMotion path="M276 64V112H219V143L170 167L121 191V227H64V265" dur="3.5s" begin="-1s" repeatCount="indefinite"/></g></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Green: PC → Sensor. Blue: MCU → Server. Independent links allow simultaneous frame transmission.</div></div>

Suppose Device A wants to communicate with Device D.

| Device | MAC address | Switch port |
|---|---|---|
| Device A | 00:11:22:33:44:01 | Port 1 |
| Device B | 00:11:22:33:44:02 | Port 2 |
| Device C | 00:11:22:33:44:03 | Port 3 |
| Device D | 00:11:22:33:44:04 | Port 4 |

The switch learns source MAC addresses from incoming frames and maintains a MAC address table.

When Device A sends a frame to Device D, the switch checks the destination MAC address and forwards the frame to Port 4 if the destination is known.

An unknown unicast destination is normally flooded to other forwarding ports within the same VLAN.

## 4. Ethernet hardware architecture

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 350" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Example SoC with integrated MAC and external PHY. The PHY may also be integrated into the SoC."><rect x="65" y="12" width="210" height="48" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="33" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">CPU / Microcontroller</text><text x="170" y="48" text-anchor="middle" font-size="9" fill="currentColor">Application + TCP/IP stack</text><rect x="65" y="77" width="210" height="48" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="98" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">RAM + DMA controller</text><text x="170" y="113" text-anchor="middle" font-size="9" fill="currentColor">TX and RX buffers</text><rect x="65" y="142" width="210" height="48" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="163" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet MAC</text><text x="170" y="178" text-anchor="middle" font-size="9" fill="currentColor">Framing, MAC addressing, CRC</text><rect x="65" y="254" width="210" height="48" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="170" y="275" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet PHY</text><text x="170" y="290" text-anchor="middle" font-size="9" fill="currentColor">Physical signal conversion</text><path d="M170 60V77M170 125V142M170 190V254" fill="none" stroke="#94a3b8" stroke-width="2" /><text x="220" y="72" text-anchor="middle" font-size="9" fill="currentColor">System bus</text><text x="202" y="137" text-anchor="middle" font-size="9" fill="currentColor">DMA</text><text x="223" y="221" text-anchor="middle" font-size="10" fill="currentColor">MII/RMII/RGMII</text><path d="M65 166H38V278H65" fill="none" stroke="#d97706" stroke-width="2" stroke-dasharray="4 3"/><text x="31" y="245" transform="rotate(-90 31 245)" font-size="10" fill="#d97706">MDIO/MDC</text><path d="M170 302V325" fill="none" stroke="#16a34a" stroke-width="2" /><text x="228" y="340" text-anchor="middle" font-size="10" fill="currentColor">Cable / magnetics</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Example SoC with integrated MAC and external PHY. The PHY may also be integrated into the SoC.</div></div>

| Component | Responsibility |
|---|---|
| CPU | Runs application and network stack |
| MAC | Frame generation, filtering and CRC |
| PHY | Converts digital data into physical signals and vice versa |
| DMA | Transfers data between memory and Ethernet controller |
| MDIO | Reads and writes PHY registers |
| MDC | Clock for MDIO communication |
| Magnetics | Electrical isolation for typical BASE-T interfaces |
| RJ45 | Common copper Ethernet connector |
| Switch | Forwards frames between devices |

## 5. How does Ethernet work? Complete end-to-end data flow

Suppose an embedded Linux board sends "HELLO" to a server on the same network using UDP.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 372" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Protocol encapsulation."><rect x="52" y="4" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="24" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Application</text><text x="170" y="39" text-anchor="middle" font-size="9" fill="currentColor">HELLO</text><path d="M170 50V66" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="66" width="236" height="46" rx="7" fill="#d97706" fill-opacity=".10" stroke="#d97706"/><text x="170" y="86" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Transport layer – UDP</text><text x="170" y="101" text-anchor="middle" font-size="9" fill="currentColor">UDP header + HELLO</text><path d="M170 112V128" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="128" width="236" height="46" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="170" y="148" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Network layer – IP</text><text x="170" y="163" text-anchor="middle" font-size="9" fill="currentColor">IP header + UDP header + HELLO</text><path d="M170 174V190" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="190" width="236" height="46" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="210" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Data link layer – Ethernet MAC</text><text x="170" y="225" text-anchor="middle" font-size="9" fill="currentColor">MAC header + IP packet + padding + FCS</text><path d="M170 236V252" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="252" width="236" height="46" rx="7" fill="#9333ea" fill-opacity=".10" stroke="#9333ea"/><text x="170" y="272" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Physical layer – PHY</text><text x="170" y="287" text-anchor="middle" font-size="9" fill="currentColor">Encoded electrical / optical signals</text><path d="M170 298V314" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="314" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="341" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet cable → Switch → Destination</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Protocol encapsulation.</div></div>

#### Live sender-to-receiver data flow

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 322" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustrative animation — not a capture of actual network traffic."><text x="65" y="17" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">Transmitter</text><text x="275" y="17" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">Receiver</text><path d="M65 49V276H275V49" fill="none" stroke="#16a34a" stroke-width="2" /><rect x="8" y="28" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="65" y="46" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Application</text><text x="65" y="61" text-anchor="middle" font-size="9" fill="currentColor">HELLO</text><rect x="8" y="92" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="65" y="110" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">TCP/IP stack</text><text x="65" y="125" text-anchor="middle" font-size="9" fill="currentColor">Create packet</text><rect x="8" y="156" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="65" y="174" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DMA + MAC</text><text x="65" y="189" text-anchor="middle" font-size="9" fill="currentColor">Build frame</text><rect x="8" y="220" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="65" y="238" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">PHY TX</text><text x="65" y="253" text-anchor="middle" font-size="9" fill="currentColor">Encode signals</text><rect x="218" y="28" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="275" y="46" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Application</text><text x="275" y="61" text-anchor="middle" font-size="9" fill="currentColor">HELLO received</text><rect x="218" y="92" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="275" y="110" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">TCP/IP stack</text><text x="275" y="125" text-anchor="middle" font-size="9" fill="currentColor">Process packet</text><rect x="218" y="156" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="275" y="174" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">MAC + DMA</text><text x="275" y="189" text-anchor="middle" font-size="9" fill="currentColor">Validate frame</text><rect x="218" y="220" width="114" height="42" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="275" y="238" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">PHY RX</text><text x="275" y="253" text-anchor="middle" font-size="9" fill="currentColor">Decode signals</text><rect x="132" y="263" width="76" height="26" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="280" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Switch</text><text x="170" y="310" text-anchor="middle" font-size="10" fill="currentColor">Physical Ethernet links</text><g><rect x="-15" y="-7" width="30" height="14" rx="3" fill="#16a34a"/><text y="3" text-anchor="middle" font-size="8" fill="white" font-weight="bold">DATA</text><animateMotion path="M65 49V276H275V49" dur="7s" begin="0s" repeatCount="indefinite"/></g></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Illustrative animation — not a capture of actual network traffic.</div></div>

1. Application generates data using a socket.
2. UDP adds source and destination port numbers.
3. IP adds source and destination IP addresses.
4. ARP resolves the destination IPv4 address to a MAC address, if not already cached.
5. Ethernet header is added to the packet.
6. Driver prepares TX DMA descriptors.
7. MAC transmits the Ethernet frame and typically generates the FCS.
8. PHY encodes data into physical signals.
9. Switch forwards the frame to the destination port.
10. Receiver PHY decodes the signals.
11. Receiver MAC validates the frame.
12. DMA transfers received data into RAM.
13. Network stack processes the headers.
14. Destination application receives "HELLO".

For a destination outside the local network, the Ethernet destination MAC is typically the MAC address of the next-hop router.

## 6. Ethernet frame format

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 126" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Standard untagged Ethernet II transmission. Fields not to scale; preamble, SFD and inter-frame gap are excluded from MAC frame size."><rect x="2" y="12" width="46" height="46" rx="2" fill="#64748b" fill-opacity=".15" stroke="#64748b"/><text x="25" y="30" text-anchor="middle" font-size="9" font-weight="bold" fill="currentColor">PRE</text><text x="25" y="45" text-anchor="middle" font-size="9" fill="currentColor">7 B</text><rect x="48" y="12" width="33" height="46" rx="2" fill="#64748b" fill-opacity=".15" stroke="#64748b"/><text x="64.5" y="30" text-anchor="middle" font-size="9" font-weight="bold" fill="currentColor">SFD</text><text x="64.5" y="45" text-anchor="middle" font-size="9" fill="currentColor">1 B</text><rect x="81" y="12" width="65" height="46" rx="2" fill="#2563eb" fill-opacity=".15" stroke="#2563eb"/><text x="113.5" y="30" text-anchor="middle" font-size="9" font-weight="bold" fill="currentColor">DST MAC</text><text x="113.5" y="45" text-anchor="middle" font-size="9" fill="currentColor">6 B</text><rect x="146" y="12" width="65" height="46" rx="2" fill="#2563eb" fill-opacity=".15" stroke="#2563eb"/><text x="178.5" y="30" text-anchor="middle" font-size="9" font-weight="bold" fill="currentColor">SRC MAC</text><text x="178.5" y="45" text-anchor="middle" font-size="9" fill="currentColor">6 B</text><rect x="211" y="12" width="44" height="46" rx="2" fill="#9333ea" fill-opacity=".15" stroke="#9333ea"/><text x="233" y="30" text-anchor="middle" font-size="9" font-weight="bold" fill="currentColor">Type</text><text x="233" y="45" text-anchor="middle" font-size="9" fill="currentColor">2 B</text><rect x="255" y="12" width="83" height="46" rx="2" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="296.5" y="30" text-anchor="middle" font-size="9" font-weight="bold" fill="currentColor">Payload</text><text x="296.5" y="45" text-anchor="middle" font-size="9" fill="currentColor">46–1500 B</text><path d="M338 60V68H2V77" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/><rect x="2" y="78" width="80" height="39" rx="7" fill="#d97706" fill-opacity=".10" stroke="#d97706"/><text x="42" y="94.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">FCS / CRC</text><text x="42" y="109.5" text-anchor="middle" font-size="9" fill="currentColor">4 B</text><rect x="91" y="78" width="112" height="39" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="147" y="94.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Inter-frame gap</text><text x="147" y="109.5" text-anchor="middle" font-size="9" fill="currentColor">96 bit times</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Standard untagged Ethernet II transmission. Fields not to scale; preamble, SFD and inter-frame gap are excluded from MAC frame size.</div></div>

| Field | Size | Purpose |
|---|---:|---|
| Preamble | 7 bytes | Synchronization |
| SFD | 1 byte | Start frame delimiter |
| Destination MAC | 6 bytes | Receiver address |
| Source MAC | 6 bytes | Sender address |
| EtherType/Length | 2 bytes | Protocol identification or length |
| Payload + padding | 46–1500 bytes | Actual data and optional padding |
| FCS | 4 bytes | CRC-32 error detection |

**Minimum frame size:** 64 bytes.

**Maximum standard untagged frame size:** 1518 bytes.

**Maximum single VLAN-tagged frame size:** 1522 bytes.

**Inter-frame gap:** Nominally 96 bit times.

## 7. Ethernet speeds and types

| Standard | Speed | Typical medium |
|---|---:|---|
| 10BASE-T | 10 Mbps | Copper |
| 100BASE-TX | 100 Mbps | Copper |
| 1000BASE-T | 1 Gbps | Copper |
| 2.5GBASE-T | 2.5 Gbps | Copper |
| 5GBASE-T | 5 Gbps | Copper |
| 10GBASE-T | 10 Gbps | Copper |
| 100BASE-T1 | 100 Mbps | Single twisted pair |
| 1000BASE-T1 | 1 Gbps | Single twisted pair |
| 100GBASE-SR4 | 100 Gbps | Optical fiber |

Typical 100BASE-TX and 1000BASE-T copper links support distances up to 100 meters with appropriate cabling.

## 8. MAC-to-PHY interfaces: MII, RMII, GMII, RGMII and SGMII

These interfaces connect the Ethernet MAC controller to the Ethernet PHY.

| Interface | Data width | Typical clock | Maximum speed |
|---|---|---|---|
| MII | 4-bit | 25 MHz | 100 Mbps |
| RMII | 2-bit | 50 MHz | 100 Mbps |
| GMII | 8-bit | 125 MHz | 1 Gbps |
| RGMII | 4-bit DDR | 125 MHz | 1 Gbps |
| SGMII | Serial | 1.25 Gbaud | 1 Gbps |

RGMII transfers data on both rising and falling clock edges.

**4 × 2 × 125 MHz = 1 Gbps**

#### What are MDIO and MDC?

MDIO is a management interface used to configure and monitor Ethernet PHYs.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 185" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Data interface and management interface are independent."><rect x="8" y="42" width="102" height="100" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="59" y="96" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet MAC</text><rect x="233" y="42" width="100" height="100" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="283" y="96" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet PHY</text><path d="M110 65H233M225 61L233 65L225 69M118 61L110 65L118 69" fill="none" stroke="#2563eb" stroke-width="2" /><text x="171" y="55" text-anchor="middle" font-size="10" fill="currentColor">RGMII data</text><path d="M110 101H233M225 97L233 101L225 105M118 97L110 101L118 105" fill="none" stroke="#d97706" stroke-width="2" /><text x="171" y="91" text-anchor="middle" font-size="11" fill="currentColor">MDIO</text><path d="M110 131H233M225 127L233 131L225 135" fill="none" stroke="#d97706" stroke-width="2" /><text x="171" y="123" text-anchor="middle" font-size="11" fill="currentColor">MDC</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Data interface and management interface are independent.</div></div>

MDIO is used for reading the PHY ID, checking link status, resetting the PHY, configuring speed, duplex mode and auto-negotiation.

A standard MDIO bus can address up to 32 PHY addresses.

## 9. How does Ethernet handle collisions?

Traditional shared-medium, half-duplex Ethernet uses **CSMA/CD — Carrier Sense Multiple Access with Collision Detection**.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 245" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Traditional shared half-duplex Ethernet collision handling."><rect x="10" y="10" width="92" height="36" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="56" y="32" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device A</text><rect x="238" y="10" width="92" height="36" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="284" y="32" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device B</text><path d="M56 46V85H284V46" fill="none" stroke="#94a3b8" stroke-width="2" /><path d="M56 85H151M143 80L151 85L143 90" fill="none" stroke="#2563eb" stroke-width="2" /><path d="M284 85H189M197 80L189 85L197 90" fill="none" stroke="#16a34a" stroke-width="2" /><circle cx="170" cy="85" r="17" fill="#dc2626" fill-opacity=".13" stroke="#dc2626"/><text x="170" y="92" font-size="22" font-weight="bold" text-anchor="middle" fill="#dc2626">×</text><text x="170" y="119" text-anchor="middle" font-size="11" fill="currentColor">Collision detected</text><rect x="40" y="131" width="260" height="27" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="148.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Stop transmission and send jam signal</text><rect x="40" y="168" width="260" height="27" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="185.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Wait for random backoff period</text><rect x="40" y="205" width="260" height="27" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="222.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Sense medium and retry</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Traditional shared half-duplex Ethernet collision handling.</div></div>

Both devices listen before transmitting. If a collision occurs, they stop, wait for a randomized backoff interval and retry.

**Modern full-duplex switched Ethernet does not use CSMA/CD because each link supports independent transmission and reception without collisions.**

## 10. Hub vs Switch vs Router

| Feature | Hub | Switch | Router |
|---|---|---|---|
| OSI layer | Layer 1 | Layer 2 | Layer 3 |
| Address used | None | MAC | IP |
| Forwarding | Repeats signals to ports | Selects destination port | Selects destination network |
| Collision domain | Shared | Separate per port | Separate per interface |
| Typical duplex | Half | Full | Full |
| Intelligence | Low | Medium | High |

## 11. MAC address vs IP address

| MAC address | IP address |
|---|---|
| Layer 2 | Layer 3 |
| Typically 48 bits | IPv4: 32 bits, IPv6: 128 bits |
| Identifies a network interface on a link | Provides logical network addressing |
| Used by switches | Used by routers |
| Local-link delivery | Communication across networks |
| Can be hardware-assigned or software-configured | Static or dynamically configured |

Example:

```text
MAC: 00:11:22:33:44:55
IP:  192.168.1.10
```

## 12. What is ARP?

ARP stands for Address Resolution Protocol. It resolves a local IPv4 address to a MAC address.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 210" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Animated ARP request and response."><rect x="5" y="5" width="125" height="48" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="67.5" y="26" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device A</text><text x="67.5" y="41" text-anchor="middle" font-size="9" fill="currentColor">192.168.1.10</text><rect x="210" y="5" width="125" height="48" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="272.5" y="26" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Device B</text><text x="272.5" y="41" text-anchor="middle" font-size="9" fill="currentColor">192.168.1.20</text><path d="M67 53V185M272 53V185" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><path d="M67 88H272L264 83M272 88L264 93" fill="none" stroke="#d97706" stroke-width="2" /><path d="M272 151H67L75 146M67 151L75 156" fill="none" stroke="#16a34a" stroke-width="2" /><text x="170" y="72" text-anchor="middle" font-size="10" font-weight="bold" fill="currentColor">ARP request (broadcast)</text><text x="170" y="111" text-anchor="middle" font-size="10" fill="currentColor">Who has 192.168.1.20?</text><text x="170" y="136" text-anchor="middle" font-size="10" font-weight="bold" fill="currentColor">ARP reply (unicast)</text><text x="170" y="175" text-anchor="middle" font-size="10" fill="currentColor">My MAC is 00:11:22:33:44:20</text><circle r="6" fill="#d97706"><animateMotion path="M67 88H272" dur="4s" keyPoints="0;1;1" keyTimes="0;.5;1" calcMode="linear" repeatCount="indefinite"/></circle><circle r="6" fill="#16a34a"><animateMotion path="M272 151H67" dur="4s" keyPoints="0;0;1" keyTimes="0;.5;1" calcMode="linear" repeatCount="indefinite"/></circle><text x="170" y="201" text-anchor="middle" font-size="10" fill="currentColor">Device A updates its ARP cache.</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Animated ARP request and response.</div></div>

The ARP request is broadcast within the local VLAN. The intended device normally returns its MAC address in a unicast reply. The sender caches this information for future communication.

IPv6 uses Neighbor Discovery instead of ARP.

## 13. Linux Ethernet driver architecture

This is particularly important for Embedded Linux, BSP and device driver interviews.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 558" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Linux Ethernet TX/RX architecture."><rect x="52" y="4" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="24" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">User-space application</text><text x="170" y="39" text-anchor="middle" font-size="9" fill="currentColor">socket(), send(), recv()</text><path d="M170 50V66" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="66" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="86" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">System call interface</text><text x="170" y="101" text-anchor="middle" font-size="9" fill="currentColor">User space → Kernel space</text><path d="M170 112V128" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="128" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="148" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Linux network stack</text><text x="170" y="163" text-anchor="middle" font-size="9" fill="currentColor">TCP / UDP / IP / ARP</text><path d="M170 174V190" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="190" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="210" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Network device layer</text><text x="170" y="225" text-anchor="middle" font-size="9" fill="currentColor">struct net_device, struct sk_buff</text><path d="M170 236V252" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="252" width="236" height="46" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="272" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet MAC driver</text><text x="170" y="287" text-anchor="middle" font-size="9" fill="currentColor">ndo_start_xmit(), NAPI, IRQ</text><path d="M170 298V314" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="314" width="236" height="46" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="334" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DMA descriptor ring</text><text x="170" y="349" text-anchor="middle" font-size="9" fill="currentColor">TX / RX buffers in RAM</text><path d="M170 360V376" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="376" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="396" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet MAC hardware</text><text x="170" y="411" text-anchor="middle" font-size="9" fill="currentColor">Framing, filtering, CRC</text><path d="M170 422V438" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="438" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="458" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Ethernet PHY</text><text x="170" y="473" text-anchor="middle" font-size="9" fill="currentColor">Signal encoding and decoding</text><path d="M170 484V500" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="52" y="500" width="236" height="46" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="520" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">Physical Ethernet link</text><text x="170" y="535" text-anchor="middle" font-size="9" fill="currentColor">Copper / Optical fiber</text></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">Linux Ethernet TX/RX architecture.</div></div>

#### Important Linux Ethernet driver functions

| Function/API | Purpose |
|---|---|
| `probe()` | Initialize controller and resources |
| `alloc_etherdev()` | Allocate Ethernet network device |
| `register_netdev()` | Register network interface |
| `ndo_open()` | Start interface |
| `ndo_stop()` | Stop interface |
| `ndo_start_xmit()` | Transmit packet |
| `dma_map_single()` | Map buffer for DMA |
| `napi_schedule()` | Schedule NAPI processing |
| `napi_gro_receive()` | Submit received packet through GRO |
| `netif_carrier_on()` | Report link availability |
| `netif_stop_queue()` | Stop TX queue |
| `netif_wake_queue()` | Resume TX queue |
| `phy_connect()` | Connect MAC driver to PHY using PHYLIB |

PHYLIB and phylink provide infrastructure for PHY management and link configuration.

## 14. How does Ethernet DMA work?

DMA allows Ethernet hardware to read and write packet buffers without the CPU manually copying every byte.

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><svg viewBox="0 0 340 225" width="100%" style="display:block;max-width:680px;margin:auto;color:inherit" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="DMA processes descriptors sequentially and wraps around the ring."><rect x="7" y="6" width="326" height="44" rx="7" fill="#64748b" fill-opacity=".10" stroke="#64748b"/><text x="170" y="25" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">CPU / Ethernet driver</text><text x="170" y="40" text-anchor="middle" font-size="9" fill="currentColor">Prepare DMA descriptors</text><path d="M170 50V73" fill="none" stroke="#94a3b8" stroke-width="2" /><rect x="7" y="74" width="76" height="52" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="45" y="97" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DESC 0</text><text x="45" y="112" text-anchor="middle" font-size="9" fill="currentColor">Buffer A</text><rect x="90" y="74" width="76" height="52" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="128" y="97" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DESC 1</text><text x="128" y="112" text-anchor="middle" font-size="9" fill="currentColor">Buffer B</text><rect x="173" y="74" width="76" height="52" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="211" y="97" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DESC 2</text><text x="211" y="112" text-anchor="middle" font-size="9" fill="currentColor">Buffer C</text><rect x="256" y="74" width="76" height="52" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="294" y="97" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DESC 3</text><text x="294" y="112" text-anchor="middle" font-size="9" fill="currentColor">Buffer D</text><path d="M294 126V145H45V126" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><rect x="50" y="163" width="240" height="43" rx="7" fill="#2563eb" fill-opacity=".10" stroke="#2563eb"/><text x="170" y="181.5" text-anchor="middle" font-size="11" font-weight="bold" fill="currentColor">DMA Engine → MAC → PHY</text><text x="170" y="196.5" text-anchor="middle" font-size="9" fill="currentColor">Hardware processes packet buffers</text><g><rect x="-36" y="-27" width="72" height="50" rx="6" fill="none" stroke="#2563eb" stroke-width="3"/><animateTransform attributeName="transform" type="translate" values="45 101;128 101;211 101;294 101;45 101" calcMode="discrete" dur="4s" repeatCount="indefinite"/></g><circle r="5" fill="#2563eb"><animateMotion path="M45 126V145H170V183" dur="2s" repeatCount="indefinite"/></circle></svg><div style="text-align:center;font-size:12px;opacity:.8;margin-top:8px">DMA processes descriptors sequentially and wraps around the ring.</div></div>

A DMA descriptor typically contains:

```c
struct dma_desc {
    uint32_t status;
    uint32_t length;
    uint64_t buffer_addr;
};
```

This is an illustrative descriptor; actual layouts are hardware-specific.

**TX flow:** CPU prepares the descriptor → transfers ownership to DMA → DMA reads the packet → MAC transmits → driver reclaims the completed descriptor.

**RX flow:** Driver allocates buffers → DMA writes received packets → interrupt/NAPI processing → driver passes packets to the network stack → replenishes RX buffers.

Cache coherency, DMA mapping and memory barriers are important when transferring descriptor ownership between the CPU and hardware.

## 15. What is NAPI in Ethernet?

NAPI is a Linux networking mechanism that combines interrupt-driven notification with packet polling to improve performance under high network load.

```text
Ethernet packet received
          |
          v
     RX Interrupt
          |
          v
  Schedule NAPI processing
          |
          v
  Mask relevant interrupts
          |
          v
 Process packets in batches
          |
          v
  Network stack processing
          |
          v
  Complete poll and re-enable IRQ
  when pending work is drained
```

Without NAPI, frequent packet arrivals could generate excessive interrupts and consume CPU time.

NAPI processes multiple packets within a polling budget, reducing interrupt overhead.

## 16. Ethernet vs UART vs SPI vs I2C vs CAN

| Feature | Ethernet | UART | SPI | I2C | CAN |
|---|---|---|---|---|---|
| Speed | Mbps–Gbps+ | Typically Kbps–Mbps | MHz range | Kbps–Mbps | Kbps–Mbps |
| Addressing | MAC | None | Chip select | Device address | Message ID |
| Clock | PHY-dependent | Asynchronous | Dedicated | Dedicated | Recovered timing |
| Topology | Switched network | Point-to-point | Master/peripheral | Shared bus | Shared bus |
| Error detection | CRC-32 | Optional parity | Not inherent | ACK, no basic CRC | CRC |
| Multi-device | Yes | Limited | Yes | Yes | Yes |
| Deterministic by default | No | Application-dependent | Controller-controlled | Controller-controlled | Priority-based arbitration |
| Application | Networking | Debugging | High-speed peripherals | Sensors | Automotive/control |

## 17. Top Ethernet interview questions and answers

#### Basic interview questions

| Question | Short answer |
|---|---|
| 1. What is Ethernet? | IEEE 802.3 wired networking technology. |
| 2. Which OSI layers does Ethernet operate on? | Physical and Data Link layers. |
| 3. Is Ethernet synchronous or asynchronous? | PHY-dependent; receivers recover or synchronize to symbol timing. |
| 4. Does Ethernet have a master and slave? | No at the MAC/network level; some PHYs use timing master/slave roles. |
| 5. What is the MAC address size? | 48 bits. |
| 6. What is Ethernet MTU? | Normally 1500 bytes. |
| 7. Minimum Ethernet frame size? | 64 bytes. |
| 8. Maximum standard untagged frame size? | 1518 bytes. |
| 9. What is FCS? | Frame Check Sequence, containing a CRC-32 value. |
| 10. What is a jumbo frame? | A frame supporting a larger-than-standard payload, commonly a 9000-byte MTU. |
| 11. Does Ethernet provide ACK? | Ordinary Ethernet frames have no delivery acknowledgment. |
| 12. Does Ethernet retransmit corrupted frames? | Not normally; higher-level protocols such as TCP handle retransmission. |
| 13. What is full duplex? | Simultaneous transmission and reception. |
| 14. What is CSMA/CD? | Collision handling in shared half-duplex Ethernet. |
| 15. What is Ethernet broadcast address? | FF:FF:FF:FF:FF:FF. |
| 16. What is multicast? | Communication addressed to a group of receivers. |
| 17. What is unicast? | Communication addressed to one interface. |
| 18. Is Ethernet connection-oriented? | No, ordinary Ethernet frame delivery is connectionless. |

#### Hardware and PHY interview questions

| Question | Short answer |
|---|---|
| 19. What is an Ethernet PHY? | Hardware implementing physical-layer communication. |
| 20. What is an Ethernet MAC? | Hardware responsible for media access and Ethernet framing. |
| 21. What is MDIO? | PHY register management interface. |
| 22. What is MDC? | Management clock signal. |
| 23. What is auto-negotiation? | Selection of mutually supported link capabilities. |
| 24. What is RGMII? | Reduced-pin gigabit MAC-to-PHY interface using DDR signaling. |
| 25. What is RMII? | Reduced-pin interface commonly supporting 10/100 Mbps. |
| 26. What is SGMII? | Serial Gigabit Media Independent Interface. |
| 27. Why are Ethernet magnetics used? | Electrical isolation, coupling and common-mode noise suppression. |
| 28. What is Auto-MDI-X? | Automatic adjustment of transmit/receive pair mapping. |
| 29. Why does Ethernet use differential signals? | Improved noise immunity and reduced EMI. |
| 30. How many PHY addresses does MDIO support? | 32. |
| 31. What is PHY loopback? | Testing the transmit/receive path by internally returning signals or data. |
| 32. What is PoE? | Power over Ethernet, supplying power through compatible Ethernet cabling. |

#### Advanced Linux driver interview questions

| Question | Short answer |
|---|---|
| 33. What is `struct sk_buff`? | Linux kernel packet buffer and metadata structure. |
| 34. What is `struct net_device`? | Kernel representation of a network interface. |
| 35. What is a DMA descriptor? | Hardware-readable buffer address, length and control/status information. |
| 36. Why use descriptor rings? | Efficient continuous packet transmission and reception. |
| 37. What is NAPI? | Interrupt-assisted polling for efficient packet processing. |
| 38. What happens when the TX ring becomes full? | Driver stops the TX queue and resumes it when descriptors become available. |
| 39. What happens when the RX ring becomes full? | Incoming packets may be dropped when no receive buffers are available. |
| 40. Why are memory barriers required? | Ensure descriptor and ownership updates become visible in the correct order. |
| 41. What is interrupt coalescing? | Combining multiple packet events into fewer interrupts. |
| 42. What is checksum offloading? | Hardware calculates or verifies supported protocol checksums. |
| 43. What is TSO? | TCP Segmentation Offload. |
| 44. What is GRO? | Generic Receive Offload, combining eligible received packets in software. |
| 45. What is RSS? | Receive Side Scaling, distributing traffic across hardware RX queues. |
| 46. What is PHYLIB? | Linux infrastructure for Ethernet PHY management. |
| 47. What is phylink? | Infrastructure for coordinating MAC, PHY and link configuration. |
| 48. What is XDP? | Early packet-processing mechanism using eBPF. |

#### Networking and advanced Ethernet questions

| Question | Short answer |
|---|---|
| 49. What is EtherType? | Identifies the protocol carried in an Ethernet II frame. |
| 50. What is IPv4 EtherType? | `0x0800`. |
| 51. What is ARP EtherType? | `0x0806`. |
| 52. What is IPv6 EtherType? | `0x86DD`. |
| 53. What is VLAN? | Logical Layer 2 network segmentation. |
| 54. What is IEEE 802.1Q? | VLAN tagging standard. |
| 55. How many bytes does a VLAN tag add? | 4 bytes. |
| 56. What is STP? | Spanning Tree Protocol, preventing Layer 2 forwarding loops. |
| 57. What is Ethernet flow control? | PAUSE frames can temporarily stop transmission on a compatible link. |
| 58. What is a broadcast storm? | Excessive broadcast traffic consuming network resources. |
| 59. What is PTP? | Precision Time Protocol, standardized under IEEE 1588. |
| 60. What is TSN? | Time-Sensitive Networking for bounded-latency and time-aware communication. |
| 61. What is Automotive Ethernet? | Ethernet physical layers and networking designed for vehicle systems. |
| 62. What is EtherCAT? | Industrial real-time communication technology based on Ethernet frames. |
| 63. What is MACsec? | IEEE 802.1AE Layer 2 communication security. |
| 64. What is store-and-forward switching? | Switch receives and validates the complete frame before forwarding. |
| 65. What is cut-through switching? | Switch starts forwarding before receiving the entire frame. |

## 18. Why is the minimum Ethernet frame size 64 bytes?

In traditional 10 Mbps half-duplex Ethernet, the transmitter must remain active long enough to detect a collision originating at the far end of the permitted collision domain.

The Ethernet slot time for 10/100 Mbps half-duplex operation is 512 bit times.

**512 bits = 64 bytes**

If the payload is too short, padding is added to meet the minimum frame size.

Modern full-duplex Ethernet retains the minimum frame size for protocol compatibility.

## 19. Ethernet throughput calculation

A 1 Gbps Ethernet connection does not provide exactly 1 Gbps of application data throughput because of protocol overhead.

For standard maximum-sized untagged Ethernet frames:

| Field | Size |
|---|---:|
| Payload | 1500 bytes |
| Ethernet header | 14 bytes |
| FCS | 4 bytes |
| Preamble + SFD | 8 bytes |
| Inter-frame gap equivalent | 12 bytes |
| Total link occupancy | 1538 byte times |

<div data-ethernet-calc style="border:1px solid #94a3b8;border-radius:8px;padding:16px;margin:16px 0"><strong>Ethernet throughput calculator</strong><p><label>Link speed <select data-eth-speed><option value="100">100 Mbps</option><option value="1000" selected>1 Gbps</option><option value="10000">10 Gbps</option></select></label></p><p><label>Payload size: <span data-eth-bytes>1500</span> bytes <input data-eth-payload type="range" min="46" max="1500" step="1" value="1500" style="width:100%"></label></p><p>Maximum payload throughput: <strong data-eth-rate>975.29</strong> Mbps</p><p>Link efficiency: <strong data-eth-eff>97.53</strong>%</p><div style="height:12px;background:#94a3b8;border-radius:8px;overflow:hidden"><div data-eth-bar style="width:97.53%;height:100%;background:#16a34a"></div></div><p style="font-size:12px">Ideal continuous transmission, excluding TCP/IP overhead, VLAN tags and congestion.</p></div>

<script>
(function(){document.querySelectorAll('[data-ethernet-calc]').forEach(function(el){var speed=el.querySelector('[data-eth-speed]'),payload=el.querySelector('[data-eth-payload]');function update(){var p=Number(payload.value),s=Number(speed.value),eff=100*p/(p+38);el.querySelector('[data-eth-bytes]').textContent=p;el.querySelector('[data-eth-rate]').textContent=(s*p/(p+38)).toFixed(2);el.querySelector('[data-eth-eff]').textContent=eff.toFixed(2);el.querySelector('[data-eth-bar]').style.width=eff+'%';}speed.addEventListener('change',update);payload.addEventListener('input',update);update();});})();
</script>

At 1 Gbps, the theoretical Ethernet payload throughput is approximately **975.3 Mbps**. With ordinary IPv4 and TCP headers, the ideal TCP data throughput is approximately 949 Mbps before additional overhead.

## 20. Automotive and industrial Ethernet

**Automotive Ethernet — 100BASE-T1 / 1000BASE-T1**

Uses a single twisted pair for high-speed communication between ECUs, cameras, infotainment and ADAS systems.

**Industrial Ethernet — EtherCAT / PROFINET**

Used in robotics, PLCs, industrial automation and motion control.

**TSN — Time-Sensitive Networking**

Supports scheduled traffic, synchronization and predictable communication latency when properly configured.

**Aerospace Ethernet — AFDX / ARINC 664 Part 7**

Uses controlled traffic, virtual links and redundant networks for avionics communication.

Automotive Ethernet variants such as 100BASE-T1 and 1000BASE-T1 support full-duplex communication over a single twisted pair.

## 21. How to debug Ethernet issues in Embedded Linux?

#### Important commands

```bash
# Check available network interfaces
ip link show

# Check IP address
ip addr show eth0

# Enable Ethernet interface
ip link set eth0 up

# Check PHY link, speed and duplex
ethtool eth0

# Check hardware statistics
ethtool -S eth0

# Check Ethernet driver information
ethtool -i eth0

# Check driver initialization logs
dmesg | grep -Ei "eth|phy|mdio|stmmac"

# Check connectivity
ping 192.168.1.1

# Capture Ethernet frames
tcpdump -i eth0 -e -nn

# Check ARP/neighbor table
ip neigh show

# Check throughput using iperf3
iperf3 -c 192.168.1.20

# Check interrupt count
cat /proc/interrupts

# Check interface statistics
ip -s link show eth0
```

#### Common Ethernet issues and solutions

| Issue | Possible cause |
|---|---|
| Ethernet interface not detected | Driver probe, clock, reset or Device Tree issue |
| PHY not detected | MDIO, PHY address or power issue |
| Link down | Cable, PHY reset, magnetics or negotiation |
| Link up but ping fails | IP, ARP, routing, VLAN or firewall |
| CRC errors | Signal integrity, cable or RGMII timing |
| Low throughput | Duplex, CPU load, DMA, queue or offload configuration |
| Random packet corruption | Cache coherency or DMA mapping issue |
| TX timeout | DMA hang, descriptor ownership or interrupt issue |
| RX packet drops | Ring exhaustion or CPU processing bottleneck |
| Interrupt storm | IRQ handling or interrupt masking issue |
| Works at 100 Mbps but not 1 Gbps | Cable pairs, PHY configuration or RGMII timing |

## 22. Ethernet Device Tree example

```dts
&ethernet0 {
    status = "okay";

    phy-mode = "rgmii-id";
    phy-handle = <&ethphy0>;

    mdio {
        #address-cells = <1>;
        #size-cells = <0>;

        ethphy0: ethernet-phy@1 {
            reg = <1>;
        };
    };
};
```

| Property | Meaning |
|---|---|
| `status` | Enables Ethernet controller |
| `phy-mode` | MAC-to-PHY interface configuration |
| `phy-handle` | Reference to PHY node |
| `mdio` | PHY management bus |
| `reg` | PHY address on MDIO bus |
| `rgmii-id` | RGMII with PHY-provided internal TX and RX delays |

This is a generic Device Tree example. Clocks, interrupts, reset GPIOs, regulators and other properties depend on the actual controller and board.

## 23. Advantages and disadvantages of Ethernet

| Advantages | Disadvantages |
|---|---|
| High bandwidth | More complex hardware and software |
| Supports many devices | Higher overhead for small messages |
| Standardized and scalable | Ordinary Ethernet is not inherently deterministic |
| Full-duplex communication | Requires PHY and networking infrastructure |
| Supports TCP/IP | Potential congestion and packet drops |
| Long-distance communication | Can consume more power than simple peripheral interfaces |
| Excellent diagnostic tools | Greater network security considerations |

## 24. Most important Ethernet topics for interviews

<div style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0"><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>Ethernet MAC and PHY</span><span>Essential</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:100%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>Ethernet frame format</span><span>Essential</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:100%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>DMA and descriptor rings</span><span>Essential</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:100%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>MII, RMII, RGMII and MDIO</span><span>Essential</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:95%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>Linux Ethernet TX/RX flow</span><span>Essential</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:95%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>NAPI and interrupt handling</span><span>Essential</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:95%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>MAC addressing, switching and ARP</span><span>High</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:90%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>Auto-negotiation and link debugging</span><span>High</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:90%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>CSMA/CD and duplex modes</span><span>High</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:85%;background:#16a34a"></div></div></div><div style="margin:8px 0"><div style="display:flex;justify-content:space-between;gap:8px;font-size:13px"><span>VLAN, PTP and TSN</span><span>Advanced</span></div><div style="background:#94a3b855;height:6px;border-radius:4px;overflow:hidden"><div style="height:100%;width:80%;background:#16a34a"></div></div></div><div style="font-size:12px;opacity:.75">Suggested preparation priorities for embedded software and Linux driver interviews, not measured interview frequencies.</div></div>

## 25. Ethernet explanation in 30 seconds for an interviewer

Ethernet is an IEEE 802.3 networking technology operating at the Physical and Data Link layers. It transfers frames between devices using MAC addresses. Multiple devices communicate through switches, which maintain MAC address tables and forward frames to appropriate ports.

The Ethernet MAC handles framing, addressing and CRC, while the PHY converts digital data into physical signals. MAC and PHY communicate through interfaces such as RGMII, and PHY configuration is performed through MDIO.

In embedded Linux, Ethernet drivers use DMA descriptor rings for efficient packet transfer and NAPI for high-performance receive processing. Modern switched Ethernet supports full-duplex communication without collisions.

**References:** [IEEE 802.3 Ethernet working group](https://www.ieee802.org/3/), [Linux PHY documentation](https://docs.kernel.org/networking/phy.html), [Linux NAPI documentation](https://docs.kernel.org/networking/napi.html), [Linux phylink documentation](https://docs.kernel.org/networking/sfp-phylink.html).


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

