---
slug: electronics-hardware
title: Electronics & Hardware Basics
icon: 🔋
level: Beginner
order: 15
desc: Ohm's law and power, pull-ups, GPIO modes, LEDs, level shifting, decoupling, LDO vs buck, ADC/DAC, Nyquist, filters, oscillators, MOSFETs, flyback diodes, ESD, signal integrity, low power, schematics and bring-up.
---
Firmware engineers are expected to read schematics, bring up boards and talk to hardware engineers. These are the basics that come up, each with a short answer, the numbers to know and the follow-ups.

### What are Ohm's law and the power formula, and how do you use them on a board? {E}
Voltage is energy per unit charge between two points. Current is charge flowing per second. Resistance limits that flow. Power is energy transferred per second. For an ohmic resistor, **V = IR**.

<div role="img" aria-label="3.3 V across 1 kΩ, then I = 3.3 mA, then P = 10.89 mW" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">3.3 V across 1 kΩ</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">I = 3.3 mA</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">P = 10.89 mW</span></div>

#### 1. Read the circuit
A GPIO drives a 1 kΩ resistor to ground. Measure voltage in volts across the resistor. With 3.3 V at the pin, divide by 1,000 Ω to get 0.0033 A. The same current flows through the entire series path.

#### 2. Check the power budget
For DC, P = VI in watts. Substituting Ohm’s law gives I²R or V²/R for a resistor. Halving the resistance at fixed voltage doubles both current and power. Check the resistor rating and the GPIO’s guaranteed output voltage at that current.

#### 3. Use a measurement
A 100 mV drop across a known 10 Ω series resistor means 10 mA flows. If the load needs the full supply voltage, account for that 100 mV loss. A smaller sense resistor disturbs the circuit less but gives a smaller signal.

### What are pull-up and pull-down resistors? {E}
A pull-up connects a signal weakly to the supply and sets its default to HIGH. A pull-down connects it weakly to ground and sets its default to LOW. A switch or active driver can override either one.

<div role="img" aria-label="Button open, then 10 kΩ pulls input HIGH, then Press connects to GND, then GPIO reads LOW" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Button open</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">10 kΩ pulls input HIGH</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Press connects to GND</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">GPIO reads LOW</span></div>

#### 1. Follow both states
Wire a button between the input and ground with 10 kΩ from the input to 3.3 V. Released, almost no current flows into the input. Pressed, the resistor limits current to 3.3 V / 10 kΩ = 330 µA. For an active-high button, put the resistor to ground and switch to the supply.

#### 2. Choose the resistance
A smaller resistor charges wiring capacitance faster and tolerates more leakage, but draws more current when overridden. With 10 µA of leakage toward ground, a 100 kΩ pull-up loses 1 V. Compare the remaining voltage with the receiver’s guaranteed HIGH threshold.

#### 3. Check reset behavior
Internal pulls vary with the chip and pin mode. If a boot strap must be valid before firmware runs, check its reset configuration and sampling time. Use an external pull when the internal one cannot guarantee the required level.

### What are the GPIO output modes (push-pull vs open-drain) and input options? {E}
Push-pull actively drives both HIGH and LOW. Open-drain uses a MOSFET to pull LOW and releases the line for HIGH. Open-collector uses a bipolar transistor for the same sinking function. Both need a pull-up for a defined HIGH.

<div role="img" aria-label="Write 1 in open-drain mode, then Sink switches off, then Pull-up charges line, then Receiver sees HIGH" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Write 1 in open-drain mode</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Sink switches off</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Pull-up charges line</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Receiver sees HIGH</span></div>

#### 1. Trace the output stage
A push-pull output switches between a high-side and a low-side device. It can source and sink current, so both edges can be fast. A UART transmitter often uses this mode. Two opposing push-pull drivers can draw excessive current.

#### 2. Read a shared line
With two open-drain devices, either can pull the wire LOW. Both must release it for HIGH. Writing 1 only releases your device. Read the pin input register to discover whether another device is holding it LOW.

#### 3. Select the input mode
Use high impedance for an externally driven input and a pull for an otherwise undriven input. Check pin multiplexing and voltage limits before enabling a peripheral. An open-drain setting alone does not make a 3.3 V pad 5 V tolerant.

### How do you calculate the current-limiting resistor for an LED? {E}
An LED’s current rises steeply with forward voltage. A series resistor drops the remaining voltage and limits current through both the LED and GPIO. Use **R = (Vdrive − Vf)/I** for a sourcing output.

<div role="img" aria-label="3.3 V GPIO, then 270 Ω resistor, then Red LED drops 2 V, then Ground" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">3.3 V GPIO</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">270 Ω resistor</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Red LED drops 2 V</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Ground</span></div>

#### 1. Choose a target
For a red LED with a 2 V forward drop at about 5 mA, the resistor must drop 1.3 V. Divide by 0.005 A to get 260 Ω. A nearby 270 Ω resistor gives about 4.8 mA. Its dissipation is about 1.3²/270 = 6.3 mW.

#### 2. Check the extremes
If the drive reaches 3.5 V and the LED drops only 1.8 V, current rises to about 6.3 mA with 270 Ω. Include resistor tolerance and check the LED rating, GPIO drive specification and total port current. Use a transistor driver when the required current exceeds pin capability.

#### 3. Recognize active-low wiring
With the LED and resistor wired from the supply to the GPIO, the pin sinks current when LOW. Subtract the pin’s LOW voltage as well as the LED drop. PWM reduces average brightness but each on-pulse still needs current limiting.

### How do you interface a 3.3 V MCU with a 5 V device? {M}
A logic-level shifter translates signals between voltage domains. Check each direction separately. A receiver must recognize both logic levels and tolerate the actual voltage, including when one device is powered off.

<div role="img" aria-label="Identify driver, then Check receiver limits, then Choose translator, then Measure both ends" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Identify driver</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Check receiver limits</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Choose translator</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Measure both ends</span></div>

#### 1. Check the 5 V output
For a 5 V transmitter feeding a 3.3 V input, verify that the exact pin supports 5 V in the selected mode. For a slow unidirectional signal, 10 kΩ above the tap and 15 kΩ below produce 3 V at a nominal 5 V input. Check tolerances, leakage, rise time and minimum HIGH level.

#### 2. Check the return path
A 5 V receiver requiring 0.7 × VDD needs at least 3.5 V for HIGH. A 3.3 V GPIO cannot guarantee that. Compare the transmitter’s guaranteed minimum HIGH to the receiver’s minimum HIGH and its maximum LOW to the allowed LOW. Select a compatible buffer where needed.

#### 3. Match the protocol
For SPI, verify the direction and delay of each signal. For bidirectional open-drain I²C, use a compatible translator with pull-ups on both sides. During power sequencing, check whether a driven line can feed current into an unpowered chip through its protection circuitry.

### What is a decoupling capacitor and where should it be placed? {E}
A decoupling capacitor supplies brief current pulses close to an IC. The term *bypass* emphasizes the low-impedance path it gives high-frequency noise. The same capacitor often performs both jobs.

<div role="img" aria-label="IC switches, then Local capacitor supplies current, then Rail dip is limited, then Supply replenishes charge" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">IC switches</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Local capacitor supplies current</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Rail dip is limited</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Supply replenishes charge</span></div>

#### 1. Estimate the voltage dip
A regulator and long traces cannot change current instantly. If a 100 nF capacitor alone supplies an extra 20 mA for 100 ns, the ideal voltage drop is IΔt/C = 20 mV. Series resistance and loop inductance add further disturbances.

#### 2. Place it for a short loop
Trace the path from the capacitor’s positive pad to VDD, through the IC and back from ground to the capacitor. Keep both connections short with a nearby ground return. A capacitor physically close to VDD can still perform poorly with a long ground trace.

#### 3. Verify on the board
Start with the manufacturer’s recommended values and layout. A small ceramic near each supply pin and bulk capacitance nearby serve different time scales. Probe directly across the local capacitor with a short ground spring during the event that causes the reset.

### What is the difference between a linear regulator (LDO) and a switching regulator? {M}
A low-dropout regulator (LDO) reduces voltage with a series pass transistor. A buck converter switches energy through an inductor to step voltage down. A boost converter stores energy in an inductor and releases it at a higher output voltage.

<div role="img" aria-label="5 V at input, then Buck switch pulses, then Inductor smooths current, then 3.3 V regulated output" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">5 V at input</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Buck switch pulses</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Inductor smooths current</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">3.3 V regulated output</span></div>

#### 1. Calculate LDO heat
At 5 V in, 3.3 V out and 500 mA, the pass device dissipates approximately (5 − 3.3) × 0.5 = 0.85 W. Check package thermal resistance and dropout at the required load. If input headroom falls too low, regulation is lost.

#### 2. Compare switching paths
An ideal buck in continuous conduction uses duty ratio Vout/Vin, about 66% here. A boost charges the inductor while the switch is on. When it opens, the inductor and source feed the output together. Delivering 5 V at 200 mA from 3 V at 90% efficiency requires about 370 mA at the input.

#### 3. Select for the system
For a quiet, low-current sensor rail, an LDO may be convenient. For a high-current rail, estimate buck losses and ripple. If the battery crosses the target voltage, consider buck-boost regulation. Compare sleep current, startup behavior and layout requirements.

### How does an ADC work, and what are resolution, reference and sampling time? {M}
An analog-to-digital converter samples a voltage and reports a numerical code relative to a reference. Resolution sets the number of possible codes. Sampling rate tells how many samples are captured per second.

<div role="img" aria-label="Sensor voltage, then Sample and hold, then SAR comparisons, then 12-bit code" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Sensor voltage</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Sample and hold</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">SAR comparisons</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">12-bit code</span></div>

#### 1. Calculate the step size
A 12-bit converter has 4096 codes numbered 0 through 4095. For a unipolar 3.3 V span, one least significant bit (LSB) represents 3.3/4096 ≈ 0.806 mV. A 1.65 V input gives a code near 2048. An ideal converter rounding to the nearest step has about ±0.403 mV quantization error away from clipping.

#### 2. Follow one conversion
During acquisition, a switch connects the input to a small capacitor. A successive approximation register (SAR) converter holds that voltage and tries DAC values one bit at a time, starting with the most significant bit. A comparator decides which bits remain set.

#### 3. Diagnose inaccurate readings
At 10,000 samples per second the interval is 100 µs. Only part of it may be available for acquisition. A high-resistance sensor may need more settling time. If readings depend on the previously selected channel, lengthen acquisition and retest. Check reference drift and analog filtering separately.

### What is the Nyquist theorem and what is aliasing? {E}
The Nyquist sampling condition requires a sampling rate greater than twice the highest frequency in a band-limited baseband signal for ideal reconstruction.

#### Example
A 1 kHz sine sampled at 1.5 kHz appears as a 500 Hz component because the sampled sequence cannot distinguish those frequencies.

```text
Analog signal -> anti-alias filter -> ADC -> digital processing
```

Real filters have finite roll-off, so sampling is usually higher than the theoretical minimum and analog frequencies above the usable band are attenuated before conversion.

**Interview takeaway:** Increasing digital filtering after sampling cannot undo aliasing that already occurred at the ADC.

### What is a low-pass RC filter and how do you find its cut-off frequency? {E}
A first-order RC low-pass filter passes low frequencies and attenuates high frequencies. Its cutoff is fc = 1/(2πRC).

```text
Vin --- R ---+--- Vout
             |
             C
             |
            GND
```

#### Example
R = 10 kΩ and C = 100 nF produce a 1 ms time constant and cutoff of approximately 159 Hz. At cutoff the amplitude is about 70.7% of the low-frequency amplitude (−3 dB). The asymptotic attenuation above cutoff is 20 dB per decade.

**Interview takeaway:** Consider ADC input impedance and acquisition time when choosing the resistor; loading changes the ideal response.

### What is a DAC, and how can you generate an analog voltage with PWM? {E}
A digital-to-analog converter (DAC) turns a code into an analog voltage or current. PWM switches between two levels. A low-pass filter can recover its average, with some ripple and delay.

<div role="img" aria-label="25% duty at 3.3 V, then RC low-pass filter, then Capacitor settles, then About 0.825 V" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">25% duty at 3.3 V</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">RC low-pass filter</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Capacitor settles</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">About 0.825 V</span></div>

#### 1. Compare the outputs
An ideal 12-bit DAC with transfer function Vref × code/4096 gives 0.825 V at code 1024 with a 3.3 V reference. Unfiltered 25% PWM spends one quarter of each period at 3.3 V and the rest at ground. A scope clearly distinguishes these signals even if a meter shows similar averages.

#### 2. Choose the filter
A 10 kΩ resistor and 100 nF capacitor give a 1 ms time constant and a cutoff near 159 Hz. With 20 kHz PWM, many pulses contribute to the average. After a duty change, allow roughly five time constants, or 5 ms, to approach the new average.

#### 3. Match the load
A smaller cutoff reduces ripple but slows response. A low-resistance load also changes the output voltage, so consider a buffer. For a rapidly changing precision setpoint, compare DAC settling, drive capability and reference accuracy against the filtered PWM error budget.

### What is the difference between a crystal and an RC oscillator? {E}
An RC oscillator uses resistor-capacitor timing. A crystal oscillator uses a quartz resonator for a more stable frequency. A phase-locked loop (PLL) uses feedback to lock a controlled oscillator to a reference and synthesize a target clock.

<div role="img" aria-label="8 MHz crystal, then PLL multiplies by 12, then 96 MHz clock, then Divide by 2 for 48 MHz" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">8 MHz crystal</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">PLL multiplies by 12</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">96 MHz clock</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Divide by 2 for 48 MHz</span></div>

#### 1. Choose a reference
An internal RC clock often starts quickly and requires no external parts. Its frequency can vary with voltage and temperature. A crystal generally offers tighter tolerance but needs suitable loading and startup time. At 100 ppm, an uncompensated clock can drift about 8.64 seconds per day.

#### 2. Follow the feedback loop
A phase detector compares a divided feedback clock against a reference. The loop adjusts the oscillator until they track. The example shows the net multiplication. Actual input, oscillator and output divider limits depend on the chip. Multiplication preserves the reference’s fractional frequency error.

#### 3. Handle startup failure
Boot on an available clock, start the reference and wait with a timeout. Configure voltage scaling, flash wait states and bus dividers for the target speed before switching. Confirm PLL lock and clock selection. If UART output becomes garbled, check its actual peripheral clock and baud divisor.

### What is a MOSFET and how do you use one to switch a load? {M}
A bipolar junction transistor (BJT) needs base current to stay on as a switch. A MOSFET uses gate-to-source voltage to control a channel. Its insulated gate draws little steady current but must be charged and discharged at each transition.

<div role="img" aria-label="GPIO HIGH, then Gate charges, then Drain-to-source path conducts, then Load current flows" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">GPIO HIGH</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Gate charges</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Drain-to-source path conducts</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Load current flows</span></div>

#### 1. Wire a low-side switch
For an N-channel MOSFET, connect the source to ground, the drain to the low end of the load and the other end of the load to its supply. Share a ground reference with the MCU. A gate-to-source pull-down keeps the load off while the GPIO is high impedance.

#### 2. Check the drive voltage
Gate threshold describes the onset of conduction at a small test current. Look for guaranteed on-resistance at the available gate voltage. At 2 A and 50 mΩ the conduction loss is I²R = 0.2 W. Check hot resistance and switching losses too.

#### 3. Compare the BJT alternative
For a 100 mA load, a forced current gain of 10 would need 10 mA of base drive. Check the saturation specification and GPIO limit before selecting the base resistor. For a relay, provide a flyback path across the coil with the diode cathode toward the positive supply.

### What is a flyback diode and why is it needed? {E}
An inductor opposes a sudden change in current. Opening a relay-coil switch can produce a high voltage and damage the driver. Connect a flyback diode across the coil, cathode to supply and anode to the low-side switch.

```text
+V ----- Coil -----+---- switch ---- GND
 |                 |
 +-----|<|---------+
     flyback diode
```

During normal operation the diode is reverse-biased. When the switch opens, coil current circulates through the diode.

**Interview takeaway:** A simple diode limits voltage but slows relay release. A suitably designed TVS clamp can speed turn-off within the switch ratings.

### What is ESD and how do you protect a board? {M}
Electrostatic discharge (ESD) is a brief transfer of stored charge that can damage semiconductor inputs or cause resets.

#### Hardware protection
Use suitable TVS diodes near external connectors, short return paths, controlled grounding and appropriate series resistance or filtering. Handle assemblies using grounded ESD-safe equipment.

#### Firmware resilience
Watchdog recovery, reset-cause logs and retries can help with transient disturbances, but cannot substitute for electrical protection.

**Interview takeaway:** Component-level ESD ratings are different from finished-product immunity tests. Verify protection on the actual assembly.

### What is signal integrity and what causes ringing? {H}
Signal integrity means preserving valid waveforms and timing. Fast edges on PCB traces and cables can behave as transmission-line events even at low clock frequencies.

#### Ringing
Impedance discontinuities reflect traveling edges. Reflections and parasitic capacitance/inductance cause overshoot, undershoot and repeated threshold crossings.

#### Debugging
Use a suitable scope probe with short ground connection. Compare source and receiver waveforms. Inspect return paths, stubs, drive strength and termination. A source-series resistor can reduce SPI clock ringing when chosen for the actual trace and driver impedance.

**Interview takeaway:** Edge rate and electrical length matter more than clock frequency alone.

### How do you design firmware and hardware for low power? {M}
Low-power design minimizes energy over the complete duty cycle.

#### Firmware
Use interrupts and DMA instead of busy polling, clock-gate unused peripherals, batch work, configure wake sources and restore peripheral state correctly after sleep.

#### Hardware
Choose low-quiescent-current regulators, avoid leakage through unpowered peripherals, switch sensors off when possible and minimize unnecessary pull-resistor current.

#### Example
10 mA for 10 ms per second plus 10 µA for 990 ms gives an average of about 110 µA, ignoring transition overhead.

**Interview takeaway:** Measure the current waveform across active, sleep and wake states; account for transition energy and worst-case conditions.

### How do you read a datasheet efficiently? {E}
Read the exact part's datasheet and errata with a specific question in mind.

1. Identify revision, package and operating conditions.
2. Separate absolute maximum ratings from recommended conditions.
3. Locate pinout, power sequencing, interface timing and electrical characteristics.
4. Find register descriptions, reset values and interrupt behavior.
5. Check errata and initialization examples.

For an I²C sensor, verify address straps, power-up delay, supported bus rate, identification register and repeated-START requirements.

**Interview takeaway:** Use the reference manual for register programming and the errata for hardware limitations. Never guess register meanings.

### How do you read a schematic as a firmware engineer? {E}
Start at the peripheral and follow each named net to its source or destination. Record supply voltages, enable and reset polarity, MCU pins, bus instance and interrupt wiring. Use the populated board revision when translating the schematic into firmware.

<div role="img" aria-label="Sensor INT_N, then Pull-up to 1.8 V, then Level translator, then MCU PB7, then GPIO interrupt handler" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Sensor INT_N</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Pull-up to 1.8 V</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Level translator</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">MCU PB7</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">GPIO interrupt handler</span></div>

#### 1. Establish power and reset
Find VDD and VDDIO, then follow their rail labels to the regulators. Check regulator enables, reset pulls and required delays. Cross-page net labels can join pins without a visible wire. Check the assembly list for unpopulated resistors and alternate routing through zero-ohm links.

#### 2. Map the interface
For an I²C sensor, trace SDA and SCL to the MCU package pins. Use the alternate-function table to identify the controller and pinmux. Check the pull-up supply, translator enable and address strap. Map these to the board configuration or device tree, including the 7-bit address and GPIO polarity.

#### 3. Verify the interrupt path
Suppose INT_N reaches PB7 through a non-inverting translator. If the sensor holds the line LOW until status is read, configure the supported low-level trigger and clear the sensor source in the handler. If it emits a short pulse, check falling-edge capture instead. Probe both sides of the translator to distinguish a wiring issue from an interrupt configuration error.

### What tools do you use for board bring-up? {E}
A multimeter measures quantities such as DC voltage and resistance. An oscilloscope shows voltage versus time. A logic analyzer captures digital states across channels and decodes transactions. Choose the tool based on what you need to observe.

<div role="img" aria-label="Sensor gives no data, then Meter checks VDD, then Scope checks SDA edges, then Analyzer checks address and ACK" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Sensor gives no data</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Meter checks VDD</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Scope checks SDA edges</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Analyzer checks address and ACK</span></div>

#### 1. Start with the meter
On an unpowered board, check continuity between the expected connector and MCU pin. Once powered, measure supply voltage at the peripheral relative to its local ground. A meter can show a normal average while missing a short drop during startup.

#### 2. Inspect the waveform
Trigger the scope on reset release or a bus transition. Measure voltage levels, rise time, ringing and supply dips. Use a short ground return on a ground-referenced low-voltage board. A long probe lead can introduce apparent ringing.

#### 3. Decode the transaction
Capture SDA and SCL with the correct logic threshold and adequate sample rate. Check the address, direction bit and ninth clock for acknowledgment. If the analyzer reports a NACK but the waveform barely reaches HIGH, correct the electrical issue before changing firmware.

### What is a floating GPIO pin, and what problems can it cause? {E}
A floating input has no reliable DC path to HIGH or LOW. Its tiny capacitance can retain charge or pick up interference, so the same firmware may read different values on successive boots.

<div role="img" aria-label="Driver disconnected, then Pin voltage drifts, then Threshold crossings, then False interrupts" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Driver disconnected</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Pin voltage drifts</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Threshold crossings</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">False interrupts</span></div>

#### 1. Understand the symptoms
A high-impedance CMOS input draws very little current. A nearby clock or even a finger can change its voltage. Near the switching threshold, both input transistors may conduct, increasing supply current. A wake pin can repeatedly bring a sleeping MCU out of standby.

#### 2. Reproduce the fault
Suppose a sensor interrupt works until you unplug the sensor. Count interrupts with it disconnected, then enable a suitable pull-up for an active-low input. If the count settles, check whether the sensor normally drives both levels or only pulls LOW.

#### 3. Choose a lasting fix
Define the idle state during reset, runtime and sleep. Use an external resistor if the internal pull disappears in low power. For unused pins, follow the MCU guidance on disabling the digital input buffer. Avoid driving an unknown net as an output.
### How do capacitors and inductors behave with AC and DC? {E}
A capacitor stores energy in an electric field and resists sudden voltage changes. An inductor stores energy in a magnetic field and resists sudden current changes. Their behavior depends on frequency and time.

<div role="img" aria-label="Apply a DC step, then Capacitor voltage rises through R, then Charging current falls, then Steady state" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Apply a DC step</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Capacitor voltage rises through R</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Charging current falls</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Steady state</span></div>

#### 1. Apply DC through a resistor
An initially discharged capacitor starts at 0 V. Its voltage reaches about 63% of the final value after one RC time constant. Once settled, an ideal capacitor passes no DC. In a series RL circuit, current rises with time constant L/R. At steady DC an ideal inductor drops zero volts.

#### 2. Change the frequency
For a sine wave, capacitive reactance is 1/(2πfC) and inductive reactance is 2πfL. At 1 kHz, 1 µF gives about 159 Ω and 1 mH gives 6.28 Ω. At ten times the frequency the first falls tenfold and the second rises tenfold.

#### 3. Recognize them on a board
A capacitor across a supply can deliver a short burst of current. A buck converter uses an inductor to smooth current between switching cycles. Real capacitors have series resistance and inductance, and an inductor can saturate at high current.
### What is the difference between a regular silicon diode, a Zener diode and a Schottky diode? {E}
A standard silicon PN diode conducts mainly forward. A Zener is designed to operate in controlled reverse breakdown. A Schottky uses a metal–semiconductor junction and often has lower forward voltage and very little reverse recovery.

<div role="img" aria-label="5 V supply, then 1 kΩ series resistor, then 3.3 V Zener clamp, then Ground return" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">5 V supply</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">1 kΩ series resistor</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">3.3 V Zener clamp</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Ground return</span></div>

#### 1. Compare forward conduction
At a particular current a silicon diode might drop 0.7 V and a Schottky 0.3 V. At 100 mA that corresponds to 70 mW and 30 mW. Read the forward curves at the expected current and temperature. Schottky reverse leakage may be higher.

#### 2. Understand the clamp
Connect the Zener cathode to the protected node and its anode to ground. With an assumed 3.3 V clamp, the series resistor carries (5 − 3.3)/1000 = 1.7 mA. The load takes part of this current. If too little remains for the Zener, the voltage can fall below nominal.

#### 3. Choose by application
For rectification, compare reverse voltage, current and switching speed. For a clamp, check the breakdown test current, tolerance and power. A nominal 3.3 V Zener does not guarantee that a sensitive input stays within its limits during a surge.
### What is a voltage divider, and how do you calculate its output voltage? {E}
Two series resistors divide an input voltage. With R1 above the output and R2 below it, **Vout = Vin × R2 / (R1 + R2)** when the output draws negligible current.

<div role="img" aria-label="5 V input, then R1 = 10 kΩ, then 2.5 V tap, then R2 = 10 kΩ to GND" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">5 V input</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">R1 = 10 kΩ</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">2.5 V tap</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">R2 = 10 kΩ to GND</span></div>

#### 1. Derive the equation
The same current flows through both resistors when the tap is unloaded. Divide 5 V by 20 kΩ to get 250 µA. The output is the drop across the lower resistor, so 250 µA × 10 kΩ gives 2.5 V.

#### 2. Attach a load
A 10 kΩ load from the tap to ground sits in parallel with R2. The effective lower resistance becomes 5 kΩ. Now the tap gives 5 × 5/(10 + 5) = 1.67 V. This dependence on load makes a divider a poor supply for a peripheral.

#### 3. Feed an ADC
The source resistance seen by the ADC is R1 in parallel with R2, here 5 kΩ. Check the acquisition time needed to charge its sample capacitor. Include resistor tolerance and maximum input voltage when checking the ADC range.
### What is PWM? Explain frequency, duty cycle and practical applications. {E}
Pulse-width modulation varies the time a digital output stays active in each period. Frequency is 1/period. Duty cycle is active time divided by period, expressed as a percentage.

<div role="img" aria-label="Timer starts HIGH, then 30 µs HIGH, then 70 µs LOW, then Repeat every 100 µs" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Timer starts HIGH</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">30 µs HIGH</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">70 µs LOW</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Repeat every 100 µs</span></div>

#### 1. Read the waveform
The period is 30 + 70 = 100 µs, so frequency is 10 kHz and duty cycle is 30%. For a 0 to 3.3 V waveform, the time average is 0.99 V. The pin still reaches 3.3 V during every HIGH pulse.

#### 2. Program a timer
With a 1 MHz counter, one tick takes 1 µs. In edge-aligned up-counting mode, counting from 0 through 99 gives 100 ticks. An output active while the counter is below 30 produces 30 active ticks. Check polarity, endpoint handling and when compare updates take effect.

#### 3. Apply it
For LED dimming, change duty while limiting peak LED current. For motor control, use a suitable power driver and choose frequency with switching losses and current ripple in mind. At fixed timer clock, raising PWM frequency leaves fewer counts for brightness or speed adjustment.
### What are setup time, hold time and metastability in digital circuits? {M}
A flip-flop needs stable data for a short interval before the sampling edge (setup) and after it (hold). A violation can leave its internal state temporarily unresolved. This is metastability.

<div role="img" aria-label="Data stable for setup, then Sampling edge, then Data stable for hold, then Valid output after propagation" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Data stable for setup</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Sampling edge</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Data stable for hold</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Valid output after propagation</span></div>

#### 1. Build a timing window
Suppose the clock edge arrives at 10 ns, setup is 2 ns and hold is 1 ns. Data must be stable from 8 ns through 11 ns. A change at 9 ns violates setup. A change at 10.5 ns violates hold. Neither violation guarantees a visible failure on every cycle.

#### 2. Cross a clock boundary
An asynchronous button can change arbitrarily close to a sampling edge. For a persistent single-bit level, two flip-flops in the destination clock domain give the first stage time to resolve before the second samples it. Use the second output and avoid logic between the stages.

#### 3. Recognize the limits
A synchronizer reduces failure probability but can miss a narrow pulse. Use a pulse stretcher, toggle or handshake when every event matters. For a data word, independently synchronizing each bit can mix old and new values. Use a handshake with stable data or an asynchronous FIFO.
### What is switch bouncing? How do you debounce a switch in hardware and software? {E}
A mechanical contact can open and close several times during one press or release. Debouncing accepts a new state only after the input has settled, so one physical action produces one event.

<div role="img" aria-label="First LOW edge, then Start stability timer, then Restart on change, then Confirm stable LOW once" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">First LOW edge</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Start stability timer</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Restart on change</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Confirm stable LOW once</span></div>

#### 1. Observe the raw signal
With a pull-up, a press may read HIGH, LOW, HIGH, LOW before settling at LOW. An interrupt on every falling edge can count two presses. Capture both press and release on a scope to estimate a suitable debounce interval.

#### 2. Filter in hardware
An RC network slows short excursions. For example, 10 kΩ and 1 µF give a 10 ms time constant. Actual switching delay depends on thresholds and charge and discharge paths. A Schmitt-trigger input adds hysteresis so a slow edge is less likely to chatter.

#### 3. Filter in firmware
Sample every millisecond. When the raw state changes, record the candidate state and time. After 10 ms without another observed change, update the accepted state only if it differs. Emit one press on the accepted HIGH-to-LOW transition and rearm on stable release. Use a timer instead of waiting inside the ISR.
### What are active-high and active-low signals? Why are reset and chip select often active-low? {E}
Active means the signal’s function is asserted. Active-high asserts at logic 1. Active-low asserts at logic 0. Names such as RESET_N, /RESET and CS# commonly indicate active-low polarity.

<div role="img" aria-label="CS# idle HIGH, then Drive LOW, then Clock command and data, then Return HIGH" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">CS# idle HIGH</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Drive LOW</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Clock command and data</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Return HIGH</span></div>

#### 1. Trace reset
A supervisor can pull RESET_N LOW until power is valid, then release the line so a pull-up raises it. Multiple compatible open-drain sources can share that line. Any one of them can keep the device in reset. Check minimum pulse width and recovery time before accessing the device.

#### 2. Trace chip select
A pull-up can keep an SPI peripheral deselected while the MCU boots with its pins undriven. Once firmware takes over, it drives CS# LOW before the first clock and holds it through the required transfer. Some devices latch the command on the rising edge.

#### 3. Avoid double inversion
Check whether a GPIO API accepts a logical asserted value or a physical pin level. With active-low metadata, logical 1 may already drive the pin LOW. Confirm polarity at the device pin with a scope, especially when a transistor or inverter sits in the path.
### A new embedded board does not boot. How would you debug it from the hardware side? {M}
Find the earliest missing event in the expected boot sequence. Start with the unpowered board, then check supply rails, reset, clocks, boot selection and the processor’s first external activity.

<div role="img" aria-label="Inspect assembly, then Measure rails, then Check reset and clock, then Trace boot access, then Locate first code" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Inspect assembly</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Measure rails</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Check reset and clock</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Trace boot access</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Locate first code</span></div>

#### 1. Check before and during power-up
Compare part orientation, fitted resistors and jumpers with the schematic and assembly list. With power removed check rail resistance against a known-good board if available. A low core resistance alone does not prove a short. Use a current-limited bench supply appropriate for the board and monitor startup current.

#### 2. Find the first missing prerequisite
Capture rail ramps and reset on one time base. Compare sequencing, power-good and reset width against the processor requirements. Check the clock at a buffered output if available. Verify boot strap levels when sampled, including pulls on shared pins.

#### 3. Separate boot selection from execution
If the board should boot from SPI flash, trigger on chip select. No activity suggests checking boot mode, clock and reset first. Commands with all-ones replies suggest checking flash power, wiring and device selection. If the image is read, use a debugger to inspect the program counter, reset cause and early memory initialization. A silent UART alone does not prove the CPU stopped.
### Why does I2C need pull-ups while SPI generally does not? {E}
Ordinary I²C devices pull SDA and SCL LOW or release them. A pull-up on each line creates HIGH. Typical SPI outputs actively drive both levels, so a selected transmitter supplies its own HIGH.

<div role="img" aria-label="Controller releases SDA, then Receiver pulls LOW on clock 9, then Controller reads ACK, then Pull-up restores HIGH" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Controller releases SDA</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Receiver pulls LOW on clock 9</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Controller reads ACK</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Pull-up restores HIGH</span></div>

#### 1. Follow an acknowledgment
After sending eight bits, the controller releases SDA for the receiver’s acknowledgment. If the receiver sinks current, the line stays LOW. If nobody pulls it down, the resistor charges the bus capacitance and the controller sees a NACK. The same shared-line principle supports arbitration and clock stretching.

#### 2. Compare SPI ownership
The controller normally drives SCLK and MOSI. The selected peripheral drives MISO, and other devices must release it. Chip selects often have pull-ups to prevent unintended selection during reset. An idle MISO line may also need biasing when no peripheral is selected.

#### 3. Inspect a real board
External I²C resistors are common because weak internal pulls may give slow rising edges. Check for pull-ups already fitted to modules. Two 4.7 kΩ resistors on the same line act like 2.35 kΩ. Measure LOW voltage and rise time with the full device population.
### How do you calculate the pull-up resistor value for an I2C bus? {M}
The weakest device’s LOW drive sets the minimum resistance. Bus capacitance and the allowed rise time set the maximum. Pick a standard value inside both limits and verify SDA and SCL separately.

<div role="img" aria-label="Check sink current, then Find Rmin, then Check rise time, then Find Rmax, then Test 2.2 kΩ" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Check sink current</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Find Rmin</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Check rise time</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Find Rmax</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Test 2.2 kΩ</span></div>

#### 1. Set the lower bound
Assume 3.3 V pull-ups and a device guaranteed to sink 3 mA at 0.4 V. Rmin = (Vpullup − VOLmax)/IOL = (3.3 − 0.4)/0.003 ≈ 967 Ω. A smaller resistor may require more current than the device can sink while meeting its LOW specification.

#### 2. Set the upper bound
For a simple RC rise measured from 30% to 70%, rise time ≈ 0.8473 × R × C. With a 300 ns Fast-mode limit and 100 pF total capacitance, Rmax = 300 ns/(0.8473 × 100 pF) ≈ 3.54 kΩ. Include traces, cables, device pins and probe loading.

#### 3. Verify the choice
At 2.2 kΩ the predicted rise is 186 ns and the current at 0.4 V is 1.32 mA. Check tolerances and parallel resistors. If the capacitance doubles, rise time becomes 373 ns and fails this limit. Reduce capacitance or recalculate for a supported slower mode. See [TI’s pull-up calculation](https://www.ti.com/lit/an/slva689a/slva689a.pdf).
### What happens if two push-pull GPIO outputs drive opposite levels on the same wire? {E}
The outputs contend. One sources current while the other sinks it, creating a low-resistance path between supply and ground. The voltage can be invalid and either driver can overheat.

<div role="img" aria-label="Pin A drives HIGH, then Shared wire, then Pin B drives LOW, then Excess current to GND" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Pin A drives HIGH</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Shared wire</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Pin B drives LOW</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Excess current to GND</span></div>

#### 1. Estimate the stress
Imagine two drivers with effective resistances of 25 Ω each on a 3.3 V rail. A simple model predicts 3.3/50 = 66 mA and a midpoint near 1.65 V. Real drivers are nonlinear. This example illustrates the risk and is not a pin current rating.

#### 2. Find the conflict
Look for current that rises when firmware configures the pin, a stuck bus or a voltage between valid levels. Check reset defaults, pin multiplexing and output-enable timing. With power removed, trace the net for another driver such as a debugger, transceiver or second SPI peripheral.

#### 3. Prevent overlap
Give only one push-pull output ownership at a time. Disable the old driver and allow its specified release time before enabling the next. For a shared active-low request line, compatible open-drain drivers and a pull-up let multiple devices assert it together.
### What is a brownout reset, and how does it differ from a power-on reset? {E}
Power-on reset (POR) initializes a chip as power comes up. Brownout reset (BOR) holds or returns it to reset when the monitored supply falls below a configured or fixed threshold. Some chips combine these functions.

<div role="img" aria-label="Radio turns on, then Rail dips below trip point, then Reset asserted, then Rail recovers, then Startup repeats" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Radio turns on</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Rail dips below trip point</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Reset asserted</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Rail recovers</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Startup repeats</span></div>

#### 1. Understand the threshold
Imagine a 3.3 V MCU with a 2.9 V falling threshold. A dip to 2.7 V lasting longer than the detector’s response time can trigger reset. Hysteresis gives a higher release threshold to prevent repeated toggling near the boundary. Some supervisors add a release delay.

#### 2. Capture the evidence
Read reset-cause flags early, before startup code clears them. Several flags can coexist, so check the chip’s clearing rules. Trigger a scope on a falling supply at the MCU pins and correlate it with radio transmission, motor startup or another load step.

#### 3. Fix the cause
Check regulator transient response, battery impedance, cable drop and local capacitance. Select a threshold that protects the required clock and flash operating range over tolerance. Lowering the trip point without checking those limits can allow unreliable execution during a dip.
### What are rise time and fall time, and how do they affect high-speed communication? {M}
Rise time measures how long a signal takes to move between specified lower and upper voltage levels. Fall time measures the reverse. Slow edges consume timing margin. Very fast edges can increase ringing, crosstalk and emissions.

<div role="img" aria-label="Driver changes state, then Trace capacitance charges, then Input crosses threshold, then Receiver samples" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Driver changes state</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Trace capacitance charges</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Input crosses threshold</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Receiver samples</span></div>

#### 1. Measure the right interval
A common scope convention is 10% to 90% of the swing. On a 3.3 V signal that is 0.33 V to 2.97 V. I²C rise time uses 30% to 70%, or 0.99 V to 2.31 V here. Set the measurement thresholds to match the interface specification.

#### 2. Budget the timing
Suppose an SPI transmitter launches data 25 ns before the sampling edge. If output delay, flight time and settling use 20 ns and the receiver requires 4 ns of setup, only 1 ns remains before accounting for skew and jitter. Measure at the receiving pin relative to its clock.

#### 3. Tune the edge
On an open-drain bus check pull resistance and total capacitance. On a push-pull bus compare drive strength, slew rate and source termination. Use a probe with adequate bandwidth and low loading. Verify both rising and falling edges because source and sink paths may differ.
### What are EMI, EMC and crosstalk? How can you reduce them? {M}
Electromagnetic interference (EMI) is a disturbance that affects operation. Electromagnetic compatibility (EMC) means equipment works in its environment while keeping its own emissions within acceptable limits. Crosstalk is unintended coupling between signals.

<div role="img" aria-label="Fast clock edge, then Coupling to adjacent trace, then Glitch on interrupt line, then Spurious ISR" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Fast clock edge</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Coupling to adjacent trace</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Glitch on interrupt line</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Spurious ISR</span></div>

#### 1. Identify the coupling path
Changing voltage couples through stray capacitance. Changing current couples through mutual inductance. Shared return impedance can also shift a local ground. A fast clock beside a long, weakly pulled interrupt line can disturb it even when the clock frequency is modest.

#### 2. Test the hypothesis
Capture the clock and interrupt together. If glitches align with clock edges, reduce the drive slew rate within timing limits and repeat. Compare the interrupt count and measured pulse amplitude. Check for probe artifacts before concluding that the PCB needs revision.

#### 3. Reduce the disturbance
Keep high-current switching loops small, provide continuous return paths and separate sensitive traces from fast signals. Reduce long parallel runs and consider source termination. Place filtering near the affected input or connector. Recheck communication timing and legitimate minimum pulse widths after filtering.
### What is the difference between analog ground, digital ground and chassis ground? {M}
Analog ground (AGND) is the reference for sensitive analog circuitry. Digital ground (DGND) carries digital return currents. Chassis ground refers to the enclosure or structural conductor. Their connections depend on the board, isolation requirements and component guidance.

<div role="img" aria-label="Digital load switches, then Shared return impedance, then Reference voltage shifts, then ADC code changes" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Digital load switches</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Shared return impedance</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Reference voltage shifts</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">ADC code changes</span></div>

#### 1. Quantify a shared return
If a 100 mA current change passes through 50 mΩ shared with a sensor return, the resistive shift is 5 mV. A 12-bit ADC with a 3.3 V span has steps of about 0.806 mV. A 5 mV reference mismatch can therefore look like a six-count signal change.

#### 2. Plan the board return
Separate noisy current paths from sensitive sensor and reference routing. Many mixed-signal devices use a continuous ground plane with careful component placement. Splitting a plane beneath a fast trace can force a long return detour. Follow the converter’s recommendations for its AGND and DGND pins.

#### 3. Read the chassis connection
Trace the connector shield and mounting points to see where interference currents return. The chassis may connect to circuit ground directly, through a network or remain isolated. Check the intended grounding scheme before joining nets. Separate ground symbols alone do not establish electrical isolation.
### How do you verify that a microcontroller receives the correct power, clock and reset signals? {M}
Probe the signals at the MCU and compare their voltage, timing and sequence with the datasheet. A correct regulator reading elsewhere on the board does not establish what the processor sees during startup.

<div role="img" aria-label="Trigger on power ramp, then Check each supply, then Observe reset release, then Confirm selected clock, then Verify first GPIO toggle" style="display:flex;align-items:center;flex-wrap:wrap;gap:.45em;margin:1em 0;font-weight:600"><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Trigger on power ramp</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Check each supply</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Observe reset release</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Confirm selected clock</span><span aria-hidden="true" style="font-size:1.3em">→</span><span style="padding:.4em .65em;border:1px solid #389b96;border-radius:8px;background:rgba(38,160,150,.09)">Verify first GPIO toggle</span></div>

#### 1. Measure the supplies
Locate core, I/O, analog and backup rails on the schematic. Verify DC levels at local bypass capacitors, then scope the ramp, overshoot and droop. Check enable and power-good signals if a rail starts late. Compare minimum voltage during startup with the specified operating range.

#### 2. Correlate reset and clock
Capture the external reset pin with the supply. Check assertion polarity, minimum duration and release threshold. Internal resets may only appear in status registers. Check which oscillator is used at reset. A crystal configured later by firmware may legitimately be quiet at power-on.

#### 3. Prove execution
Route a divided system clock to a clock-output pin if available. A high-capacitance probe on a crystal can stop oscillation. Add an early GPIO toggle before and after the PLL switch. If only the first appears, inspect reference readiness, divider limits, lock timeout and flash wait states.
