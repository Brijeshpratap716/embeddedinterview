---
title: Automotive
slug: automotive
order: 28
icon: 🚗
level: Intermediate
desc: Automotive embedded systems interview questions on AUTOSAR Classic, ECU software architecture and microcontroller drivers.
---

### Explain AUTOSAR architecture. What are the responsibilities of SWC, RTE, BSW and MCAL? {M}

## Explain AUTOSAR Architecture

**AUTOSAR (AUTomotive Open System ARchitecture)** is a standardized automotive software architecture that separates application software from hardware, enabling software portability, reusability, scalability and easier integration across different Electronic Control Units (ECUs).

[AUTOSAR Classic Platform](https://www.autosar.org/standards/classic-platform) consists of three major software layers.

- Application Layer (SWC)
- Runtime Environment (RTE)
- Basic Software (BSW)

#### 1. AUTOSAR Architecture Diagram

<img src="/static/autosar-architecture.svg" style="width:100%;max-width:720px;height:auto" alt="Engine, brake and temperature SWCs communicate through the RTE with BSW services, ECU abstraction and complex drivers. MCAL and complex drivers access the microcontroller.">

#### 2. SWC (Software Component)

SWC represents an independent functional unit of the application layer. It contains the actual vehicle application logic.

##### Responsibilities

- Implement application-specific algorithms.
- Process sensor data.
- Make control decisions.
- Communicate with other SWCs through ports.
- Maintain hardware independence.

##### Examples

- Engine Control
- Battery Management
- Airbag Control
- Temperature Monitoring
- Automatic Door Locking

##### Example code

```c
void CoolingFan_Runnable(void)
{
    uint16 temperature;

    Rte_Read_Temperature_Value(&temperature);

    if (temperature > 90)
    {
        Rte_Write_Fan_Command(TRUE);
    }
    else
    {
        Rte_Write_Fan_Command(FALSE);
    }
}
```

Here, the application reads the temperature and decides whether to turn on the cooling fan.

It does not need to know which ADC channel or GPIO pin is connected to the hardware.

**Runnable** is an executable unit inside an SWC that can be triggered by events such as periodic timers, data reception or client requests.

#### 3. RTE (Runtime Environment)

RTE is a middleware layer that provides communication between SWCs and between SWCs and Basic Software.

RTE code is automatically generated based on the AUTOSAR configuration.

##### Responsibilities

- Enable communication between SWCs.
- Provide interfaces to BSW services.
- Support communication across different ECUs.
- Connect runnable execution to configured events and OS tasks.
- Hide the underlying communication mechanism.

##### Communication types

| Communication | Description |
|---|---|
| Sender-Receiver | Exchange data between components |
| Client-Server | Request execution of a service |
| Mode-Switch | Notify components about operating mode changes |

##### Example APIs

```c
Rte_Read_Temperature_Value(&temp);
Rte_Write_Fan_Command(TRUE);
Rte_Call_DiagnosticService();
```

These are illustrative generated API names.

For example, two SWCs may reside on the same ECU or different ECUs connected through CAN. The RTE and underlying communication stack handle the configured communication mechanism.

#### 4. BSW (Basic Software)

BSW provides standardized system services, hardware abstraction and device drivers required by application software.

BSW is divided into [four major areas](https://www.autosar.org/fileadmin/standards/R25-11/CP/AUTOSAR_CP_EXP_LayeredSoftwareArchitecture.pdf#page=64).

##### A. Services Layer

Provides system-level services.

| Module | Responsibility |
|---|---|
| OS | Task scheduling and resource management |
| COM | Signal communication |
| DCM | Diagnostic communication |
| DEM | Diagnostic event management |
| NvM | Non-volatile memory management |
| EcuM | ECU startup and shutdown |
| WdgM | Watchdog supervision |
| PduR | Protocol data unit routing |

##### B. ECU Abstraction Layer (ECUAL)

Provides abstraction of ECU-specific hardware and external devices.

It hides details such as which peripheral, channel or external device is being used.

Examples include:

- I/O Hardware Abstraction (IoHwAb)
- CAN Interface (CanIf)
- SPI-based external device abstraction
- External EEPROM drivers

For example, if a temperature sensor moves from ADC channel 2 to channel 5, the application logic can remain unchanged after updating the appropriate hardware configuration.

##### C. MCAL (Microcontroller Abstraction Layer)

MCAL is the lowest standard software layer within BSW. It directly interacts with microcontroller peripherals and hardware registers.

##### D. CDD (Complex Device Drivers)

CDD is used for special hardware functionality or strict timing requirements that cannot be efficiently supported through standard AUTOSAR modules.

Examples include:

- Specialized sensor interfaces
- High-speed motor control
- Custom FPGA interfaces
- Proprietary hardware accelerators

CDD can directly access hardware when required.

#### 5. MCAL (Microcontroller Abstraction Layer)

MCAL provides standardized driver APIs for accessing microcontroller-specific peripherals.

It is generally supplied by microcontroller vendors such as Infineon, NXP, Renesas and STMicroelectronics.

##### Responsibilities

- Configure microcontroller peripherals.
- Access hardware registers.
- Handle peripheral interrupts.
- Perform low-level data transfers.
- Hide microcontroller-specific implementation details.

##### Common MCAL drivers

| Driver | Responsibility |
|---|---|
| DIO | Digital input/output |
| PORT | Pin configuration |
| ADC | Analog-to-digital conversion |
| PWM | PWM signal generation |
| SPI | SPI communication |
| CAN | CAN controller operation |
| GPT | General-purpose timers |
| ICU | Input capture |
| WDG | Hardware watchdog |
| MCU | Clock, reset and MCU initialization |

##### Example

Without AUTOSAR, a bare-metal engineer might directly access a GPIO register.

```c
GPIOA->ODR |= (1U << 5);
```

Using AUTOSAR MCAL:

```c
Dio_WriteChannel(DioConf_DioChannel_LED,
                 STD_HIGH);
```

Internally, the DIO driver performs the required hardware-register operations.

#### 6. Real-world example — Automatic cooling fan

Suppose a vehicle needs to turn on its cooling fan when the engine temperature exceeds 90°C.

<img src="/static/autosar-cooling-fan.svg" style="width:100%;max-width:460px;height:auto" alt="Cooling fan signal flow from the temperature sensor through the ADC, RTE and application components to the DIO driver and fan relay.">

##### Step-by-step execution

1. The temperature sensor generates an analog voltage.
2. MCAL ADC driver converts the voltage into a digital value.
3. ECU abstraction provides access to the ADC reading.
4. The sensor SWC obtains the reading through RTE and converts it into temperature.
5. RTE transfers the temperature to the cooling fan control SWC.
6. The control SWC checks whether the temperature exceeds 90°C.
7. The actuator SWC receives the fan command through RTE.
8. ECU abstraction invokes the MCAL DIO driver.
9. MCAL updates the GPIO register, activating the fan relay.

#### 7. Difference between SWC, RTE, BSW and MCAL

| Feature | SWC | RTE | BSW | MCAL |
|---|---|---|---|---|
| Purpose | Application logic | Communication | System services and drivers | Hardware access |
| Hardware dependency | Generally independent | Generally independent | Mixed | High |
| Direct register access | No | No | Through applicable drivers | Yes |
| Developed by | Application engineers | Generated by tools | BSW vendors and integrators | MCU vendors |
| Example | Engine control | Rte_Read() | OS, COM, NvM | ADC, SPI, DIO |

**Important interview point:** MCAL is a part of BSW. SWCs reside in the application layer.

#### Short interview answer

AUTOSAR Classic is a layered automotive software architecture that separates application logic from underlying hardware.

- **SWC** implements application functionality.
- **RTE** enables communication between software components and BSW.
- **BSW** provides operating system, diagnostics, communication, memory and hardware abstraction services.
- **MCAL** provides low-level peripheral drivers and directly accesses microcontroller hardware.

This architecture allows application software to be reused across different microcontrollers with minimal application-level changes.

### What is the difference between CAN, CAN FD, LIN, FlexRay and Automotive Ethernet? {M}

CAN, CAN FD, LIN, FlexRay and Automotive Ethernet are communication protocols used in automotive systems to exchange data between Electronic Control Units (ECUs), sensors and actuators.

They differ primarily in **communication speed, payload size, cost, reliability, topology and real-time capabilities.**

#### 1. Comparison Table

| Feature | CAN | CAN FD | LIN | FlexRay | Automotive Ethernet |
|---|---|---|---|---|---|
| Full form | Controller Area Network | CAN Flexible Data Rate | Local Interconnect Network | FlexRay | Automotive Ethernet |
| Data rate | Up to 1 Mbps | Typically 2–8 Mbps during data phase | Up to 20 Kbps | 10 Mbps per channel | 10 Mbps to 10 Gbps and beyond |
| Maximum payload | 8 bytes | 64 bytes | 8 bytes | 254 bytes | 1500 bytes (standard MTU) |
| Communication | Multi-master | Multi-master | Single commander, multiple responders | Time-triggered and event-triggered | Typically switched |
| Wiring | 2 wires | 2 wires | 1 signal wire | 2 wires per channel | Typically single twisted pair |
| Topology | Bus | Bus | Bus | Bus, star or hybrid | Typically switched star |
| Arbitration | Message ID based | Message ID based | Schedule based | Time slots and minislots | Switch-based forwarding |
| Determinism | Priority dependent | Priority dependent | Scheduled | High in static segment | High with configured TSN |
| Cost | Low | Low–Medium | Very low | High | Varies |
| Typical application | Engine, ABS | Modern ECUs, diagnostics | Windows, mirrors | Chassis control | ADAS, cameras, infotainment |

Technical specifications are based on [CAN in Automation](https://can-cia.org/can-knowledge/can-fd-the-basic-idea), [LIN](https://www.lin-cia.org/technology), [Vector](https://certification.vector.com/mod/page/view.php?id=400) and [OPEN Alliance](https://opensig.org/wp-content/uploads/2024/05/TC9-MultiGBASE-T1-channel-and-components-v1.1-public.pdf) documentation.

#### 2. CAN (Controller Area Network)

CAN is a multi-master, message-based communication protocol developed by Bosch for reliable communication between automotive ECUs.

##### Architecture

<img src="/static/vehicle-can.svg" style="width:100%;max-width:540px;height:auto" alt="Engine, ABS, airbag and transmission ECUs share the CAN bus">

##### Key features

- Maximum speed of 1 Mbps for Classical CAN.
- Maximum payload of 8 bytes.
- Uses differential signaling through CAN_H and CAN_L.
- Supports multiple transmitting nodes.
- Supports automatic error detection and retransmission.
- Uses 11-bit or 29-bit message identifiers.

##### How arbitration works

Suppose three ECUs start transmitting simultaneously.

| ECU | Message ID | Priority |
|---|---|---|
| Brake ECU | 0x100 | Highest |
| Engine ECU | 0x200 | Medium |
| Dashboard ECU | 0x300 | Lowest |

For these standard CAN frames, the message with the lowest numerical identifier wins arbitration.

CAN uses two logical states.

- **Dominant bit:** Logic 0
- **Recessive bit:** Logic 1

If one ECU transmits a recessive bit but reads a dominant bit during arbitration, it loses arbitration and stops transmitting.

The winning ECU continues transmitting without losing its data.

This mechanism is called **non-destructive bitwise arbitration**.

##### Applications

- Engine management
- ABS
- Transmission control
- Instrument cluster

#### 3. CAN FD (CAN Flexible Data Rate)

CAN FD is an enhanced version of Classical CAN that supports larger payloads and higher data transfer rates.

##### CAN vs CAN FD

| Feature | Classical CAN | CAN FD |
|---|---|---|
| Maximum payload | 8 bytes | 64 bytes |
| Arbitration speed | Up to 1 Mbps | Up to 1 Mbps |
| Data phase speed | Up to 1 Mbps | Typically 2–8 Mbps |
| Bit rate switching | No | Yes |
| CRC | 15-bit | 17-bit or 21-bit |
| Remote frames | Supported | Not supported in FD format |

##### How CAN FD works

CAN FD can use [two different bit rates](https://can-cia.org/can-knowledge/can-fd-the-basic-idea) within a single frame.

<img src="/static/vehicle-fd.svg" style="width:100%;max-width:540px;height:auto" alt="CAN FD arbitration at 500 Kbps, BRS, data and CRC at 5 Mbps, ACK and EOF at 500 Kbps">

**BRS (Bit Rate Switch)** allows switching to a higher bit rate during the data phase.

##### Example

Suppose an ECU needs to transmit 64 bytes of sensor data.

- Classical CAN requires at least 8 data frames.
- CAN FD requires only 1 data frame.

This reduces communication overhead and improves throughput.

##### Applications

- ECU firmware updates
- Advanced diagnostics
- Battery management systems
- ADAS sensor communication

**Important interview point:** Classical CAN controllers generally cannot receive CAN FD frames without generating errors unless they have specific FD-tolerant capabilities.

#### 4. LIN (Local Interconnect Network)

LIN is a low-cost, single-wire serial communication protocol used for low-speed automotive applications.

##### Architecture

<img src="/static/vehicle-lin.svg" style="width:100%;max-width:540px;height:auto" alt="Body control module commands window motor, mirror controller and door lock over LIN">

##### Key features

- Maximum speed of 20 Kbps.
- Single signal wire.
- Maximum payload of 8 bytes.
- UART-based communication.
- Single commander and multiple responders.
- Schedule-based communication.
- Low implementation cost.

##### How LIN works

The commander controls communication using a predefined schedule table.

A LIN frame consists of two parts.

| Header | Response |
|---|---|
| Break | Data |
| Sync | Checksum |
| Protected Identifier | |

1. The commander sends a frame header.
2. The configured publisher identifies the requested frame.
3. The publisher transmits the response.
4. Interested nodes receive the data.

##### Example

The Body Control Module periodically requests the window position from the window controller.

Since window movement requires relatively low communication bandwidth, LIN provides a cost-effective solution.

##### Applications

- Power windows
- Seat adjustment
- Side mirrors
- Door locks
- Interior lighting

#### 5. FlexRay

FlexRay is a high-speed, deterministic automotive communication protocol designed for applications requiring predictable timing and fault tolerance.

##### Architecture

<img src="/static/vehicle-flexray.svg" style="width:100%;max-width:540px;height:auto" alt="Steering, brake and suspension ECUs connect to both FlexRay channels">

##### Key features

- 10 Mbps per channel.
- Supports two independent communication channels.
- Maximum payload of 254 bytes.
- Supports clock synchronization.
- Supports redundant communication.
- Provides deterministic communication through scheduled time slots.

##### How FlexRay works

FlexRay divides communication into repeating communication cycles.

<img src="/static/vehicle-cycle.svg" style="width:100%;max-width:540px;height:auto" alt="FlexRay cycle with static segment, dynamic segment, symbol window and network idle time">

| Segment | Responsibility |
|---|---|
| Static Segment | Fixed time slots for deterministic communication |
| Dynamic Segment | Flexible communication using minislots |
| Symbol Window | Special network symbols |
| Network Idle Time | Idle period supporting clock synchronization |

##### Example

Suppose a communication cycle has the following static slots.

| Time slot | ECU |
|---|---|
| Slot 1 | Brake ECU |
| Slot 2 | Steering ECU |
| Slot 3 | Suspension ECU |

Each ECU knows exactly when it is allowed to transmit.

This provides predictable communication latency.

##### Applications

- Brake-by-wire
- Steer-by-wire
- Active suspension
- Safety-critical chassis control

FlexRay adoption in newer vehicle architectures has declined as CAN FD and Automotive Ethernet have become more widely used.

#### 6. Automotive Ethernet

Automotive Ethernet adapts Ethernet technology for automotive environments, supporting high-bandwidth communication between ECUs, sensors and computing platforms.

##### Architecture

<img src="/static/vehicle-ethernet.svg" style="width:100%;max-width:540px;height:auto" alt="Camera, LiDAR, ADAS, infotainment and gateway connected to an Ethernet switch">

##### Key features

- High communication bandwidth.
- Typically uses a single twisted pair.
- Supports switched, full-duplex communication on common point-to-point variants.
- Supports TCP/IP and UDP/IP.
- Supports Time-Sensitive Networking (TSN).
- Supports service-oriented communication.

##### Automotive Ethernet standards

| Standard | Speed |
|---|---:|
| 10BASE-T1S | 10 Mbps |
| 100BASE-T1 | 100 Mbps |
| 1000BASE-T1 | 1 Gbps |
| 2.5GBASE-T1 | 2.5 Gbps |
| 5GBASE-T1 | 5 Gbps |
| 10GBASE-T1 | 10 Gbps |

##### Common protocols

| Protocol | Purpose |
|---|---|
| SOME/IP | Service-oriented communication |
| DoIP | Diagnostics over IP |
| TCP | Reliable data transmission |
| UDP | Low-overhead data transmission |
| TSN | Deterministic Ethernet communication |
| PTP/gPTP | Clock synchronization |

##### Why is Automotive Ethernet required?

Consider an ADAS camera generating uncompressed video.

- Resolution = 1920 × 1080
- Frame rate = 30 FPS
- Pixel size = 24 bits

Required bandwidth:

1920 × 1080 × 30 × 24

= 1,492,992,000 bits/sec

≈ 1.49 Gbps

Classical CAN, CAN FD, LIN and FlexRay cannot directly handle this bandwidth.

Even 1 Gbps Ethernet would require compression or reduced image data. A 2.5 Gbps Ethernet link could accommodate this stream, subject to overhead and available capacity.

##### Applications

- ADAS cameras
- LiDAR
- Autonomous driving
- Infotainment
- Over-the-air software updates
- Centralized vehicle computing

#### 7. How all these protocols are used in a vehicle

<img src="/static/vehicle-gateway.svg" style="width:100%;max-width:540px;height:auto" alt="Central gateway links LIN, CAN, CAN FD, FlexRay and Automotive Ethernet to vehicle subsystems">

The gateway ECU enables communication between different vehicle networks. Actual vehicle architectures vary, and a vehicle may use only a subset of these protocols.

#### Short interview answer

- **LIN** is used for low-cost, low-speed applications such as windows and mirrors.
- **CAN** is used for reliable, priority-based ECU communication.
- **CAN FD** provides higher bandwidth and larger payloads than Classical CAN.
- **FlexRay** provides deterministic, time-triggered communication with optional redundancy.
- **Automotive Ethernet** provides high-bandwidth communication for cameras, ADAS, infotainment and modern vehicle computing architectures.

### What is UDS (Unified Diagnostic Services)? Explain diagnostic sessions, DTCs and commonly used service IDs. {M}

**UDS (Unified Diagnostic Services)** is an application-layer diagnostic communication protocol defined by **[ISO 14229](https://www.iso.org/standard/87962.html)** that allows an external diagnostic tester to communicate with automotive Electronic Control Units (ECUs).

It is used for:

- ECU fault detection and diagnosis.
- Reading and clearing Diagnostic Trouble Codes (DTCs).
- ECU firmware updates.
- Reading sensor values.
- ECU configuration and calibration.
- Actuator testing.
- Reading vehicle identification information.

#### 1. UDS Architecture

UDS follows a **client-server architecture**, where the diagnostic tester acts as a client and the ECU acts as a server.

<img src="/static/uds-architecture.svg" style="width:100%;max-width:480px;height:auto" alt="Diagnostic tester communicates via the OBD-II connector and vehicle network with four ECUs">

UDS can operate over different communication networks.

| Protocol | Standard |
|---|---|
| UDS Application Layer | ISO 14229-1 |
| UDS over CAN | ISO 14229-3 |
| ISO-TP | ISO 15765-2 |
| Diagnostics over IP (DoIP) | ISO 13400 |
| UDS over FlexRay | ISO 14229-4 |

##### UDS Protocol Stack over CAN

<img src="/static/uds-stack.svg" style="width:100%;max-width:480px;height:auto" alt="UDS over ISO-TP, CAN controller, transceiver and differential bus">

UDS defines **what diagnostic operation needs to be performed**, while ISO-TP handles segmentation and reassembly of diagnostic messages over CAN.

---

#### 2. What is a UDS Service ID (SID)?

A Service Identifier (SID) is a one-byte value that identifies the diagnostic operation requested by the tester.

##### Request format

| Service ID | Sub-function (optional) | Data (optional) |
|---|---|---|

##### Positive response format

| Response SID | Response Parameters | Data |
|---|---|---|

The positive response SID is generally calculated as:

```c
Positive_Response_SID = Request_SID + 0x40;
```

##### Example

Suppose a diagnostic tester wants to read the Vehicle Identification Number (VIN).

```text
Request  : 22 F1 90
Response : 62 F1 90 57 56 57 ...
```

| Byte | Meaning |
|---|---|
| `0x22` | ReadDataByIdentifier |
| `0xF190` | VIN Data Identifier |
| `0x62` | Positive response SID |
| Remaining bytes | VIN data |

Here, `0xF190` is called a **DID (Data Identifier)**.

A DID is a 16-bit identifier used to identify a particular data item inside an ECU.

All message examples below show UDS application-layer bytes without CAN headers or ISO-TP framing.

---

#### 3. What are Diagnostic Sessions?

A diagnostic session determines which diagnostic services and functionalities are available inside an ECU at a particular time.

UDS uses the **DiagnosticSessionControl service (`0x10`)** to switch between diagnostic sessions.

##### Types of Diagnostic Sessions

| Session | Sub-function | Request | Purpose |
|---|---|---|---|
| Default Session | `0x01` | `10 01` | Normal ECU operation |
| Programming Session | `0x02` | `10 02` | Firmware programming |
| Extended Diagnostic Session | `0x03` | `10 03` | Advanced diagnostics |
| Safety System Diagnostic Session | `0x04` | `10 04` | Specialized safety-system diagnostics, where supported |

##### A. Default Session (0x01)

An ECU normally enters the default diagnostic session after power-on or reset.

It generally supports basic diagnostic operations.

- Reading ECU identification.
- Reading DTCs.
- Reading basic sensor information.
- Switching diagnostic sessions.

```text
Request  : 10 01
Response : 50 01 00 32 01 F4
```

##### B. Programming Session (0x02)

The programming session is used for ECU firmware updates and reprogramming.

Typical operations include:

- Flash memory erasing.
- Firmware downloading.
- Firmware verification.
- ECU reset.

```text
Request  : 10 02
Response : 50 02 00 32 01 F4
```

Additional authorization and programming conditions may be required.

##### C. Extended Diagnostic Session (0x03)

The extended diagnostic session provides access to advanced diagnostic functionalities.

Typical operations include:

- Actuator testing.
- ECU calibration.
- Advanced sensor monitoring.
- Routine execution.
- ECU configuration.

```text
Request  : 10 03
Response : 50 03 00 32 01 F4
```

##### Diagnostic Session Transition

<img src="/static/uds-sessions.svg" style="width:100%;max-width:480px;height:auto" alt="Default to extended to programming sessions and return paths after timeout or reset">

The exact session transitions and permitted services depend on the ECU manufacturer's configuration.

##### Understanding the session response

Consider the following positive response.

```text
50 03 00 32 01 F4
```

| Bytes | Meaning |
|---|---|
| `50` | Positive response to service `0x10` |
| `03` | Extended diagnostic session |
| `00 32` | P2Server_max = 50 ms |
| `01 F4` | P2*Server_max = 500 × 10 ms = 5000 ms |

- **P2:** Maximum normal server response time.
- **P2\*:** Extended server response time after a Response Pending indication.
- **S3:** Session inactivity timeout.

These timing values are illustrative and ECU-dependent.

---

#### 4. What is Tester Present (0x3E)?

When an ECU enters a non-default diagnostic session, it generally starts an S3 session timer.

If the ECU does not receive diagnostic communication within the configured timeout, it returns to the default session.

To prevent this, the tester periodically sends a **[TesterPresent](https://www.autosar.org/fileadmin/standards/R26-11/CP/AUTOSAR_CP_SWS_DiagnosticCommunicationManager.pdf#page=198)** request.

```text
Request  : 3E 00
Response : 7E 00
```

##### Example

Assume:

- S3 timeout = 5 seconds.
- TesterPresent interval = 2 seconds.

<img src="/static/uds-present.svg" style="width:100%;max-width:480px;height:auto" alt="TesterPresent every two seconds maintains the session until five seconds of inactivity">

The tester can also send `3E 80` to suppress the positive response and reduce communication traffic.

---

#### 5. What is a DTC (Diagnostic Trouble Code)?

A Diagnostic Trouble Code is a code generated by an ECU when it detects a fault or abnormal condition in a vehicle system.

##### Examples

| DTC | Description |
|---|---|
| P0300 | Random or multiple cylinder misfire |
| P0128 | Coolant temperature below thermostat regulating temperature |
| P0171 | System too lean — Bank 1 |
| P0420 | Catalyst system efficiency below threshold — Bank 1 |
| U0100 | Lost communication with ECM/PCM |

##### DTC Categories

| Prefix | System |
|---|---|
| P | Powertrain |
| B | Body |
| C | Chassis |
| U | Network communication |

These prefixes represent commonly used SAE/OBD-style DTCs. UDS also supports manufacturer-specific DTC formats.

##### How a DTC is generated

<img src="/static/uds-fault.svg" style="width:100%;max-width:480px;height:auto" alt="A disconnected temperature sensor triggers monitoring, confirmation, DTC storage and retrieval">

1. The ECU periodically monitors the temperature sensor.
2. The sensor reading goes outside the valid range.
3. Diagnostic software detects a possible fault.
4. Debouncing logic determines whether the fault persists.
5. The ECU updates the DTC status and stores fault information according to its configuration.
6. A diagnostic tester reads the stored DTC.

##### Illustrative embedded C code

```c
#define SENSOR_MIN     100
#define SENSOR_MAX     4000
#define FAULT_LIMIT    5

static uint8_t fault_count = 0;

void Monitor_TemperatureSensor(void)
{
    uint16_t adc = Read_ADC();

    if (adc < SENSOR_MIN || adc > SENSOR_MAX)
    {
        if (fault_count < FAULT_LIMIT)
        {
            fault_count++;

            if (fault_count == FAULT_LIMIT)
            {
                Store_DTC(0x123456);
            }
        }
    }
    else
    {
        fault_count = 0;
    }
}
```

Here, the ECU stores a fault after five consecutive invalid readings to avoid reporting temporary disturbances as persistent faults.

In AUTOSAR, the Diagnostic Event Manager (DEM) typically handles event processing, debouncing, DTC status and fault storage.

---

#### 6. DTC Status Byte

A common UDS DTC record contains:

- 3 bytes of DTC information.
- 1 byte of DTC status.

Each bit of the [status byte](https://www.autosar.org/fileadmin/standards/R20-11/AP/AUTOSAR_SWS_Diagnostics.pdf#page=25) represents a particular fault condition.

| Bit | Mask | Status | Meaning |
|---|---|---|---|
| 0 | `0x01` | testFailed | Latest test failed |
| 1 | `0x02` | testFailedThisOperationCycle | Failed during current operation cycle |
| 2 | `0x04` | pendingDTC | Fault is pending |
| 3 | `0x08` | confirmedDTC | Fault is confirmed |
| 4 | `0x10` | testNotCompletedSinceLastClear | Test has not completed since clearing |
| 5 | `0x20` | testFailedSinceLastClear | Test failed since clearing |
| 6 | `0x40` | testNotCompletedThisOperationCycle | Test has not completed during current cycle |
| 7 | `0x80` | warningIndicatorRequested | Warning indicator requested |

##### Example

Suppose the DTC status byte is `0x2F`.

```c
0x2F = 0010 1111
```

| Bit | Status |
|---|---|
| Bit 0 | Test failed |
| Bit 1 | Failed during current cycle |
| Bit 2 | Pending DTC |
| Bit 3 | Confirmed DTC |
| Bit 5 | Failed since last clear |

##### Checking DTC status in C

```c
#define DTC_TEST_FAILED  (1U << 0)
#define DTC_PENDING      (1U << 2)
#define DTC_CONFIRMED    (1U << 3)

uint8_t status = 0x2F;

if (status & DTC_CONFIRMED)
{
    printf("Confirmed DTC\n");
}
```

---

#### 7. Commonly Used UDS Service IDs

| SID | Positive Response | Service Name | Purpose |
|---|---|---|---|
| `0x10` | `0x50` | DiagnosticSessionControl | Change diagnostic session |
| `0x11` | `0x51` | ECUReset | Reset ECU |
| `0x14` | `0x54` | ClearDiagnosticInformation | Clear DTCs |
| `0x19` | `0x59` | ReadDTCInformation | Read DTCs |
| `0x22` | `0x62` | ReadDataByIdentifier | Read ECU data |
| `0x23` | `0x63` | ReadMemoryByAddress | Read permitted memory |
| `0x27` | `0x67` | SecurityAccess | Authorize protected operations |
| `0x28` | `0x68` | CommunicationControl | Control network communication |
| `0x29` | `0x69` | Authentication | Authenticate diagnostic clients |
| `0x2E` | `0x6E` | WriteDataByIdentifier | Write ECU data |
| `0x2F` | `0x6F` | InputOutputControlByIdentifier | Control inputs and outputs |
| `0x31` | `0x71` | RoutineControl | Execute ECU routines |
| `0x34` | `0x74` | RequestDownload | Initiate data download to ECU |
| `0x35` | `0x75` | RequestUpload | Initiate data upload from ECU |
| `0x36` | `0x76` | TransferData | Transfer data blocks |
| `0x37` | `0x77` | RequestTransferExit | Complete data transfer |
| `0x3E` | `0x7E` | TesterPresent | Maintain diagnostic session |
| `0x85` | `0xC5` | ControlDTCSetting | Enable or disable DTC setting |

[Service availability](https://help.jifeline.net/hc/en-gb/articles/4402037815442-UDS-Protocol-Guide) depends on the ECU implementation, [active session](https://uds.readthedocs.io/en/latest/pages/knowledge_base/service.html) and authorization level.

---

#### 8. Common UDS Request and Response Examples

##### A. Read ECU VIN — Service 0x22

```text
Request  : 22 F1 90
Response : 62 F1 90 57 56 57 ...
```

Reads the vehicle's identification number.

##### B. Read Confirmed DTCs — Service 0x19

```text
Request  : 19 02 08
Response : 59 02 FF 12 34 56 2F
```

| Bytes | Meaning |
|---|---|
| `19` | ReadDTCInformation |
| `02` | ReportDTCByStatusMask |
| `08` | Confirmed DTC status mask |
| `59` | Positive response |
| `FF` | Supported DTC status bits in this example |
| `12 34 56` | Three-byte DTC |
| `2F` | DTC status byte |

The response can contain [multiple DTC records](https://floatingecu.com/reference/uds-0x19-read-dtc-information).

##### C. Clear DTCs — Service 0x14

```text
Request  : 14 FF FF FF
Response : 54
```

`FF FF FF` represents the all-DTC group.

Clearing a DTC does not repair the underlying fault. If the fault persists, the ECU may detect and store it again.

##### D. ECU Reset — Service 0x11

```text
Request  : 11 01
Response : 51 01
```

| Sub-function | Description |
|---|---|
| `0x01` | Hard Reset |
| `0x02` | Key Off On Reset |
| `0x03` | Soft Reset |

---

#### 9. What is a Negative Response Code (NRC)?

When an ECU cannot successfully execute a diagnostic request, it may send a negative response explaining the reason.

##### Negative response format

| Byte 1 | Byte 2 | Byte 3 |
|---|---|---|
| `0x7F` | Requested SID | NRC |

##### Example

```text
Request  : 22 F1 90
Response : 7F 22 31
```

| Byte | Meaning |
|---|---|
| `0x7F` | Negative response |
| `0x22` | Requested service |
| `0x31` | Request out of range |

##### Common Negative Response Codes

| NRC | Meaning |
|---|---|
| `0x10` | General Reject |
| `0x11` | Service Not Supported |
| `0x12` | Sub-function Not Supported |
| `0x13` | Incorrect Message Length or Invalid Format |
| `0x21` | Busy Repeat Request |
| `0x22` | Conditions Not Correct |
| `0x24` | Request Sequence Error |
| `0x31` | Request Out Of Range |
| `0x33` | Security Access Denied |
| `0x35` | Invalid Key |
| `0x36` | Exceeded Number Of Attempts |
| `0x37` | Required Time Delay Not Expired |
| `0x78` | Response Pending |
| `0x7E` | Sub-function Not Supported In Active Session |
| `0x7F` | Service Not Supported In Active Session |

##### Why is NRC 0x78 important?

Suppose an ECU needs two seconds to complete a diagnostic routine, but its configured P2 response time is 50 ms.

The ECU can send a Response Pending message before the timeout.

<img src="/static/uds-pending.svg" style="width:100%;max-width:480px;height:auto" alt="ECU responds with NRC 0x78 before returning the final routine result">

This informs the tester that the request is still being processed and that it should wait according to the extended response timing.

---

#### 10. How UDS Works in AUTOSAR

In AUTOSAR Classic, diagnostic functionality is primarily handled by the **DCM and DEM modules**.

<img src="/static/uds-autosar.svg" style="width:100%;max-width:480px;height:auto" alt="CAN driver, CanIf, CanTp and PduR route diagnostics to DCM, which connects to DEM and RTE">

| Module | Responsibility |
|---|---|
| CAN Driver | Access CAN hardware |
| CanIf | CAN hardware abstraction |
| CanTp | ISO-TP segmentation and reassembly |
| PduR | Route diagnostic messages |
| DCM | Process UDS requests and generate responses |
| DEM | Manage diagnostic events and DTCs |
| NvM | Manage persistent fault storage |
| RTE | Interface with application components |
| SWC | Monitor application-specific faults |

##### Difference between DCM and DEM

| Feature | DCM | DEM |
|---|---|---|
| Full form | Diagnostic Communication Manager | Diagnostic Event Manager |
| Main purpose | Diagnostic communication | Fault management |
| Handles UDS requests | Yes | Through DCM |
| Manages sessions | Yes | No |
| Manages DTC status | No | Yes |
| Fault debouncing | No | Yes, when configured |
| Manages fault memory | No | Yes |

For example, when a tester sends service `0x19`, DCM receives the request, retrieves the relevant DTC information from DEM and sends the response back to the tester.

---

#### 11. Difference between SID, DID, DTC and NRC

| Term | Full Form | Size | Example |
|---|---|---|---|
| SID | Service Identifier | 1 byte | `0x22` |
| DID | Data Identifier | 2 bytes | `0xF190` |
| DTC | Diagnostic Trouble Code | Typically 3 bytes in UDS | `0x123456` |
| NRC | Negative Response Code | 1 byte | `0x78` |

#### Short interview answer

UDS is an ISO 14229 application-layer protocol used for ECU diagnostics, fault management, configuration and firmware programming.

It supports diagnostic sessions such as Default, Extended and Programming sessions. DTCs identify detected vehicle faults, while service IDs specify diagnostic operations.

The most important service IDs to remember are:

- `0x10` — Diagnostic Session Control
- `0x11` — ECU Reset
- `0x14` — Clear DTCs
- `0x19` — Read DTCs
- `0x22` — Read Data
- `0x27` — Security Access
- `0x2E` — Write Data
- `0x31` — Routine Control
- `0x34` — Request Download
- `0x36` — Transfer Data
- `0x37` — Transfer Exit
- `0x3E` — Tester Present

In AUTOSAR, DCM handles diagnostic communication, while DEM manages diagnostic events and fault information.

### How does an automotive ECU bootloader work? Explain firmware flashing over CAN using UDS. {M}

An **automotive ECU bootloader** is a small firmware program that executes after an ECU is powered on or reset. It is responsible for initializing essential hardware, validating application firmware, performing firmware updates and transferring control to the main application.

In automotive systems, firmware updates are commonly performed using **UDS (ISO 14229) over CAN through ISO-TP (ISO 15765-2)**.

This process is also called **ECU flashing or ECU reprogramming**.

#### 1. Why is a Bootloader Required?

Suppose a vehicle manufacturer discovers a software bug in the engine control ECU after selling the vehicle.

Without a suitable bootloader, updating the firmware may require physically accessing the ECU and connecting a hardware programmer such as JTAG or SWD.

With a bootloader, firmware can be updated through the vehicle's diagnostic interface.

##### Responsibilities of an ECU Bootloader

- Initialize essential hardware.
- Initialize CAN communication.
- Receive diagnostic requests.
- Validate firmware authenticity and integrity.
- Erase and program flash memory.
- Handle interrupted firmware updates.
- Transfer control to the application.
- Prevent unauthorized firmware installation.

---

#### 2. Automotive ECU Flash Memory Layout

Consider an ARM Cortex-M based automotive microcontroller with 1 MB of flash memory.

| Start Address | End Address | Size | Description |
|---|---|---|---|
| `0x08000000` | `0x0800FFFF` | 64 KB | Bootloader |
| `0x08010000` | `0x080EFFFF` | 896 KB | Application firmware |
| `0x080F0000` | `0x080FFFFF` | 64 KB | Metadata and configuration |

<img src="/static/ecu-boot-layout.svg" style="width:100%;max-width:480px;height:auto" alt="Flash layout with a 64 KB bootloader, 896 KB application and 64 KB metadata region">

The bootloader generally resides in a protected flash memory region so that updating the application does not accidentally erase the bootloader itself.

The metadata region may contain:

- Firmware version.
- Application size.
- Application validity flag.
- Firmware hash.
- Digital signature or signature metadata.
- Programming status.
- Boot attempt counter.

The actual memory layout depends on the microcontroller and ECU manufacturer.

---

#### 3. How Does an ECU Bootloader Work After Reset?

<img src="/static/ecu-boot-reset.svg" style="width:100%;max-width:480px;height:auto" alt="After reset, a programming request or invalid application starts programming. Only a verified image runs.">

##### Step 1. Execute Bootloader

After reset, the processor starts executing its configured boot sequence.

On a typical Cortex-M microcontroller booting directly from flash, the processor reads the first two entries of the bootloader vector table.

| Address | Content |
|---|---|
| `0x08000000` | Initial Main Stack Pointer (MSP) |
| `0x08000004` | Bootloader Reset Handler address |

The processor loads the stack pointer and starts executing the reset handler.

Some automotive microcontrollers execute an internal Boot ROM before transferring control to the flash bootloader.

##### Step 2. Initialize Hardware

The bootloader initializes the minimum hardware required for firmware programming.

```c
void Bootloader_Init(void)
{
    Clock_Init();
    GPIO_Init();
    CAN_Init();
    Watchdog_Init();
    Flash_Init();
}
```

##### Step 3. Check Programming Request

The bootloader checks whether a firmware update has been requested.

A programming request may be indicated through:

- A retained RAM flag.
- A non-volatile memory flag.
- A diagnostic request.
- An invalid application image.
- A previous incomplete firmware update.

##### Step 4. Validate Application Firmware

The bootloader checks whether the existing application is valid.

```c
bool Is_Application_Valid(void)
{
    if (!Check_Image_Header())
        return false;

    if (!Check_Image_Bounds())
        return false;

    if (!Verify_Firmware_Signature())
        return false;

    if (!Check_Firmware_Version())
        return false;

    return true;
}
```

##### Step 5. Jump to Application

If the application is valid and no programming request exists, the bootloader transfers control to the application.

Otherwise, it enters programming or recovery mode.

##### Simplified Bootloader Code

```c
int main(void)
{
    Bootloader_Init();

    if (Programming_Request_Present())
    {
        Enter_Programming_Mode();
    }
    else if (Is_Application_Valid())
    {
        Jump_To_Application();
    }
    else
    {
        Enter_Programming_Mode();
    }

    while (1)
    {
        UDS_MainFunction();
        Watchdog_Refresh();
    }
}
```

This is illustrative pseudocode. Production bootloaders require additional state management, authorization, timeout handling and recovery mechanisms.

---

#### 4. How Does the Application Request Bootloader Mode?

Suppose the ECU is currently running its normal application and a diagnostic tester requests a firmware update.

<img src="/static/ecu-boot-request.svg" style="width:100%;max-width:660px;height:auto" alt="Application sets a retained flag before software reset so the bootloader can continue the programming session">

The application can store a programming request flag in a retained RAM region that is preserved across the relevant software reset.

##### Application-side example

```c
#define BOOT_REQUEST  0xA5A5A5A5U

__attribute__((section(".noinit")))
volatile uint32_t boot_flag;

void Request_Bootloader(void)
{
    boot_flag = BOOT_REQUEST;

    __DSB();

    NVIC_SystemReset();
}
```

##### Bootloader-side example

```c
if (boot_flag == BOOT_REQUEST)
{
    boot_flag = 0;

    Enter_Programming_Mode();
}
```

Both application and bootloader must agree on the memory location of `boot_flag`.

The linker script and startup code must ensure that this memory region is preserved across the intended reset.

The flag only requests programming mode. It does not authorize firmware installation.

---

#### 5. Firmware Flashing Architecture over CAN

<img src="/static/ecu-boot-architecture.svg" style="width:100%;max-width:480px;height:auto" alt="Firmware passes from the tester over CAN through ISO-TP and UDS to the bootloader and flash driver">

| Component | Responsibility |
|---|---|
| Diagnostic Tester | Sends firmware and diagnostic commands |
| CAN Controller | Transmits and receives CAN frames |
| ISO-TP | Segments and reassembles large messages |
| UDS | Defines diagnostic services |
| Bootloader | Controls firmware update sequence |
| Flash Driver | Erases and programs flash memory |
| Flash Memory | Stores application firmware |

---

#### 6. UDS Services Used for Firmware Flashing

| Service ID | Positive Response | Service Name | Purpose |
|---|---|---|---|
| `0x10` | `0x50` | DiagnosticSessionControl | Enter programming session |
| `0x27` | `0x67` | SecurityAccess | Authorize protected operations |
| `0x29` | `0x69` | Authentication | Authenticate diagnostic client |
| `0x31` | `0x71` | RoutineControl | Erase memory and verify firmware |
| `0x34` | `0x74` | RequestDownload | Initiate firmware download |
| `0x36` | `0x76` | TransferData | Transfer firmware blocks |
| `0x37` | `0x77` | RequestTransferExit | Complete data transfer |
| `0x11` | `0x51` | ECUReset | Restart ECU |
| `0x3E` | `0x7E` | TesterPresent | Maintain diagnostic session |

UDS standardizes [these services](https://uds.readthedocs.io/en/latest/pages/knowledge_base/service.html). The complete programming sequence, authorization methods and supported routines depend on the ECU manufacturer.

---

#### 7. Complete Firmware Flashing Sequence

The following diagram shows a typical authorized ECU firmware update.

<img src="/static/ecu-boot-sequence.svg" style="width:100%;max-width:660px;height:auto" alt="Authorized flashing sequence from programming session to erase, download, repeated block transfers, verification and reset">

##### Step 1. Enter Programming Session — 0x10

The diagnostic tester requests the ECU to enter programming mode.

```text
Request  : 10 02
Response : 50 02 00 32 01 F4
```

The ECU may check programming conditions such as:

- Vehicle is stationary.
- Battery voltage is sufficient.
- Engine is stopped.
- ECU is in an appropriate operating state.
- Required authorization conditions are satisfied.

##### Step 2. Authorization — 0x27 or 0x29

Before allowing firmware modification, the ECU verifies that the diagnostic tester is authorized.

Depending on the implementation, the ECU may use:

- SecurityAccess (`0x27`).
- Authentication (`0x29`).
- Certificate-based authentication.
- Hardware Security Module (HSM).
- Manufacturer-specific authorization mechanisms.

This prevents unauthorized diagnostic clients from modifying ECU firmware.

##### Step 3. Erase Flash Memory — 0x31

The tester requests execution of a memory erase routine through RoutineControl.

The bootloader:

1. Validates the requested memory region.
2. Checks programming authorization.
3. Marks the application being updated as invalid.
4. Unlocks the required flash region.
5. Erases the selected flash sectors.
6. Verifies erase completion.

The bootloader must protect its own memory region and other reserved areas.

Flash memory generally needs to be erased before previously programmed locations can be rewritten.

##### Step 4. Request Download — 0x34

The tester provides information about the incoming firmware image.

| Parameter | Description |
|---|---|
| Data Format Identifier | Compression and encryption format |
| Address and Length Format Identifier | Size of address and length fields |
| Memory Address | Target application memory location |
| Memory Size | Amount of data to download |

The ECU validates the request and returns its supported maximum transfer block length.

##### Step 5. Transfer Data — 0x36

The firmware image is divided into multiple blocks and transferred to the ECU.

Each TransferData request contains:

| Service ID | Block Sequence Counter | Firmware Data |
|---|---|---|
| `0x36` | 1 byte | Variable length |

The block sequence counter helps detect missing, repeated or incorrectly ordered transfer blocks.

<img src="/static/ecu-boot-blocks.svg" style="width:100%;max-width:480px;height:auto" alt="The bootloader receives sequential firmware blocks and programs application flash">

##### Example

Suppose:

- Firmware size = 512 KB.
- Firmware payload per UDS block = 256 bytes.

Total firmware blocks:

(512 × 1024) / 256 = 2048

The tester must transfer 2,048 firmware blocks.

The ECU acknowledges each successfully accepted block using service response `0x76`.

##### Step 6. Request Transfer Exit — 0x37

After all firmware blocks have been transmitted, the tester requests transfer completion.

```text
Request  : 37
Response : 77
```

The bootloader checks whether the expected amount of firmware has been received and finalizes any pending flash writes.

##### Step 7. Verify Firmware — 0x31

The bootloader verifies the downloaded firmware before allowing execution.

Typical verification mechanisms include:

| Mechanism | Purpose |
|---|---|
| CRC | Detect accidental data corruption |
| SHA-256 | Calculate firmware digest |
| Digital signature | Verify firmware authenticity and integrity |
| Version check | Prevent unauthorized downgrade |
| Compatibility check | Ensure firmware matches ECU hardware |
| Dependency check | Verify compatibility with other software components |

A CRC alone cannot establish firmware authenticity.

##### Step 8. ECU Reset — 0x11

After successful verification, the new firmware is marked valid.

```text
Request  : 11 01
Response : 51 01
```

The ECU resets, executes the bootloader again, validates the application and transfers control to the newly installed firmware.

---

#### 8. How Can CAN Transfer a Large Firmware Image When It Supports Only 8 Bytes?

This is one of the most important automotive embedded interview questions.

Classical CAN supports a maximum payload of 8 bytes per frame, whereas firmware images may contain several megabytes.

This problem is solved using **ISO-TP (ISO 15765-2)**.

[ISO-TP](https://docs.kernel.org/networking/iso15765-2.html) divides a large diagnostic message into multiple CAN frames and reassembles them at the receiver.

##### Types of ISO-TP Frames

| Frame | Type | Purpose |
|---|---|---|
| Single Frame (SF) | `0x0` | Transfer small messages |
| First Frame (FF) | `0x1` | Start a multi-frame message |
| Consecutive Frame (CF) | `0x2` | Transfer remaining data |
| Flow Control (FC) | `0x3` | Control transmission rate and block size |

##### Example — Transferring a 20-byte diagnostic message

Assume Classical CAN with normal addressing.

<img src="/static/ecu-boot-isotp.svg" style="width:100%;max-width:480px;height:auto" alt="ISO-TP transfers 20 bytes in a first frame and two consecutive frames after flow control">

##### CAN Frame Breakdown

| Frame | ISO-TP Header | Data |
|---|---|---|
| First Frame | `10 14` | 6 bytes |
| Flow Control | `30 00 00` | Control information |
| Consecutive Frame 1 | `21` | 7 bytes |
| Consecutive Frame 2 | `22` | 7 bytes |

Total diagnostic data:

6 + 7 + 7 = 20 bytes

Here, `0x14` represents 20 bytes in decimal.

##### Flow Control Parameters

| Parameter | Meaning |
|---|---|
| FS | Flow Status |
| BS | Block Size |
| STmin | Minimum separation time between consecutive frames |

ISO-TP ensures that the sender does not transmit data faster than the receiver can process it under the configured flow-control constraints.

**Important interview point:** UDS block sequence counters and ISO-TP consecutive frame sequence numbers are different mechanisms operating at different protocol layers.

---

#### 9. Why Does the Flash Driver Execute from RAM?

Many microcontrollers cannot execute instructions from a flash bank while that same bank is being erased or programmed.

If the flash programming function itself resides in the busy flash bank, the processor may stall or experience a fault, depending on the microcontroller.

A common solution is to execute flash programming routines from SRAM.

<img src="/static/ecu-boot-ram.svg" style="width:100%;max-width:480px;height:auto" alt="Flash driver copied to SRAM before erase and programming">

##### Example

```c
__attribute__((section(".ramfunc")))
void Flash_Program_Function(void)
{
    /* MCU-specific flash programming */
}
```

The linker script places the execution address of this function in SRAM while maintaining its initial load image in flash.

During initialization, startup code copies the function from flash to SRAM.

The developer must also ensure that required constants, called functions and interrupt handlers remain accessible during programming.

Microcontrollers supporting read-while-write across independent flash banks may allow other implementation approaches.

---

#### 10. How Does the Bootloader Jump to the Application?

Consider an ARM Cortex-M application starting at:

```c
#define APP_BASE  0x08010000U
```

The application's vector table contains:

| Address | Content |
|---|---|
| `0x08010000` | Application initial MSP |
| `0x08010004` | Application Reset Handler |
| `0x08010008` | NMI Handler |
| `0x0801000C` | HardFault Handler |

Assume the first two entries contain:

```text
0x08010000 : 0x20020000
0x08010004 : 0x08010501
```

The bootloader needs to:

1. Validate the application vector table.
2. Stop unnecessary peripherals.
3. Disable and clear relevant interrupts.
4. Stop SysTick.
5. Configure the application vector table address.
6. Load the application's stack pointer.
7. Branch to the application's reset handler.

##### Simplified Cortex-M example

```c
#define APP_BASE  0x08010000U

void Jump_To_Application(void)
{
    uint32_t app_msp;
    uint32_t app_reset;

    app_msp   = *(volatile uint32_t *)APP_BASE;
    app_reset = *(volatile uint32_t *)(APP_BASE + 4U);

    if (!Validate_Application())
        return;

    __disable_irq();

    SysTick->CTRL = 0;
    SysTick->LOAD = 0;
    SysTick->VAL  = 0;

    DeInit_Peripherals();
    Clear_Pending_Interrupts();

    SCB->VTOR = APP_BASE;

    __DSB();
    __ISB();

    Jump_With_New_Stack(app_msp, app_reset);
}
```

The final stack switch and branch can be implemented using an assembly trampoline.

```asm
Jump_With_New_Stack:
    MSR MSP, R0
    BX  R1
```

Here, assuming the standard ARM calling convention:

- `R0` contains the application's initial stack pointer.
- `R1` contains the application's reset handler address.
- `MSR MSP, R0` loads the new stack pointer.
- `BX R1` transfers execution to the application.

The application startup code must establish the expected processor and interrupt state.

This example assumes a compatible Cortex-M processor with VTOR, execution in privileged Thread mode using MSP, and a correctly validated application image.

##### Execution Flow

<img src="/static/ecu-boot-jump.svg" style="width:100%;max-width:480px;height:auto" alt="Bootloader sets VTOR and MSP and branches to the application reset handler before main">

---

#### 11. What Happens if Power Fails During Firmware Flashing?

Suppose a firmware update is 50% complete and the vehicle battery becomes disconnected.

The application firmware may be incomplete and cannot safely execute.

Two common recovery approaches are used.

##### A. Single-Bank Bootloader

<img src="/static/ecu-boot-single.svg" style="width:100%;max-width:480px;height:auto" alt="After power returns the protected bootloader detects the incomplete application and enters recovery">

The bootloader remains intact and detects that the application is invalid.

It enters recovery mode and waits for another firmware update.

##### B. Dual-Bank / A-B Firmware Update

Two application slots are maintained.

| Memory Region | Contents |
|---|---|
| Bootloader | Protected bootloader |
| Slot A | Currently running firmware |
| Slot B | New firmware |
| Metadata | Active slot and update status |

<img src="/static/ecu-boot-dual.svg" style="width:100%;max-width:480px;height:auto" alt="Slot B must pass verification and a trial boot or the bootloader rolls back to slot A">

The existing application remains available until the new firmware has been successfully downloaded and verified.

If the new application fails its startup health checks, the bootloader can revert to the previous valid firmware.

[MCUboot](https://docs.mcuboot.com/design) implements comparable image confirmation and revert mechanisms.

##### Single-Bank vs Dual-Bank

| Feature | Single-Bank | Dual-Bank / A-B |
|---|---|---|
| Flash requirement | Lower | Higher |
| Implementation complexity | Lower | Higher |
| Previous firmware retained | Generally no | Yes |
| Rollback support | Limited | Supported by design |
| Power failure recovery | Reprogramming may be required | Previous image can remain available |
| OTA suitability | Limited | Better |

---

#### 12. Difference Between Primary and Secondary Bootloader

| Feature | Primary Bootloader (PBL) | Secondary Bootloader (SBL) |
|---|---|---|
| Execution | Earlier boot stage | After primary bootloader |
| Location | ROM or protected flash | Flash or RAM |
| Hardware initialization | Minimal | More extensive |
| Firmware verification | May verify SBL | May verify application |
| Communication | Limited or platform-specific | CAN, Ethernet, UDS |
| Firmware update | Basic or platform-specific | Full programming functionality |

The exact terminology varies between semiconductor vendors and automotive manufacturers.

---

#### 13. Important Bootloader Design Considerations

- Protect bootloader flash sectors.
- Validate firmware authenticity and integrity.
- Implement anti-rollback protection.
- Handle unexpected power failures.
- Manage watchdog servicing during flash operations.
- Handle ISO-TP and UDS timeouts.
- Validate memory addresses and image sizes.
- Handle repeated and missing firmware blocks.
- Maintain recoverable update metadata.
- Verify battery voltage before programming.
- Handle flash alignment and sector boundaries.

---

#### Short Interview Answer

An automotive ECU bootloader is firmware that executes after reset, initializes essential hardware, validates application firmware and supports ECU reprogramming.

Firmware flashing over CAN uses UDS diagnostic services and ISO-TP for transferring large firmware images.

The typical flashing sequence is:

| Step | UDS Service |
|---|---|
| Enter programming session | `0x10` |
| Obtain authorization | `0x27` / `0x29` |
| Erase flash memory | `0x31` |
| Request download | `0x34` |
| Transfer firmware | `0x36` |
| Complete transfer | `0x37` |
| Verify firmware | `0x31` |
| Reset ECU | `0x11` |

After successful verification, the bootloader transfers execution to the new application by configuring the vector table, loading the application stack pointer and branching to its reset handler on a Cortex-M system.

If programming fails, the bootloader enters recovery mode or rolls back to a previously valid firmware image.

### What is ISO 26262 Functional Safety? Explain ASIL A, B, C and D with practical examples. {M}

**ISO 26262** is an international functional safety standard for electrical and electronic (E/E) systems used in road vehicles.

Its primary objective is to prevent **unreasonable risks caused by malfunctioning automotive electrical and electronic systems** throughout their lifecycle.

It covers hardware, software, system design, development, testing, production, operation and maintenance.

#### 1. What is Functional Safety?

Functional safety ensures that a system responds appropriately to faults and failures to prevent hazardous situations.

Consider an electronic braking system.

Suppose the vehicle is moving at 100 km/h and the brake ECU experiences a software failure.

Without appropriate safety mechanisms, the vehicle may lose braking functionality, potentially resulting in an accident.

With functional safety mechanisms, the system may detect the failure, activate a backup braking mechanism and notify the driver.

<img src="/static/iso26262-brake.svg" style="width:100%;max-width:480px;height:auto" alt="Brake ECU failure with and without a backup mechanism">

Functional safety addresses both:

- **Systematic failures:** Software bugs, incorrect requirements, design errors and implementation defects.
- **Random hardware failures:** Memory bit flips, processor faults, transistor failures and sensor hardware failures.

---

#### 2. What is ASIL?

**ASIL (Automotive Safety Integrity Level)** is a risk classification system defined by ISO 26262.

It determines the level of engineering rigor and safety measures required to address a hazardous event.

ISO 26262 defines four Automotive Safety Integrity Levels.

| ASIL Level | Safety Rigor | Illustrative Automotive Examples |
|---|---|---|
| QM | Normal quality management | Entertainment system, decorative lighting |
| ASIL A | Lowest ASIL | Rear lighting, certain body control functions |
| ASIL B | Moderate | Power window anti-pinch, instrument cluster |
| ASIL C | High | Electronic stability control, certain suspension functions |
| ASIL D | Highest | Brake-by-wire, steer-by-wire, unintended airbag deployment prevention |

<img src="/static/iso26262-levels.svg" style="width:100%;max-width:480px;height:auto" alt="Increasing engineering rigor from quality management through ASIL A to ASIL D">

**Important interview point:** An ASIL is assigned to a hazardous event and its corresponding [safety goal](https://poetaster.de/misc/118.pdf#page=2). An entire ECU or component does not automatically have a fixed ASIL.

The same ECU can implement safety requirements with multiple ASIL levels.

---

#### 3. How is ASIL Determined?

ASIL is determined through **HARA (Hazard Analysis and Risk Assessment)**.

HARA evaluates three parameters:

- **Severity (S)** — How serious could the injuries be?
- **Exposure (E)** — How frequently does the relevant operating situation occur?
- **Controllability (C)** — How easily can the people involved avoid harm?

<img src="/static/iso26262-hara.svg" style="width:100%;max-width:480px;height:auto" alt="Severity, exposure and controllability determine the classification used for safety goals">

##### A. Severity (S)

Severity represents the extent of potential injuries to people.

| Level | Description | Example |
|---|---|---|
| S0 | No injuries | Entertainment system stops working |
| S1 | Light or moderate injuries | Minor hand injury |
| S2 | Severe injuries or life-threatening injuries with probable survival | Serious collision injuries |
| S3 | Life-threatening injuries with uncertain survival or fatal injuries | High-speed fatal collision |

##### B. Exposure (E)

Exposure represents the probability of being in an operational situation where the malfunction could lead to harm.

| Level | Description |
|---|---|
| E0 | Incredibly unlikely |
| E1 | Very low probability |
| E2 | Low probability |
| E3 | Medium probability |
| E4 | High probability |

For example:

- Driving on a normal road may have high exposure.
- Driving under an unusual combination of extreme weather and road conditions may have low exposure.

**Exposure represents the frequency of the operating situation, not the probability of a hardware or software failure.**

##### C. Controllability (C)

Controllability represents the ability of the driver or other people involved to avoid harm after a malfunction occurs.

| Level | Description |
|---|---|
| C0 | Generally controllable |
| C1 | Simply controllable |
| C2 | Normally controllable |
| C3 | Difficult to control or uncontrollable |

For example:

- A malfunctioning window switch may be easily manageable.
- Complete loss of steering at highway speed may be extremely difficult to control.

---

#### 4. ASIL Determination Matrix

The following matrix shows how Severity, Exposure and Controllability determine the ASIL according to [ISO 26262-3](https://poetaster.de/misc/118.pdf#page=2).

| Severity | Exposure | C1 | C2 | C3 |
|---|---|---|---|---|
| S1 | E1 | QM | QM | QM |
| S1 | E2 | QM | QM | QM |
| S1 | E3 | QM | QM | A |
| S1 | E4 | QM | A | B |
| S2 | E1 | QM | QM | QM |
| S2 | E2 | QM | QM | A |
| S2 | E3 | QM | A | B |
| S2 | E4 | A | B | C |
| S3 | E1 | QM | QM | A* |
| S3 | E2 | QM | A | B |
| S3 | E3 | A | B | C |
| S3 | E4 | B | C | **D** |

\* Special low-exposure considerations apply under the standard.

A classification of S0, E0 or C0 does not require an ASIL assignment.

**ASIL is determined using a lookup matrix, not by mathematically multiplying S × E × C.**

---

#### 5. ASIL A — Practical Example

##### Rear Lighting Failure

Suppose a vehicle's rear lighting control ECU fails to activate a rear lamp.

The vehicle may become less visible to other road users.

Assume the following risk assessment.

| Parameter | Classification | Reason |
|---|---|---|
| Severity | S1 | Potential minor or moderate injuries |
| Exposure | E4 | Frequently encountered driving situation |
| Controllability | C2 | Normally manageable by road users |
| **Result** | **ASIL A** | S1 + E4 + C2 |

##### Possible Safety Mechanisms

- Bulb failure detection.
- Current monitoring.
- Open-circuit detection.
- Driver warning indication.
- Watchdog timer.
- Diagnostic fault logging.

<img src="/static/iso26262-lamp.svg" style="width:100%;max-width:480px;height:auto" alt="Rear lighting current monitoring triggers a driver warning when a fault is detected">

ASIL A requires the lowest level of safety rigor among the four ASIL classifications.

---

#### 6. ASIL B — Practical Example

##### Power Window Anti-Pinch System

Suppose a passenger's hand is trapped while an electric window is closing.

The anti-pinch mechanism fails to detect the obstruction, and the motor continues operating.

This could result in injury.

| Parameter | Classification | Reason |
|---|---|---|
| Severity | S2 | Potential serious injury |
| Exposure | E3 | Occasional relevant operating situation |
| Controllability | C3 | Trapped passenger may be unable to react |
| **Result** | **ASIL B** | S2 + E3 + C3 |

##### Possible Safety Mechanisms

- Motor current monitoring.
- Motor speed monitoring.
- Obstruction detection.
- Automatic motor reversal.
- Sensor plausibility checks.
- Independent motor shutdown mechanism.

<img src="/static/iso26262-window.svg" style="width:100%;max-width:480px;height:auto" alt="Window controller stops and reverses the motor when it detects an obstruction">

##### Simplified Embedded C Example

```c
void Window_Control(void)
{
    uint32_t current = Read_Motor_Current();

    if (Window_Is_Closing())
    {
        if (current > OBSTRUCTION_THRESHOLD)
        {
            Stop_Window_Motor();
            Reverse_Window_Motor();
            Report_Fault();
        }
    }
}
```

This illustrates the basic protection logic. A production implementation also requires validated thresholds, timing constraints, sensor diagnostics and appropriate independent safety mechanisms.

---

#### 7. ASIL C — Practical Example

##### Electronic Stability Control (ESC) Failure

Electronic Stability Control helps maintain vehicle stability during cornering, sudden steering maneuvers and slippery road conditions.

Suppose the ESC system incorrectly applies braking force to one wheel while driving through a difficult curve.

The vehicle may lose stability.

| Parameter | Classification | Reason |
|---|---|---|
| Severity | S3 | Potential fatal accident |
| Exposure | E3 | Relevant driving conditions occur periodically |
| Controllability | C3 | Driver may have difficulty recovering |
| **Result** | **ASIL C** | S3 + E3 + C3 |

##### Possible Safety Mechanisms

- Redundant sensor measurements.
- Wheel speed sensor plausibility checks.
- Steering angle monitoring.
- Yaw rate monitoring.
- Independent watchdog.
- Memory ECC.
- Actuator command monitoring.
- Controlled degradation.

<img src="/static/iso26262-esc.svg" style="width:100%;max-width:480px;height:auto" alt="The ESC safety monitor checks the brake command and suppresses invalid commands">

---

#### 8. ASIL D — Practical Example

##### Brake-by-Wire System Failure

Consider a vehicle traveling at 100 km/h.

The driver presses the brake pedal, but a malfunction in the electronic braking system prevents the required braking force from being generated.

This could result in a fatal accident.

| Parameter | Classification | Reason |
|---|---|---|
| Severity | S3 | Life-threatening or fatal injuries |
| Exposure | E4 | Vehicle operation requiring braking is frequent |
| Controllability | C3 | Driver may be unable to avoid a collision |
| **Result** | **ASIL D** | S3 + E4 + C3 |

ASIL D is the highest Automotive Safety Integrity Level.

##### Possible Safety Mechanisms

- Redundant brake pedal sensors.
- Redundant processing channels.
- Dual-core lockstep processors.
- Independent power supplies.
- External watchdog.
- Flash and RAM ECC.
- Hardware self-tests.
- Independent safety monitoring.
- Backup braking mechanism.
- Fail-operational architecture where required.

##### Example Architecture

<img src="/static/iso26262-redundancy.svg" style="width:100%;max-width:480px;height:auto" alt="Independent pedal sensor and brake controller paths with a shared safety monitor">

If the primary controller fails, the backup path can maintain the required braking functionality according to the safety concept.

**Note:** All the ASIL examples above use illustrative HARA assumptions. Actual classifications require a vehicle-specific hazard analysis.

---

#### 9. How Can the Same System Have Different ASIL Levels?

Consider a steering control malfunction under different driving conditions.

| Driving Scenario | Severity | Exposure | Controllability | Result |
|---|---|---|---|---|
| Low-speed controlled maneuver with limited injury potential | S1 | E3 | C2 | QM |
| Low-speed maneuver with increased injury potential | S2 | E3 | C2 | ASIL A |
| Serious steering malfunction in less frequent conditions | S3 | E2 | C3 | ASIL B |
| Steering malfunction during demanding driving | S3 | E3 | C3 | ASIL C |
| Uncontrollable steering malfunction during frequent high-risk operation | S3 | E4 | C3 | ASIL D |

These are hypothetical classifications demonstrating how the matrix works.

If several hazardous events contribute to the same safety goal, the highest applicable ASIL is assigned to the combined safety goal.

---

#### 10. Common Functional Safety Mechanisms in Embedded Systems

| Safety Mechanism | Purpose |
|---|---|
| Watchdog Timer | Detect software hangs and execution failures |
| Dual-Core Lockstep | Detect processor execution discrepancies |
| ECC Memory | Detect and correct certain memory errors |
| CRC | Detect accidental data corruption |
| MPU | Prevent unauthorized memory accesses between software regions |
| Redundant Sensors | Detect inconsistent sensor measurements |
| Voltage Monitoring | Detect overvoltage and undervoltage |
| Clock Monitoring | Detect clock failures |
| BIST | Perform built-in hardware self-tests |
| Stack Monitoring | Detect stack overflow |
| Program Flow Monitoring | Detect incorrect execution sequences |
| End-to-End Protection | Detect communication errors |
| Alive Counter | Detect missing or repeated messages |
| Fault Injection | Verify the effectiveness of safety mechanisms |

##### A. Dual-Core Lockstep

Two processor cores execute the same instructions with the same inputs, sometimes with a small time offset.

A hardware comparator checks their outputs.

<img src="/static/iso26262-lockstep.svg" style="width:100%;max-width:480px;height:auto" alt="Hardware compares both CPU outputs and triggers a safety response on a mismatch">

Lockstep helps detect random processor hardware faults. It cannot reliably detect identical software bugs executing on both cores.

##### B. Error Correction Code (ECC)

ECC protects memories against certain bit errors.

For example, SECDED ECC provides:

- Single-bit error correction.
- Double-bit error detection.

If a correctable memory error occurs, hardware can correct the data and report the event to the safety monitoring system.

##### C. Watchdog Timer

A watchdog detects certain software execution failures.

```c
while (1)
{
    Read_Sensors();
    Execute_Control_Algorithm();
    Update_Actuators();

    if (All_Safety_Checks_Passed())
    {
        Watchdog_Refresh();
    }
}
```

If software hangs and fails to refresh the watchdog within the configured time, the watchdog triggers the configured safety response.

---

#### 11. Important ISO 26262 Hardware Safety Metrics

ISO 26262 defines quantitative hardware safety targets for relevant safety goals.

| Metric | ASIL B | ASIL C | ASIL D |
|---|---:|---:|---:|
| SPFM | ≥ 90% | ≥ 97% | ≥ 99% |
| LFM | ≥ 60% | ≥ 80% | ≥ 90% |
| PMHF | < 100 FIT | < 100 FIT | < 10 FIT |

##### A. SPFM — Single Point Fault Metric

Measures the effectiveness of the hardware architecture in preventing single-point and residual faults from violating safety goals.

##### B. LFM — Latent Fault Metric

Measures the effectiveness of detecting or controlling latent multiple-point faults.

For example, a backup braking controller may have already failed without the system detecting it. When the primary controller subsequently fails, the backup is unavailable.

##### C. PMHF — Probabilistic Metric for Random Hardware Failures

Estimates the probability per hour of safety goal violations caused by random hardware failures.

##### What is FIT?

**FIT means Failures In Time.**

1 FIT = 10<sup>−9</sup> failures/hour

Therefore:

10 FIT = 10<sup>−8</sup> failures/hour

These metrics concern random hardware failures. They do not represent permitted software bug rates.

---

#### 12. What is FTTI (Fault Tolerant Time Interval)?

FTTI is the minimum time between the occurrence of a fault and the possible occurrence of a hazardous event if no safety mechanism intervenes.

##### Example

Suppose a steering system fault can lead to a hazardous situation within 100 ms.

| Operation | Time |
|---|---:|
| Fault detection | 20 ms |
| Fault confirmation | 10 ms |
| Safety reaction | 30 ms |
| Total fault handling time | 60 ms |
| Available FTTI | 100 ms |
| Remaining margin | 40 ms |

The safety mechanism must complete its required reaction within the available FTTI.

<img src="/static/iso26262-ftti.svg" style="width:100%;max-width:480px;height:auto" alt="Fault handling completes in 60 ms with a 40 ms margin before a potential hazard">

---

#### 13. ISO 26262 Software Development Lifecycle

ISO 26262 commonly follows a V-model development approach.

<img src="/static/iso26262-lifecycle.svg" style="width:100%;max-width:526px;height:auto" alt="Requirements and architecture link to integration tests and safety validation, with implementation and unit testing at the bottom">

##### Responsibilities of an Embedded Software Engineer

- Follow MISRA C or appropriate coding guidelines.
- Implement software safety requirements.
- Perform static code analysis.
- Maintain requirements traceability.
- Perform unit and integration testing.
- Analyze stack and memory usage.
- Implement runtime safety monitoring.
- Perform fault injection testing.
- Analyze code coverage.
- Participate in safety reviews.

##### Software Structural Coverage Recommendations

| Coverage Method | ASIL A | ASIL B | ASIL C | ASIL D |
|---|---|---|---|---|
| Statement Coverage | ++ | ++ | + | + |
| Branch Coverage | + | ++ | ++ | ++ |
| MC/DC | + | + | + | ++ |

- `++` Highly recommended.
- `+` Recommended.

MC/DC stands for **Modified Condition/Decision Coverage**.

It verifies that each individual condition can independently affect the outcome of a decision.

---

#### 14. Difference Between Fail-Safe and Fail-Operational

| Feature | Fail-Safe | Fail-Operational |
|---|---|---|
| Objective | Transition to a safe state | Maintain required functionality after a fault |
| Operation after failure | May stop or degrade | Continues required operation |
| Redundancy | Depends on safety concept | Frequently required |
| Example | Disable malfunctioning seat heater | Maintain steering through a backup controller |

##### Fail-Safe Example

If a seat heater temperature sensor fails, the system switches off the heater to prevent overheating.

##### Fail-Operational Example

If the primary steer-by-wire controller fails while the vehicle is moving, a backup controller maintains steering functionality until the vehicle can safely stop.

---

#### 15. Important ISO 26262 Terminologies

| Term | Full Form | Purpose |
|---|---|---|
| ASIL | Automotive Safety Integrity Level | Classify required safety integrity |
| HARA | Hazard Analysis and Risk Assessment | Identify and classify hazardous events |
| SG | Safety Goal | Top-level safety requirement |
| FSC | Functional Safety Concept | Define functional safety measures |
| TSC | Technical Safety Concept | Define technical implementation |
| FMEA | Failure Mode and Effects Analysis | Analyze failure modes and their effects |
| FTA | Fault Tree Analysis | Analyze causes of hazardous events |
| FMEDA | Failure Modes, Effects and Diagnostic Analysis | Evaluate hardware failure rates and diagnostic coverage |
| FTTI | Fault Tolerant Time Interval | Define available fault reaction time |
| SPFM | Single Point Fault Metric | Evaluate single-point fault protection |
| LFM | Latent Fault Metric | Evaluate latent fault protection |
| PMHF | Probabilistic Metric for Random Hardware Failures | Evaluate random hardware failure risk |
| SEooC | Safety Element out of Context | Develop reusable safety elements under defined assumptions |
| DFA | Dependent Failure Analysis | Identify failures affecting multiple safety elements |

---

#### Short Interview Answer

ISO 26262 is an international functional safety standard for automotive electrical and electronic systems. It aims to prevent unreasonable risks caused by system malfunctions.

ASIL defines the required level of safety integrity and is determined through HARA using three parameters:

- **Severity:** How serious the injury could be.
- **Exposure:** How frequently the operating situation occurs.
- **Controllability:** How easily harm can be avoided.

| Level | Example |
|---|---|
| QM | Entertainment system |
| ASIL A | Rear lighting failure |
| ASIL B | Power window anti-pinch failure |
| ASIL C | Electronic stability control failure |
| ASIL D | Brake-by-wire failure |

ASIL D requires the highest engineering rigor. Common safety mechanisms include watchdog timers, redundant sensors, lockstep processors, ECC memory, fault monitoring and controlled recovery.

The actual ASIL classification depends on the hazardous event and vehicle operating conditions.

### What are CAN Error States? Explain Error Active, Error Passive, Bus-Off and Recovery Mechanisms. {M}

CAN (Controller Area Network) uses an automatic error detection and fault confinement mechanism to prevent a faulty node from continuously disturbing communication between other nodes on the CAN bus.

Every CAN controller maintains two error counters and operates in one of three error states:

- **Error Active**
- **Error Passive**
- **Bus-Off**

These states are determined by the values of the transmit and receive error counters.

---

#### 1. Why Does CAN Require Error States?

Consider a vehicle with four ECUs communicating over a CAN bus.

<img src="/static/can-error-fault.svg" style="width:100%;max-width:480px;height:auto" alt="Dashboard ECU errors disturb the CAN bus shared by three other ECUs">

Suppose the Dashboard ECU starts generating communication errors because of:

- Incorrect CAN bit timing.
- Faulty CAN transceiver.
- Electrical interference.
- Damaged wiring.
- Clock instability.
- Incorrect termination resistance.

If the faulty ECU continuously transmits error frames, it can disturb communication between healthy ECUs.

CAN handles this situation through **Fault Confinement**, which progressively restricts the faulty node's participation in bus communication.

---

#### 2. CAN Error Counters

Every CAN controller maintains two error counters.

| Counter | Full Form | Responsibility |
|---|---|---|
| TEC | Transmit Error Counter | Tracks transmission-related errors |
| REC | Receive Error Counter | Tracks reception-related errors |

##### How Error Counters Change

| Event | TEC | REC |
|---|---:|---:|
| Normal successful transmission | −1 | Unchanged |
| Normal successful reception | Unchanged | −1* |
| Typical transmission error | +8 | Unchanged |
| Typical reception error | Unchanged | +1 |
| Arbitration lost | Unchanged | Unchanged |

\* When REC is above 127, a successful reception sets it to a value between 119 and 127. Counters cannot decrease below zero.

These are simplified counter rules. The [CAN specification](https://www.circuitstate.com/wp-content/uploads/2023/01/CAN-Bus-Specifications-2.0-Bosch.pdf#page=64) defines additional exceptions for ACK errors, error flags and other special conditions.

##### Why Does TEC Increase Faster Than REC?

A faulty transmitter can repeatedly disturb communication for every other node on the bus.

Increasing TEC more aggressively helps isolate a malfunctioning transmitter faster while allowing healthy receivers to continue communicating.

---

#### 3. CAN Error State Transition Diagram

<img src="/static/can-error-states.svg" style="width:100%;max-width:480px;height:auto" alt="At 128 either counter triggers Error Passive. Only TEC reaching 256 triggers Bus-Off. Recovery resets both counters.">

##### Comparison of CAN Error States

| Feature | Error Active | Error Passive | Bus-Off |
|---|---|---|---|
| TEC | 0–127 | 128–255 or REC ≥ 128 | ≥ 256 |
| REC | 0–127 | ≥ 128 or TEC ≥ 128 | Any |
| Normal transmission | Yes | Yes, with restrictions | No |
| Normal reception | Yes | Yes | No normal participation |
| Send ACK | Yes | Yes | No |
| Error flag | Active | Passive | None |
| Error flag bits | 6 dominant bits | 6 recessive bits | None |
| Additional transmission delay | No | 8 bit times after own transmission | Not applicable |
| Recovery | Normal operation | Successful communication | Bus-Off recovery procedure |

---

#### 4. Error Active State

Error Active is the normal operating state of a CAN controller.

A node remains Error Active when:

```c
TEC < 128 && REC < 128
```

In this state, the CAN controller can:

- Transmit messages.
- Receive messages.
- Acknowledge valid messages.
- Participate in arbitration.
- Transmit Active Error Flags.
- Automatically retransmit failed messages when enabled.

##### What Happens When an Error Is Detected?

Suppose an Engine ECU transmits a CAN message and the ABS ECU detects a bit error.

The ABS ECU generates an Active Error Flag.

An Active Error Flag consists of **six consecutive dominant bits**.

```text
Active Error Flag

0 0 0 0 0 0
```

Recall that in CAN:

- Dominant bit = Logic 0
- Recessive bit = Logic 1

Six consecutive dominant bits violate the normal bit-stuffing rule in the stuffed portion of a CAN frame.

Other nodes detect the error and discard the corrupted message.

<img src="/static/can-error-active.svg" style="width:100%;max-width:660px;height:auto" alt="ABS ECU detects an error and reports it. Engine ECU retransmits after the dashboard discards the frame.">

##### Example

Initially:

```c
TEC = 0;
REC = 0;
```

Suppose a transmitter experiences five ordinary transmission errors without successful transmissions.

```c
TEC = 5 * 8;
TEC = 40;
```

Since TEC is below 128, the node remains Error Active.

---

#### 5. Error Passive State

A node enters the Error Passive state when either TEC or REC reaches 128, provided TEC has not reached the Bus-Off threshold.

```c
(TEC >= 128 || REC >= 128) && TEC < 256
```

An Error Passive node can still:

- Transmit CAN messages.
- Receive CAN messages.
- Acknowledge valid messages.
- Participate in arbitration.
- Detect communication errors.

However, it can only transmit a **Passive Error Flag** when reporting an error.

##### Passive Error Flag

A Passive Error Flag consists of six consecutive recessive bits.

```text
Passive Error Flag

1 1 1 1 1 1
```

Since dominant bits override recessive bits on a CAN bus, an Error Passive receiver cannot independently corrupt another node's valid transmission by sending its Passive Error Flag.

##### Active vs Passive Error Flag

| Feature | Active Error Flag | Passive Error Flag |
|---|---|---|
| Bit sequence | `000000` | `111111` |
| Electrical state | Dominant | Recessive |
| Can override recessive bus bits | Yes | No |
| Can independently disturb another valid transmission | Yes | No |
| Generated by | Error Active node | Error Passive node |

##### Suspend Transmission

An Error Passive node that transmitted the previous message must wait an additional **8 recessive bit times** after the normal intermission before initiating another transmission. [CAN specification](https://www.circuitstate.com/wp-content/uploads/2023/01/CAN-Bus-Specifications-2.0-Bosch.pdf)

<img src="/static/can-error-suspend.svg" style="width:100%;max-width:480px;height:auto" alt="Three intermission bits and eight suspension bits before the next transmission">

This gives other nodes an opportunity to access the bus.

##### Example

Suppose:

```c
TEC = 120;
REC = 0;
```

Another typical transmission error occurs.

```c
TEC = TEC + 8;
TEC = 128;
```

The node enters Error Passive.

##### Error Passive Recovery

Suppose the communication problem is resolved.

```c
TEC = 128;
REC = 20;
```

After one successful transmission:

```c
TEC = 127;
REC = 20;
```

Both counters are below 128, so the node returns to Error Active.

---

#### 6. Bus-Off State

Bus-Off is the most restrictive CAN error state.

A CAN controller enters Bus-Off when its Transmit Error Counter reaches 256.

```c
TEC >= 256
```

In the Bus-Off state, the controller cannot:

- Transmit CAN data frames.
- Transmit error flags.
- Acknowledge messages.
- Participate in arbitration.
- Influence normal bus communication through protocol transmissions.

The controller can still monitor bus conditions required for recovery.

##### Bus-Off Example

<img src="/static/can-error-isolated.svg" style="width:100%;max-width:480px;height:auto" alt="The Bus-Off dashboard is isolated while the other ECUs communicate">

Healthy ECUs can continue communicating while the faulty node is logically isolated, provided the physical bus remains operational.

Bus-Off cannot resolve physical faults such as a transceiver permanently holding the bus dominant.

##### Can REC Cause Bus-Off?

**No. Only TEC can cause a node to enter Bus-Off.**

For example:

| TEC | REC | CAN State |
|---:|---:|---|
| 20 | 30 | Error Active |
| 100 | 130 | Error Passive |
| 150 | 50 | Error Passive |
| 10 | 200 | Error Passive |
| 255 | 100 | Error Passive |
| 256 | 10 | Bus-Off |

---

#### 7. Practical Example — Error Active to Bus-Off

Suppose a CAN controller continuously experiences transmission errors that increment TEC by 8.

Assume there are no successful transmissions and no special error-counter exceptions.

| Transmission Errors | TEC | State |
|---:|---:|---|
| 0 | 0 | Error Active |
| 1 | 8 | Error Active |
| 5 | 40 | Error Active |
| 10 | 80 | Error Active |
| 12 | 96 | Error Active — Warning threshold |
| 15 | 120 | Error Active |
| 16 | 128 | Error Passive |
| 20 | 160 | Error Passive |
| 25 | 200 | Error Passive |
| 30 | 240 | Error Passive |
| 31 | 248 | Error Passive |
| 32 | 256 | Bus-Off |

##### Calculation

Number of qualifying transmission errors required to enter Error Passive:

128 / 8 = 16

Number required to enter Bus-Off:

256 / 8 = 32

<img src="/static/can-error-progression.svg" style="width:100%;max-width:480px;height:auto" alt="With TEC increasing by eight per error, the node reaches Error Passive at error 16 and Bus-Off at error 32">

The error warning indication is commonly generated when either error counter reaches 96. It is an early warning indication, not a fourth CAN fault confinement state.

---

#### 8. What Are the Different Types of CAN Errors?

CAN defines five main error detection mechanisms.

| Error Type | Description |
|---|---|
| Bit Error | Transmitted bit differs from monitored bus bit, outside permitted exceptions |
| Stuff Error | Bit-stuffing rule is violated |
| CRC Error | Calculated CRC differs from received CRC |
| Form Error | Fixed-format field contains an invalid bit |
| ACK Error | Transmitter does not receive acknowledgement |

##### A. Bit Error

A transmitting node continuously monitors the CAN bus.

Suppose it transmits a dominant bit but reads a recessive bit.

```text
Transmitted bit : 0
Received bit    : 1
```

The controller detects a bit error.

Certain exceptions exist during arbitration, acknowledgement and passive error signaling.

##### B. Stuff Error

CAN uses bit stuffing to maintain synchronization.

After five consecutive identical bits in a dynamically stuffed frame region, the transmitter inserts a complementary bit.

```text
Original data : 00000000

Stuffed data  : 000001000
```

If the receiver detects six consecutive identical bits in such a region, it reports a stuff error.

##### C. CRC Error

The transmitter calculates a CRC and includes it in the CAN frame.

The receiver independently calculates the CRC and compares the result.

If they differ, a CRC error is detected.

##### D. Form Error

Certain CAN frame fields have predefined bit values.

Examples include:

- CRC delimiter.
- ACK delimiter.
- End of Frame (EOF).

An unexpected dominant bit in these fixed recessive fields can cause a form error, subject to protocol exceptions.

##### E. ACK Error

The transmitter sends a recessive bit during the ACK slot.

A receiver that successfully validates the message drives the ACK slot dominant.

<img src="/static/can-error-ack.svg" style="width:100%;max-width:480px;height:auto" alt="The receiver validates the frame and drives a dominant ACK bit">

If no receiver acknowledges the message, the transmitter detects an ACK error.

---

#### 9. Can a Single CAN Node Enter Bus-Off Because No Other Node Is Connected?

This is a frequently asked CAN interview question.

**A normal CAN node transmitting alone will generally enter Error Passive but will not enter Bus-Off solely because of missing acknowledgements.**

Suppose only one CAN node is connected to a correctly terminated bus.

<img src="/static/can-error-single.svg" style="width:100%;max-width:480px;height:auto" alt="A lone transmitter reaches Error Passive and repeated missing acknowledgements alone stop increasing TEC">

Initially, ACK errors increase TEC.

After the node becomes Error Passive, a special CAN error-counter exception applies.

If an Error Passive transmitter detects an ACK error and does not detect a dominant bit while sending its Passive Error Flag, TEC does not increase for that error.

Therefore, missing ACKs alone do not normally cause Bus-Off.

Other transmission errors can still cause the node to enter Bus-Off.

---

#### 10. How Does CAN Bus-Off Recovery Work?

According to the Classical CAN fault confinement rules, a Bus-Off node is permitted to return to Error Active after monitoring:

**128 occurrences of 11 consecutive recessive bits.**

After successful recovery:

```c
TEC = 0;
REC = 0;
```

The controller returns to Error Active.

##### Why 11 Recessive Bits?

A normally completed CAN frame includes the following recessive bits at its end.

| Field | Recessive Bits |
|---|---:|
| ACK Delimiter | 1 |
| End of Frame | 7 |
| Intermission | 3 |
| Total | **11** |

These bits provide an opportunity for the controller to recognize a completed frame and bus idle condition.

##### Recovery Calculation

Total required recessive bit times:

128 × 11 = 1408

For a CAN bus operating at 500 Kbps:

Bit Time = 1 / 500000 = 2 µs

Recovery Time = 1408 × 2 µs

**Recovery Time = 2.816 ms**

##### Theoretical Minimum Recovery Time

| CAN Bit Rate | Bit Time | Minimum Protocol Recovery Time |
|---|---:|---:|
| 125 Kbps | 8 µs | 11.264 ms |
| 250 Kbps | 4 µs | 5.632 ms |
| 500 Kbps | 2 µs | 2.816 ms |
| 1 Mbps | 1 µs | 1.408 ms |

These are theoretical minimum values for 128 occurrences under continuously recessive bus conditions.

Actual recovery time depends on bus traffic, software delays and controller implementation. For example, [Bosch M_CAN](https://www.bosch-semiconductors.com/media/ip_modules/pdf_2/m_can/m_can_an004_v1-0_busoff_recovery_handling.pdf#page=7) documents a recovery sequence involving 129 bus-idle occurrences.

**Important:** The 128 groups do not need to form one uninterrupted sequence of 1,408 recessive bits. Other bus traffic may occur between qualifying groups.

---

#### 11. Automatic vs Manual Bus-Off Recovery

##### A. Automatic Bus-Off Recovery

Some CAN controllers support automatic recovery.

The hardware detects Bus-Off, monitors the bus and automatically resumes communication after completing the recovery procedure.

<img src="/static/can-error-auto.svg" style="width:100%;max-width:480px;height:auto" alt="The controller monitors the bus until recovery conditions are met, resets the counters and resumes communication">

For example, STM32 bxCAN supports Automatic Bus-Off Management (ABOM).

```c
hcan.Init.AutoBusOff = ENABLE;
```

##### B. Manual Bus-Off Recovery

In manual recovery, software controls when the CAN controller is allowed to start recovery.

Typical steps include:

1. Detect the Bus-Off interrupt.
2. Stop normal CAN transmission.
3. Record diagnostic information.
4. Wait for the configured recovery delay.
5. Request controller recovery.
6. Allow hardware to complete protocol synchronization.
7. Confirm successful recovery.
8. Resume communication.

##### Comparison

| Feature | Automatic Recovery | Manual Recovery |
|---|---|---|
| Controlled by | CAN hardware | Software and CAN hardware |
| Software intervention | Minimal | Required |
| Recovery timing | Hardware dependent | Application configurable |
| Diagnostic control | Limited | Greater |
| Retry management | Hardware dependent | Configurable |
| Typical use | Simple embedded systems | Systems requiring managed recovery |

---

#### 12. Embedded C Example — CAN Error State Detection

```c
#include <stdint.h>

typedef enum
{
    CAN_ERROR_ACTIVE,
    CAN_ERROR_PASSIVE,
    CAN_BUS_OFF
} CAN_ErrorState;

CAN_ErrorState Get_CAN_ErrorState(uint16_t tec,
                                  uint16_t rec)
{
    if (tec >= 256U)
    {
        return CAN_BUS_OFF;
    }
    else if ((tec >= 128U) || (rec >= 128U))
    {
        return CAN_ERROR_PASSIVE;
    }
    else
    {
        return CAN_ERROR_ACTIVE;
    }
}
```

##### Example Usage

```c
CAN_ErrorState state;

state = Get_CAN_ErrorState(150, 20);

switch (state)
{
    case CAN_ERROR_ACTIVE:
        printf("CAN Error Active\n");
        break;

    case CAN_ERROR_PASSIVE:
        printf("CAN Error Passive\n");
        break;

    case CAN_BUS_OFF:
        printf("CAN Bus-Off\n");
        break;
}
```

##### Output

```text
CAN Error Passive
```

This code illustrates the protocol-level thresholds.

In real hardware, many CAN controllers expose an 8-bit TEC register that cannot directly represent 256. Therefore, software should check the controller's dedicated Bus-Off status flag.

---

#### 13. STM32 CAN Error Status Registers

In STM32 bxCAN, error information is available through the **CAN_ESR (Error Status Register)**.

| Bits | Field | Description |
|---|---|---|
| 0 | EWGF | Error Warning Flag |
| 1 | EPVF | Error Passive Flag |
| 2 | BOFF | Bus-Off Flag |
| 6:4 | LEC | Last Error Code |
| 23:16 | TEC | Transmit Error Counter |
| 31:24 | REC | Receive Error Counter |

##### Reading CAN Error Status

```c
uint32_t esr = CAN1->ESR;

uint8_t tec = (esr >> 16) & 0xFFU;
uint8_t rec = (esr >> 24) & 0xFFU;

if (esr & CAN_ESR_BOFF)
{
    printf("CAN Bus-Off\n");
}
else if (esr & CAN_ESR_EPVF)
{
    printf("CAN Error Passive\n");
}
else
{
    printf("CAN Error Active\n");
}

printf("TEC = %u, REC = %u\n",
       (unsigned)tec, (unsigned)rec);
```

##### Last Error Code (LEC)

| LEC Value | Error |
|---|---|
| `000` | No Error |
| `001` | Stuff Error |
| `010` | Form Error |
| `011` | Acknowledgement Error |
| `100` | Bit Recessive Error |
| `101` | Bit Dominant Error |
| `110` | CRC Error |
| `111` | Set by software |

These register definitions apply to STM32 bxCAN. STM32 FDCAN uses a different register architecture.

---

#### 14. How Does AUTOSAR Handle CAN Bus-Off?

In AUTOSAR Classic, Bus-Off recovery is primarily managed by the **CAN State Manager (CanSM)**.

Other involved modules include:

- CAN Driver (MCAL)
- CAN Interface (CanIf)
- CAN State Manager (CanSM)
- Communication Manager (ComM)
- Diagnostic Event Manager (DEM)

##### Bus-Off Recovery Architecture

<img src="/static/can-error-autosar.svg" style="width:100%;max-width:480px;height:auto" alt="The CAN driver reports Bus-Off through CanIf to CanSM, which coordinates reporting and controller recovery">

##### AUTOSAR Recovery Levels

CanSM supports configurable Bus-Off recovery timing.

| Recovery Level | Description |
|---|---|
| Level 1 (L1) | Short recovery delay for initial Bus-Off occurrences |
| Level 2 (L2) | Longer recovery delay after repeated Bus-Off occurrences |

##### Common Configuration Parameters

| Parameter | Purpose |
|---|---|
| `CanSMBorTimeL1` | Level 1 recovery delay |
| `CanSMBorTimeL2` | Level 2 recovery delay |
| `CanSMBorCounterL1ToL2` | Threshold for switching from L1 to L2 |
| `CanSMBorTimeTxEnsured` | Time used to evaluate stable transmission after recovery |

##### Example Configuration

Assume:

```c
CanSMBorTimeL1        = 100 ms;
CanSMBorTimeL2        = 1000 ms;
CanSMBorCounterL1ToL2 = 3;
```

The initial recovery attempts use a shorter delay. Repeated failures cause CanSM to switch to a longer delay.

This helps prevent repeated recovery attempts from continuously disturbing the network.

---

#### 15. How to Debug CAN Bus-Off in a Real Project?

Suppose an ECU repeatedly enters Bus-Off after startup.

##### Step 1. Check CAN Bit Timing

Verify:

- CAN peripheral clock.
- Baud rate.
- Prescaler.
- Time Segment 1.
- Time Segment 2.
- Synchronization Jump Width (SJW).
- Sample point.

##### Step 2. Check Termination Resistance

A conventional high-speed CAN bus requires a 120 Ω termination resistor at each physical end.

<img src="/static/can-error-termination.svg" style="width:100%;max-width:480px;height:auto" alt="Each end of the CAN_H and CAN_L pair has a 120 ohm termination resistor">

With the network powered off and both termination resistors connected, the expected resistance between CAN_H and CAN_L is approximately:

R = (120 × 120) / (120 + 120)

**R = 60 Ω**

##### Step 3. Check CAN Transceiver

Verify:

- Transceiver supply voltage.
- Standby and enable pins.
- TXD and RXD signals.
- CAN_H and CAN_L connections.
- Ground reference.

##### Step 4. Check Error Registers

| Observation | Possible Cause |
|---|---|
| TEC continuously increasing | Transmission-related problem |
| REC continuously increasing | Reception errors or disturbed bus |
| Repeated ACK errors | No acknowledging node or incorrect configuration |
| Repeated CRC errors | Noise, signal integrity or bit timing issue |
| Repeated stuff errors | Bit timing or physical layer problem |
| Repeated bit errors | Transceiver, wiring or electrical fault |

##### Step 5. Check the CAN Bus Using an Oscilloscope

Typical high-speed CAN voltage levels are:

| Bus State | CAN_H | CAN_L | Differential Voltage |
|---|---:|---:|---:|
| Recessive | 2.5 V | 2.5 V | 0 V |
| Dominant | 3.5 V | 1.5 V | 2 V |

Actual voltage levels depend on the transceiver and operating conditions.

##### Step 6. Debug Using Linux SocketCAN

Display CAN controller statistics and error state:

```bash
ip -details -statistics link show can0
```

Example output:

```text
can state ERROR-PASSIVE
berr-counter tx 150 rx 10
bitrate 500000
```

Configure automatic Bus-Off restart after 100 ms:

```bash
ip link set can0 down

ip link set can0 type can bitrate 500000 restart-ms 100

ip link set can0 up
```

For manually managed recovery with automatic restart disabled:

```bash
ip link set can0 type can restart
```

[Linux SocketCAN](https://docs.kernel.org/networking/can.html) supports both automatic and manually requested Bus-Off recovery.

---

#### Short Interview Answer

CAN uses two error counters, TEC and REC, to implement fault confinement and prevent faulty nodes from disturbing communication.

| State | Condition | Behavior |
|---|---|---|
| Error Active | TEC and REC < 128 | Normal communication, active error flag |
| Error Passive | TEC or REC ≥ 128, TEC < 256 | Restricted communication, passive error flag |
| Bus-Off | TEC ≥ 256 | Node logically isolated from bus |

A typical transmission error increases TEC by 8, while a typical reception error increases REC by 1.

Error Active nodes transmit six dominant error bits, whereas Error Passive nodes transmit six recessive error bits.

Bus-Off recovery requires monitoring at least 128 occurrences of 11 consecutive recessive bits, subject to controller-specific recovery requirements.

In AUTOSAR, Bus-Off recovery is managed by CanSM using configurable recovery delays and diagnostic reporting.

### How does an automotive watchdog work? Explain internal, external and windowed watchdogs. {M}

A **Watchdog Timer (WDT)** is a hardware or software-based monitoring mechanism used to detect abnormal software execution and trigger a recovery action when an embedded system fails to operate correctly.

In automotive systems, watchdogs are important functional safety mechanisms used to detect:

- Software hangs.
- Infinite loops.
- Task deadlocks.
- CPU execution failures.
- Incorrect program flow.
- Missed execution deadlines.
- Certain clock failures.
- Unexpected software execution timing.

Depending on the system design, a watchdog failure can trigger an MCU reset, interrupt, controlled shutdown or transition to a safe state.

---

#### 1. Why is a Watchdog Required in Automotive Systems?

Consider an automotive Engine Control Unit (ECU).

The ECU continuously performs the following operations:

- Read sensor values.
- Calculate fuel injection timing.
- Control ignition.
- Monitor engine temperature.
- Communicate over CAN.
- Execute diagnostic routines.

Suppose the software becomes stuck in an infinite loop while reading a sensor.

```c
while (!(ADC->STATUS & ADC_COMPLETE))
{
    /* Wait for ADC conversion */
}
```

If the ADC conversion never completes, the CPU may remain inside this loop indefinitely.

Consequently:

- Sensor processing stops.
- Control algorithms stop executing.
- CAN messages may stop transmitting.
- Actuator commands may remain outdated.

A watchdog can detect the missing software progress and initiate the configured recovery action.

<img src="/static/ecu-watchdog-hang.svg" style="width:100%;max-width:500px;height:auto" alt="A software hang stops refreshes and triggers a timeout followed by a safety response and recovery">

---

#### 2. How Does a Watchdog Timer Work?

A watchdog typically contains a hardware counter driven by a clock source.

Software must periodically reload the counter before it expires.

This operation is commonly called:

- Feeding the watchdog.
- Kicking the watchdog.
- Refreshing the watchdog.
- Servicing the watchdog.

##### Watchdog Architecture

<img src="/static/ecu-watchdog-counter.svg" style="width:100%;max-width:500px;height:auto" alt="Clock and prescaler drive the watchdog counter. Software reloads it before timeout.">

##### Normal Operation

Assume:

- Watchdog timeout = 100 ms.
- Software refresh interval = 40 ms.

| Time | Remaining Counter Time | Action |
|---|---:|---|
| 0 ms | 100 ms | Watchdog initialized |
| 40 ms | 60 ms | Refresh to 100 ms |
| 80 ms | 60 ms | Refresh to 100 ms |
| 120 ms | 60 ms | Refresh to 100 ms |
| 160 ms | 60 ms | Refresh to 100 ms |

The watchdog never expires because software refreshes it periodically.

##### Software Failure

Suppose software hangs immediately after the refresh at 80 ms.

| Time | Remaining Counter Time | Action |
|---|---:|---|
| 80 ms | 100 ms | Last successful refresh |
| 100 ms | 80 ms | Software stuck |
| 120 ms | 60 ms | No refresh |
| 140 ms | 40 ms | No refresh |
| 160 ms | 20 ms | No refresh |
| 180 ms | 0 ms | Watchdog timeout and reset |

##### Simplified Embedded C Example

```c
int main(void)
{
    System_Init();
    Watchdog_Init();

    while (1)
    {
        Read_Sensors();
        Process_Data();
        Execute_Control_Algorithm();
        Update_Actuators();

        Watchdog_Refresh();
    }
}
```

If any function gets stuck indefinitely, execution never reaches `Watchdog_Refresh()`, and the watchdog eventually expires.

---

#### 3. Types of Automotive Watchdogs

Common watchdog mechanisms include:

1. Internal Watchdog.
2. External Watchdog.
3. Windowed Watchdog.
4. Question-and-Answer Watchdog.
5. Software Watchdog.

| Feature | Internal Watchdog | External Watchdog | Windowed Watchdog |
|---|---|---|---|
| Location | Inside MCU | Separate IC or PMIC | Internal or external |
| Clock source | MCU peripheral or independent oscillator | Typically independent oscillator | Implementation-dependent |
| Detect software hang | Yes | Yes | Yes |
| Detect early refresh | Conventional version cannot | Depends on device | Yes |
| Detect late refresh | Yes | Yes | Yes |
| Hardware independence | Limited | Greater | Implementation-dependent |
| Cost | Low | Higher | Depends on implementation |
| Complexity | Low | Medium | Medium to high |

**Important interview point:** Internal and external describe the watchdog's physical location. Windowed describes its timing behavior. Both internal and external watchdogs can support windowed operation.

---

#### 4. Internal Watchdog

An internal watchdog is a hardware peripheral integrated inside the microcontroller.

It monitors software execution and generates a reset or another configured response if the application fails to refresh it within the configured timeout.

##### Architecture

<img src="/static/ecu-watchdog-internal.svg" style="width:100%;max-width:500px;height:auto" alt="An independent oscillator clocks the internal watchdog. Timeout resets the CPU through the reset controller.">

##### Advantages

- No additional external hardware.
- Low implementation cost.
- Simple configuration.
- Low communication overhead.
- Can operate independently of the CPU clock when supported.

##### Disadvantages

- Shares some hardware resources with the MCU.
- May be affected by common hardware failures.
- May not detect complete MCU power failure.
- A conventional watchdog cannot detect excessively frequent refreshes.

---

#### 5. Internal Watchdog Example — STM32 IWDG

STM32 microcontrollers commonly provide two watchdog peripherals.

| Watchdog | Full Form |
|---|---|
| IWDG | Independent Watchdog |
| WWDG | Window Watchdog |

The STM32 Independent Watchdog typically operates using the Low-Speed Internal (LSI) oscillator.

Because its clock is independent of the main system clock, it can continue operating during certain system clock failures.

##### IWDG Architecture

<img src="/static/ecu-watchdog-iwdg.svg" style="width:100%;max-width:500px;height:auto" alt="The prescaled LSI clocks a 12-bit down counter. The CPU writes a refresh key before reset.">

##### Watchdog Timeout Calculation

For a typical STM32 IWDG:

T<sub>timeout</sub> = ((RLR + 1) × Prescaler) / f<sub>LSI</sub>

Suppose:

- LSI frequency = 32 kHz.
- Prescaler = 32.
- Reload value = 999.

T<sub>timeout</sub> = ((999 + 1) × 32) / 32000

**T<sub>timeout</sub> = 1 second**

The actual timeout depends on oscillator tolerance and the specific STM32 device.

##### STM32 IWDG Registers

| Register | Purpose |
|---|---|
| `IWDG_KR` | Key register |
| `IWDG_PR` | Prescaler register |
| `IWDG_RLR` | Reload register |
| `IWDG_SR` | Status register |

##### Important IWDG Keys

| Key | Purpose |
|---|---|
| `0xCCCC` | Start watchdog |
| `0x5555` | Enable write access |
| `0xAAAA` | Reload watchdog counter |

##### Register-Level Implementation

The following illustrates a typical STM32F4-style IWDG implementation.

```c
void IWDG_Init(void)
{
    /* Start Independent Watchdog */
    IWDG->KR = 0xCCCC;

    /* Enable register write access */
    IWDG->KR = 0x5555;

    /* Prescaler = 32 */
    IWDG->PR = 3;

    /* Approximately 1 second timeout */
    IWDG->RLR = 999;

    /* Wait for register updates */
    while (IWDG->SR != 0U)
    {
    }

    /* Reload watchdog counter */
    IWDG->KR = 0xAAAA;
}
```

##### Refresh Function

```c
void IWDG_Refresh(void)
{
    IWDG->KR = 0xAAAA;
}
```

##### Application Code

```c
int main(void)
{
    System_Init();
    IWDG_Init();

    while (1)
    {
        Read_Sensors();
        Process_Data();
        Update_Actuators();

        IWDG_Refresh();

        Delay_ms(200);
    }
}
```

The watchdog is configured for approximately one second and refreshed during each application loop.

If execution stops for longer than the watchdog timeout, the MCU resets.

---

#### 6. External Watchdog

An external watchdog is a separate hardware device located outside the microcontroller.

It may be implemented using:

- Dedicated watchdog IC.
- Power Management IC (PMIC).
- System Basis Chip (SBC).
- Independent safety microcontroller.

An external watchdog typically has its own oscillator and monitoring circuitry.

##### Architecture

<img src="/static/ecu-watchdog-external.svg" style="width:100%;max-width:500px;height:auto" alt="MCU heartbeat goes to WDI. The independent watchdog drives WDO to the MCU reset pin on timeout.">

##### Important External Watchdog Pins

| Pin | Description |
|---|---|
| WDI | Watchdog Input |
| WDO | Watchdog Output |
| RESET | Reset output, where provided |
| EN | Watchdog enable |
| VCC | Supply voltage |
| GND | Ground |

##### How Does It Work?

1. The MCU initializes the external watchdog.
2. The MCU periodically generates the required heartbeat signal.
3. The external watchdog monitors the heartbeat.
4. If the heartbeat stops, the watchdog detects a timeout.
5. The watchdog asserts its configured fault or reset output.
6. The MCU resets or the system enters a defined safe state.

##### GPIO-Based External Watchdog Example

```c
void External_Watchdog_Refresh(void)
{
    HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
}
```

```c
int main(void)
{
    System_Init();
    GPIO_Init();

    while (1)
    {
        Read_Sensors();
        Execute_Control_Algorithm();

        if (System_Health_OK())
        {
            External_Watchdog_Refresh();
        }

        Delay_ms(50);
    }
}
```

This example assumes the external watchdog accepts the generated GPIO transitions. Actual devices may require specific edges, pulse widths or communication sequences.

##### Advantages

- Operates independently of the main CPU.
- Can detect complete CPU execution failure.
- Can detect certain MCU clock failures.
- Can control external reset or safety circuitry.
- Provides greater hardware independence.
- Can support advanced functional safety architectures.

##### Disadvantages

- Additional hardware cost.
- Additional PCB space.
- More complex integration.
- Requires careful power and reset sequencing.

##### Examples of External Automotive Watchdogs

- Texas Instruments TPS3430-Q1.
- Texas Instruments TPS6593-Q1.
- Infineon TLF35584.
- NXP FS26.

---

#### 7. Why is an External Watchdog Required if the MCU Already Has an Internal Watchdog?

Suppose the internal watchdog and CPU are affected by the same hardware failure.

For example:

- MCU power supply failure.
- Internal silicon failure.
- Reset controller failure.
- Common clock failure.
- Internal watchdog peripheral malfunction.

The internal watchdog may be unable to recover the system.

An independently designed external watchdog can detect the missing heartbeat and initiate an external safety response.

<img src="/static/ecu-watchdog-failure.svg" style="width:100%;max-width:500px;height:auto" alt="An external watchdog can detect a missing heartbeat even if the internal watchdog also fails">

This is one reason external watchdogs are frequently used in automotive safety-critical systems.

The actual independence depends on the power supply, clock, reset and hardware architecture.

---

#### 8. What is a Windowed Watchdog?

A Windowed Watchdog (WWDG) requires software to refresh the watchdog within a predefined time window.

It detects both:

- **Early refresh:** Software refreshes the watchdog too soon.
- **Late refresh:** Software refreshes the watchdog too late.

A conventional watchdog generally detects only late or missing refreshes.

##### Why is a Windowed Watchdog Required?

Consider the following software bug.

```c
while (1)
{
    Watchdog_Refresh();
}
```

The CPU is stuck in an infinite loop, but it continuously refreshes the watchdog.

A conventional watchdog may never expire.

A windowed watchdog can detect this condition because the refresh occurs before the permitted window opens.

---

#### 9. How Does a Windowed Watchdog Work?

Assume:

- Minimum refresh time = 40 ms.
- Maximum refresh time = 100 ms.

<img src="/static/ecu-watchdog-window.svg" style="width:100%;max-width:500px;height:auto" alt="Closed window from 0 to 40 ms and open window from 40 to 100 ms">

| Refresh Time | Result |
|---|---|
| 10 ms | Early refresh fault |
| 20 ms | Early refresh fault |
| 35 ms | Early refresh fault |
| 50 ms | Valid refresh |
| 70 ms | Valid refresh |
| 90 ms | Valid refresh |
| 110 ms | Timeout already occurred |
| No refresh | Timeout |

The exact boundary conditions depend on the watchdog hardware.

##### Case 1. Normal Execution

<img src="/static/ecu-watchdog-normal.svg" style="width:100%;max-width:500px;height:auto" alt="Refresh at 60 ms is accepted and starts a new cycle">

##### Case 2. Early Refresh

<img src="/static/ecu-watchdog-early.svg" style="width:100%;max-width:500px;height:auto" alt="A refresh at 20 ms triggers an early refresh fault">

##### Case 3. Late Refresh

<img src="/static/ecu-watchdog-late.svg" style="width:100%;max-width:500px;height:auto" alt="A software hang prevents refresh and the watchdog times out after 100 ms">

External windowed watchdogs such as the [TPS3430-Q1](https://www.ti.com/lit/ds/symlink/tps3430-q1.pdf#page=22) support monitoring for both early and late watchdog input transitions.

---

#### 10. Difference Between STM32 IWDG and WWDG

Consider a typical STM32F4 microcontroller.

| Feature | IWDG | WWDG |
|---|---|---|
| Full form | Independent Watchdog | Window Watchdog |
| Clock source | LSI oscillator | APB1 peripheral clock |
| Counter size | 12-bit | 7-bit |
| Clock independence | Yes, from main system clock | No |
| Early refresh detection | No, on typical STM32F4 | Yes |
| Late refresh detection | Yes | Yes |
| Early wakeup interrupt | No, on typical STM32F4 | Yes |
| Timeout range | Generally longer | Generally shorter |
| Main purpose | Detect hangs and certain clock failures | Detect abnormal execution timing |
| Refresh mechanism | Key register | Counter reload |

##### STM32 WWDG Registers

| Register | Purpose |
|---|---|
| `WWDG_CR` | Control register |
| `WWDG_CFR` | Configuration register |
| `WWDG_SR` | Status register |

The STM32F4 WWDG uses a decrementing counter.

Suppose:

```c
Counter = 0x7F;  // 127
Window  = 0x50;  // 80
```

The watchdog must be refreshed after the counter reaches the allowed window and before it falls below `0x40`.

| Counter Value | Status |
|---|---|
| `0x7F` | Initial counter |
| `0x70` | Too early |
| `0x60` | Too early |
| `0x4F` | Valid refresh |
| `0x45` | Valid refresh |
| `0x40` | Last counter value before timeout |
| `0x3F` | Reset condition |

##### Window Watchdog Timeout Calculation

For STM32F4 WWDG:

f<sub>WWDG</sub> = PCLK1 / (4096 × Prescaler)

Assume:

- PCLK1 = 42 MHz.
- Prescaler = 8.
- Counter = `0x7F`.
- Window = `0x50`.

Counter tick time:

T<sub>tick</sub> = (4096 × 8) / 42000000

T<sub>tick</sub> ≈ 0.7802 ms

Maximum timeout:

T<sub>max</sub> = (127 − 63) × 0.7802

**T<sub>max</sub> ≈ 49.93 ms**

The counter reaches the configured window threshold after approximately:

(127 − 80) × 0.7802

**36.67 ms**

A refresh around 42 ms would fall comfortably within this illustrative window, assuming the configured clock and timing constraints are satisfied.

---

#### 11. What is a Question-and-Answer Watchdog?

A Question-and-Answer Watchdog is an advanced watchdog mechanism that requires the MCU to perform a valid challenge-response sequence within a specified time.

It is also known as a **Functional Watchdog** in some automotive PMIC architectures.

A simple GPIO-based watchdog only checks whether a signal transition occurs.

A Question-and-Answer Watchdog checks whether the processor can execute the required computation and communication sequence correctly.

##### Architecture

<img src="/static/ecu-watchdog-challenge.svg" style="width:100%;max-width:500px;height:auto" alt="The microcontroller reads a question and the safety PMIC checks the answer sequence and timing">

##### Fault Conditions

The watchdog may detect:

- Incorrect response.
- Missing response.
- Incorrect response sequence.
- Early response.
- Late response.
- Communication failure.

Depending on the [PMIC configuration](https://www.ti.com/lit/ds/symlink/tps6593-q1.pdf#page=90), these failures can increment an internal watchdog failure counter and eventually trigger a safety response.

##### Comparison

| Feature | Conventional Watchdog | Windowed Watchdog | Question-and-Answer Watchdog |
|---|---|---|---|
| Missing refresh detection | Yes | Yes | Yes |
| Early refresh detection | No | Yes | When windowed |
| Response correctness check | No | Limited to expected refresh pattern | Yes |
| Computation monitoring | No | No | Partial |
| Implementation complexity | Low | Medium | High |

---

#### 12. How Does a Watchdog Work in an RTOS?

In an RTOS-based ECU, multiple tasks execute independently.

Consider the following tasks.

| Task | Execution Period |
|---|---:|
| Sensor Task | 10 ms |
| Motor Control Task | 5 ms |
| CAN Communication Task | 20 ms |
| Diagnostic Task | 50 ms |
| Watchdog Supervisor Task | 100 ms |

##### Incorrect Implementation

```c
void Watchdog_Task(void *arg)
{
    while (1)
    {
        Watchdog_Refresh();

        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

##### What is the Problem?

Suppose the Motor Control Task enters a deadlock.

The scheduler may continue executing the Watchdog Task.

The watchdog continues receiving refreshes even though the motor control functionality has failed.

Therefore, the watchdog cannot detect this particular failure.

##### Better Implementation — Task Health Monitoring

Each critical task reports its successful execution to a central watchdog supervisor.

<img src="/static/ecu-watchdog-tasks.svg" style="width:100%;max-width:500px;height:auto" alt="The supervisor refreshes the watchdog only when all four critical tasks report healthy execution">

##### FreeRTOS Example Using Event Groups

```c
#define SENSOR_OK   (1U << 0)
#define MOTOR_OK    (1U << 1)
#define CAN_OK      (1U << 2)
#define DIAG_OK     (1U << 3)

#define ALL_TASKS_OK \
    (SENSOR_OK | MOTOR_OK | CAN_OK | DIAG_OK)

EventGroupHandle_t health_group;
```

##### Sensor Task

```c
void Sensor_Task(void *arg)
{
    while (1)
    {
        if (Read_Sensors() == SUCCESS)
        {
            xEventGroupSetBits(health_group,
                               SENSOR_OK);
        }

        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
```

##### Motor Control Task

```c
void Motor_Task(void *arg)
{
    while (1)
    {
        if (Execute_Motor_Control() == SUCCESS)
        {
            xEventGroupSetBits(health_group,
                               MOTOR_OK);
        }

        vTaskDelay(pdMS_TO_TICKS(5));
    }
}
```

The CAN and Diagnostic tasks similarly report their health.

##### Watchdog Supervisor Task

```c
void Watchdog_Task(void *arg)
{
    while (1)
    {
        vTaskDelay(pdMS_TO_TICKS(100));

        EventBits_t status =
            xEventGroupClearBits(health_group,
                                 ALL_TASKS_OK);

        if ((status & ALL_TASKS_OK) == ALL_TASKS_OK)
        {
            Watchdog_Refresh();
        }
        else
        {
            Report_System_Fault();

            Enter_Safe_State();
        }
    }
}
```

Here, `xEventGroupClearBits()` returns the event bits that existed before clearing them.

The supervisor refreshes the watchdog only when all required tasks have reported successful execution during the monitoring interval.

This is a simplified liveness-monitoring example. It does not guarantee that every task met its individual deadline. Production systems may require execution counters, deadline monitoring and program-flow supervision.

---

#### 13. How Does AUTOSAR Handle Watchdogs?

AUTOSAR Classic provides a standardized watchdog architecture consisting of three primary modules.

| Module | Full Form | Responsibility |
|---|---|---|
| WdgM | Watchdog Manager | Supervise software execution |
| WdgIf | Watchdog Interface | Provide hardware-independent watchdog access |
| Wdg | Watchdog Driver | Control watchdog hardware |

##### AUTOSAR Watchdog Architecture

<img src="/static/ecu-watchdog-autosar.svg" style="width:100%;max-width:500px;height:auto" alt="Software components report through RTE to WdgM. WdgIf connects the manager to the internal and external drivers.">

##### A. Watchdog Manager (WdgM)

The Watchdog Manager monitors the execution of configured software entities.

It determines whether software execution is healthy and updates the watchdog trigger conditions accordingly.

##### B. Watchdog Interface (WdgIf)

Provides a standardized interface between the Watchdog Manager and watchdog drivers.

It supports configurations involving multiple watchdog devices.

Example APIs:

```c
WdgIf_SetMode();
WdgIf_SetTriggerCondition();
```

##### C. Watchdog Driver (Wdg)

The watchdog driver interacts with the underlying hardware.

Example APIs:

```c
Wdg_Init();
Wdg_SetMode();
Wdg_SetTriggerCondition();
```

The driver manages hardware-specific triggering according to the configured trigger condition.

---

#### 14. Types of Supervision in AUTOSAR Watchdog Manager

[AUTOSAR WdgM](https://www.autosar.org/fileadmin/standards/R24-11/CP/AUTOSAR_CP_SWS_WatchdogManager.pdf#page=26) supports three main supervision mechanisms.

- Alive Supervision.
- Deadline Supervision.
- Logical Supervision.

##### A. Alive Supervision

Alive supervision checks whether a supervised software entity reaches a checkpoint the expected number of times within a configured monitoring interval.

Suppose a task executes every 10 ms.

The monitoring interval is 100 ms.

Expected number of executions:

100 / 10 = 10

Assume the permitted execution count is between 9 and 11.

| Actual Executions | Result |
|---:|---|
| 0 | Failure |
| 5 | Failure |
| 9 | Valid |
| 10 | Valid |
| 11 | Valid |
| 15 | Failure |

Alive supervision can detect:

- Missing task execution.
- Excessive task execution.
- Certain infinite loops.
- Task starvation.

##### B. Deadline Supervision

Deadline supervision checks whether the elapsed time between two configured checkpoints is within the permitted limits.

```c
void Motor_Control_Task(void)
{
    WdgM_CheckpointReached(1, 1);

    Read_Motor_Sensors();
    Calculate_Motor_Output();
    Update_PWM();

    WdgM_CheckpointReached(1, 2);
}
```

Assume:

- Minimum execution time = 1 ms.
- Maximum execution time = 5 ms.

| Execution Time | Result |
|---|---|
| 0.5 ms | Too early |
| 2 ms | Valid |
| 4 ms | Valid |
| 8 ms | Deadline violation |

<img src="/static/ecu-watchdog-deadline.svg" style="width:100%;max-width:500px;height:auto" alt="Deadline supervision measures the time from checkpoint 1 to checkpoint 2">

Deadline supervision helps detect excessive execution time and unexpectedly short execution.

##### C. Logical Supervision

Logical supervision checks whether software executes checkpoints in the expected order.

Suppose the expected program flow is:

<img src="/static/ecu-watchdog-expected.svg" style="width:100%;max-width:500px;height:auto" alt="Expected sequence from sensor read to validation, calculation and actuator update">

Due to a software fault, execution skips the data validation function.

<img src="/static/ecu-watchdog-skipped.svg" style="width:100%;max-width:500px;height:auto" alt="Unexpected transition from CP1 directly to CP3 skips validation at CP2">

The Watchdog Manager detects that CP1 transitioned directly to CP3 instead of following the configured sequence.

##### Comparison of AUTOSAR Supervision Methods

| Supervision | What It Checks | Example Failure |
|---|---|---|
| Alive | Execution frequency | Task stops executing |
| Deadline | Time between checkpoints | Task takes too long |
| Logical | Execution sequence | Function skipped |

---

#### 15. How to Select Watchdog Timeout in Automotive Systems?

Watchdog timeout selection depends on:

- Worst-Case Execution Time (WCET).
- Task scheduling delays.
- Interrupt latency.
- RTOS scheduling jitter.
- Oscillator tolerance.
- Hardware initialization time.
- Fault Tolerant Time Interval (FTTI).
- Required safety reaction time.

##### Example

Suppose an ECU has the following timing requirements.

| Parameter | Time |
|---|---:|
| Maximum normal refresh interval | 30 ms |
| Configured watchdog timeout | 50 ms |
| Safety reaction time after timeout | 20 ms |
| FTTI | 100 ms |

Ignoring additional tolerances for this example:

Total Fault Handling Time = 50 + 20

= 70 ms

Available safety margin:

100 − 70 = 30 ms

The watchdog can complete the assumed fault detection and reaction within the available FTTI.

In a production system, the worst-case analysis must also account for delayed fault recognition, clock tolerances and any additional refreshes that can occur after the fault.

---

#### 16. How to Identify Whether an MCU Reset Was Caused by a Watchdog?

Most microcontrollers provide reset cause status registers.

For example, STM32F4 provides reset flags in the `RCC_CSR` register.

| Flag | Description |
|---|---|
| `IWDGRSTF` | Independent watchdog reset |
| `WWDGRSTF` | Window watchdog reset |
| `SFTRSTF` | Software reset |
| `PORRSTF` | Power-on reset |
| `PINRSTF` | External pin reset |
| `BORRSTF` | Brownout reset |

##### Example Code

```c
void Check_Reset_Cause(void)
{
    uint32_t reset_flags = RCC->CSR;

    if (reset_flags & RCC_CSR_IWDGRSTF)
    {
        Log_Error("Independent Watchdog Reset");
    }

    if (reset_flags & RCC_CSR_WWDGRSTF)
    {
        Log_Error("Window Watchdog Reset");
    }

    /* Clear reset flags */
    RCC->CSR |= RCC_CSR_RMVF;
}
```

The reset cause should be captured early during startup before initialization code clears the flags.

This information is useful for:

- Root cause analysis.
- Diagnostic Trouble Code generation.
- Detecting repeated reset loops.
- Field failure investigation.
- Functional safety monitoring.

---

#### 17. Common Watchdog Implementation Mistakes

##### A. Refreshing the watchdog inside a timer interrupt

```c
void TIM_IRQHandler(void)
{
    Watchdog_Refresh();
}
```

Even if the main application hangs, the timer interrupt may continue refreshing the watchdog.

##### B. Refreshing without checking system health

```c
while (1)
{
    Watchdog_Refresh();
}
```

This may hide software execution failures.

##### C. Configuring an extremely short timeout

Normal execution delays may cause unnecessary watchdog resets.

##### D. Configuring an extremely long timeout

The system may fail to detect a hazardous malfunction within the required safety interval.

##### E. Performing repeated resets without recovery handling

If the same software fault occurs after every restart, the ECU may enter a continuous reset loop.

A production system should implement appropriate fault logging, reset counters, degraded operation and safe-state handling.

---

#### 18. Role of Watchdogs in ISO 26262 Functional Safety

Watchdogs contribute to the detection of faults that could violate automotive safety goals.

| Fault | Possible Detection Mechanism |
|---|---|
| CPU hang | Internal or external watchdog |
| Main clock failure | Independently clocked watchdog |
| Infinite loop | Watchdog with suitable supervision |
| Early execution | Windowed watchdog |
| Task deadlock | Alive supervision |
| Incorrect execution sequence | Logical supervision |
| Excessive execution time | Deadline supervision |
| Incorrect watchdog response | Question-and-answer watchdog |
| MCU hardware failure | Independent external watchdog |

A watchdog alone does not guarantee ASIL compliance. Its diagnostic coverage, independence, fault reaction time and integration into the overall safety architecture must be evaluated.

---

#### Short Interview Answer

An automotive watchdog is a monitoring mechanism that detects abnormal software execution and triggers a reset or safety response when the ECU fails to service it correctly.

- **Internal Watchdog:** Integrated inside the MCU and generally used to detect software hangs and execution failures.
- **External Watchdog:** A separate hardware IC or PMIC that provides greater independence from MCU failures.
- **Windowed Watchdog:** Detects both early and late watchdog refreshes.
- **Question-and-Answer Watchdog:** Verifies the correctness and timing of a challenge-response sequence.

In AUTOSAR, the Watchdog Manager (WdgM) supports Alive, Deadline and Logical supervision to monitor software execution.

The watchdog timeout and recovery mechanism must be designed to satisfy the system's Fault Tolerant Time Interval (FTTI).

### Explain automotive ECU power management. How are sleep, wake-up, ignition and low-power modes handled? {M}

Automotive ECU power management is the mechanism used to control the power consumption and operating states of Electronic Control Units (ECUs) according to vehicle operating conditions, ignition status, network activity and application requirements.

Its primary objectives are to:

- Reduce vehicle battery consumption.
- Prevent battery discharge when the vehicle is parked.
- Ensure fast ECU startup.
- Support controlled shutdown.
- Maintain required vehicle functionality during low-power operation.
- Support local and remote wake-up.
- Protect the ECU against abnormal supply voltage conditions.

---

#### 1. Why is Automotive ECU Power Management Required?

A modern vehicle may contain more than 100 ECUs, including:

- Engine Control Module (ECM).
- Body Control Module (BCM).
- Battery Management System (BMS).
- Airbag Control Unit.
- Infotainment System.
- Door Control Module.
- Telematics Control Unit.
- ADAS Controller.

Suppose a vehicle contains 50 ECUs, and each ECU consumes 100 mA when active.

Total current consumption:

I<sub>total</sub> = 50 × 100 mA

= 5 A

For a 60 Ah battery, the theoretical discharge time is:

Time = 60 Ah / 5 A = 12 hours

The vehicle may become unable to start considerably earlier.

Now suppose each ECU enters sleep mode and consumes only 100 µA.

I<sub>total</sub> = 50 × 100 µA

= 5 mA

This significantly reduces battery consumption while the vehicle is parked.

These values are illustrative. Actual battery life depends on battery condition, temperature, self-discharge and other vehicle loads.

---

#### 2. Automotive ECU Power Supply Architecture

An automotive ECU typically receives power from the vehicle battery through protection circuits, voltage regulators, a Power Management IC (PMIC) or a System Basis Chip (SBC).

<img src="/static/ecu-power-supply.svg" style="width:100%;max-width:643px;height:auto" alt="Battery protection and PMIC distribute power to sensors, CAN and MCU rails">

##### Main Components

| Component | Responsibility |
|---|---|
| Battery | Provides primary electrical power |
| PMIC | Controls voltage regulators and power sequencing |
| SBC | May integrate power management, communication and watchdog functionality |
| MCU | Executes application software |
| CAN Transceiver | Provides CAN physical communication and wake-up detection |
| LIN Transceiver | Provides LIN communication and wake-up detection |
| RTC | Provides timekeeping and scheduled wake-up |
| Watchdog | Monitors software execution |
| Voltage Monitor | Detects undervoltage and overvoltage conditions |

---

#### 3. What are KL30, KL15 and KL31?

Automotive systems commonly use terminal designations derived from DIN 72552.

| Terminal | Description | Purpose |
|---|---|---|
| KL30 | Permanent battery positive | Continuous battery supply |
| KL15 | Ignition-switched positive | Indicates ignition ON |
| KL31 | Ground | Battery negative reference |
| KL50 | Starter control | Indicates starter activation |
| KL75 | Accessory supply | Supplies selected accessories |

KL stands for the German word **Klemme**, meaning terminal.

##### KL30 — Permanent Battery Supply

KL30 is connected to the battery independently of the ignition switch.

It can supply circuits that must remain operational when the ignition is OFF.

Examples include:

- Remote keyless entry.
- Real-time clock.
- Anti-theft system.
- Wake-up circuitry.
- Low-power CAN transceiver.
- Battery monitoring.

##### KL15 — Ignition Supply

KL15 generally becomes active when the vehicle ignition is switched ON.

The ECU can use KL15 to determine whether it should enter normal operation or prepare for shutdown.

##### KL31 — Ground

KL31 provides the electrical ground reference for the ECU.

##### Architecture

<img src="/static/ecu-power-terminals.svg" style="width:100%;max-width:554px;height:auto" alt="Battery feeds KL30 directly and KL15 through the ignition switch. KL31 is ground.">

An ECU may continue receiving power from [KL30 after KL15 becomes inactive](https://www.bosch-motorsport.com/media/downloads/ecu_ms_4_sport_en.pdf#page=9), allowing it to complete shutdown operations.

Modern vehicles may also distribute ignition and vehicle power-mode information through CAN or Ethernet messages.

---

#### 4. Automotive Ignition States

Traditional automotive ignition systems commonly have four major states.

| Ignition State | Description | Typical ECU Behavior |
|---|---|---|
| OFF | Ignition switched off | Sleep, shutdown or standby |
| ACC | Accessory mode | Infotainment and selected accessories active |
| ON / RUN | Ignition switched on | Required ECUs operational |
| START / CRANK | Engine starting | Starter operation and selected load management |

<img src="/static/ecu-power-ignition.svg" style="width:100%;max-width:771px;height:auto" alt="Ignition cycle from off through accessories, run, cranking and engine running">

In electric vehicles, equivalent operating states may include OFF, Accessory, Ready-to-Drive, Charging and Sleep.

##### What Happens During Ignition ON?

1. The ignition signal becomes active.
2. The PMIC enables the required voltage regulators.
3. The MCU comes out of reset or low-power mode.
4. The bootloader validates the application if a reset occurred.
5. System clocks and memory are initialized.
6. CAN and LIN communication are initialized.
7. Sensors and actuators are initialized.
8. Application tasks start executing.

##### What Happens During Ignition OFF?

1. The ECU detects the ignition OFF condition.
2. Application software begins controlled shutdown.
3. Required diagnostic and application data are saved.
4. Actuators are placed into appropriate safe states.
5. Network communication is released when permitted.
6. Wake-up sources are configured.
7. Unnecessary peripherals and clocks are disabled.
8. The ECU enters sleep mode or switches off its main power supply.

---

#### 5. Different ECU Power States

Automotive ECUs typically support multiple operating and low-power states.

| Power State | CPU | RAM | Main Clocks | Power Consumption |
|---|---|---|---|---|
| RUN | Active | Retained | Enabled | Highest |
| IDLE | Temporarily halted | Retained | Mostly enabled | Medium |
| SLEEP | Stopped or suspended | Usually retained | Partially disabled | Low |
| DEEP SLEEP / STOP | Stopped | Configurable retention | Mostly disabled | Very low |
| STANDBY | Powered down or suspended | Limited or optional retention | Mostly disabled | Extremely low |
| OFF | Unpowered | Normally lost | Disabled | Minimum |

##### ECU Power State Transition Diagram

<img src="/static/ecu-power-states.svg" style="width:100%;max-width:562px;height:auto" alt="Ignition, idle, sleep, wake validation and shutdown transitions">

Depending on whether the selected sleep mode retains CPU context, a valid wake-up may require a complete startup sequence.

---

#### 6. RUN Mode

RUN mode is the normal operating state of the ECU.

In this mode:

- CPU executes application software.
- RTOS tasks are scheduled.
- CAN and LIN communication are active.
- Sensors are monitored.
- Actuators are controlled.
- Diagnostic requests are processed.
- Watchdog supervision is active.

##### Example

An engine control ECU in RUN mode continuously performs:

```c
while (1)
{
    Read_Engine_Sensors();

    Calculate_Fuel_Injection();

    Control_Ignition();

    Process_CAN_Messages();

    Monitor_Diagnostics();

    Update_System_Health();
}
```

RUN mode generally consumes the highest amount of power.

---

#### 7. IDLE Mode

In IDLE mode, the CPU temporarily stops executing instructions while waiting for an interrupt or event.

Most required peripherals can continue operating.

ARM Cortex-M processors provide instructions such as:

- `WFI` — Wait For Interrupt.
- `WFE` — Wait For Event.

##### Example

```c
int main(void)
{
    System_Init();

    while (1)
    {
        Process_Pending_Events();

        __WFI();
    }
}
```

When `__WFI()` executes:

1. The CPU enters an appropriate low-power state based on its configuration.
2. CPU instruction execution stops.
3. Enabled peripherals can continue operating.
4. An eligible interrupt wakes the CPU.
5. Interrupt processing and application execution continue.

<img src="/static/ecu-power-idle.svg" style="width:100%;max-width:375px;height:auto" alt="The CPU executes WFI when work is complete and resumes on interrupt">

This example is simplified. Production implementations must prevent race conditions between checking pending work and entering sleep.

---

#### 8. Sleep Mode

In Sleep mode, the MCU reduces power consumption by stopping CPU execution and disabling unnecessary clocks and peripherals.

Typical characteristics include:

- CPU execution suspended.
- RAM retained.
- Selected peripherals operational.
- Wake-up interrupts enabled.
- Peripheral clocks selectively disabled.
- Reduced current consumption.

##### Example

When a vehicle is parked, the Body Control Module may enter sleep mode while keeping selected wake-up sources operational.

<img src="/static/ecu-power-sleep.svg" style="width:100%;max-width:614px;height:auto" alt="The sleeping body control module retains RAM and selected wake sources">

---

#### 9. Deep Sleep / STOP Mode

Deep Sleep mode provides additional power savings by disabling more hardware resources.

Depending on the MCU, the following components may be disabled:

- Main oscillator.
- PLL.
- High-speed peripheral clocks.
- ADC.
- Communication controllers.
- Flash memory interface.
- Unnecessary voltage regulators.

Selected SRAM regions and wake-up circuits may remain powered.

##### Normal Sleep vs Deep Sleep

| Feature | Normal Sleep | Deep Sleep |
|---|---|---|
| CPU execution | Stopped | Stopped |
| Main oscillator | May remain active | Usually disabled |
| PLL | May remain active | Usually disabled |
| RAM retention | Generally yes | Configurable |
| Peripheral operation | Many peripherals available | Limited peripherals |
| Wake-up latency | Lower | Higher |
| Power consumption | Low | Very low |

##### ARM Cortex-M Deep Sleep Example

```c
void Enter_Deep_Sleep(void)
{
    Configure_Wakeup_Sources();

    Disable_Unused_Peripherals();

    /* Select deep sleep */
    SCB->SCR |= SCB_SCR_SLEEPDEEP_Msk;

    __DSB();
    __WFI();
    __ISB();

    /* Executed after a context-retaining wake-up */
    SCB->SCR &= ~SCB_SCR_SLEEPDEEP_Msk;

    Restore_System_Clocks();

    Restore_Peripherals();
}
```

The `SLEEPDEEP` bit tells the processor to request deep sleep when executing the sleep instruction.

The MCU-specific power controller determines which hardware resources are actually disabled.

---

#### 10. Standby Mode and Power-Off Mode

Standby mode is generally one of the lowest-power operating states available in a microcontroller.

In this mode:

- CPU power may be removed.
- Main voltage regulators may be disabled.
- Main SRAM contents may be lost.
- RTC and backup registers may remain active.
- Dedicated wake-up hardware remains available.
- Wake-up may generate a reset-like startup sequence.

Some automotive microcontrollers support [configurable RAM retention during standby](https://www.st.com/resource/en/application_note/an4231-standby-mode-exit-from-flash-to-ram-configuration-settings-for-spc564bxx-and-spc56ecxx-device-family-stmicroelectronics.pdf#page=5).

##### Sleep vs Standby Wake-up

<img src="/static/ecu-power-standby.svg" style="width:100%;max-width:548px;height:auto" alt="Retained context resumes after restoring clocks. Reset-based wake-up runs startup again.">

##### Important Interview Question

**Does the MCU always execute the instruction immediately after `WFI` when it wakes up?**

No.

- In context-retaining sleep modes, execution generally resumes around the instruction following `WFI`, with interrupt handling as applicable.
- In reset-based standby modes, execution starts from the reset handler.
- If the PMIC completely removes MCU power, the MCU performs a cold boot when power is restored.

---

#### 11. What are ECU Wake-up Sources?

A wake-up source is a hardware or software event capable of initiating the transition from a low-power state to an active state.

| Wake-up Source | Practical Example |
|---|---|
| Ignition | Driver switches ignition ON |
| CAN wake-up | Another ECU initiates network activity |
| LIN wake-up | Door module requests communication |
| GPIO wake-up | Door handle switch pressed |
| RTC alarm | Scheduled battery monitoring |
| Remote key | Vehicle unlock request |
| Charger detection | EV charging cable connected |
| Ethernet wake-up | Supported network wake-up event |
| PMIC wake-up | External supply or monitored event |
| Sensor interrupt | Motion or security event |

Wake-up sources are broadly classified into local wake-up, remote wake-up and timer-based wake-up.

##### A. Local Wake-up

A local hardware event wakes the ECU.

Examples include:

- Ignition ON.
- Door opening.
- Brake pedal activation.
- Push-button press.
- Charging cable insertion.

##### B. Remote Wake-up

Another ECU or network device initiates the wake-up through a communication network.

Examples include:

- CAN wake-up.
- LIN wake-up.
- Automotive Ethernet wake-up.

##### C. Timer-Based Wake-up

A low-power timer or RTC periodically wakes the ECU to perform a specific operation.

For example, an electric vehicle BMS may periodically wake to monitor battery conditions.

---

#### 12. How Does CAN Wake-up Work When the MCU is Sleeping?

This is one of the most important automotive embedded interview questions.

Suppose the vehicle is parked and the MCU is in deep sleep.

The CAN controller inside the MCU may be completely disabled.

**How can the ECU detect CAN communication if the CAN controller is not running?**

The answer is the **low-power CAN transceiver**.

Many automotive CAN transceivers contain dedicated low-power wake-up detection circuitry that can monitor CAN_H and CAN_L independently of the MCU.

##### Architecture

<img src="/static/ecu-power-can.svg" style="width:100%;max-width:328px;height:auto" alt="The transceiver detects a CAN wake pattern and wakes the MCU through the regulator">

##### Step-by-Step CAN Wake-up

1. The MCU requests the CAN transceiver to enter low-power mode.
2. The MCU enters sleep or switches off its main power supply.
3. The transceiver's low-power receiver remains operational.
4. Another ECU generates CAN bus activity.
5. The transceiver detects a valid wake-up pattern.
6. The transceiver asserts its wake-up indication or INH output.
7. The PMIC enables the required power supplies, if necessary.
8. The MCU resumes execution or performs a reset-based startup.
9. The CAN controller is initialized.
10. The ECU validates the wake-up event and resumes communication.

Automotive transceivers such as the [TI TCAN1043 family](https://www.ti.com/lit/ds/symlink/tcan1043hg-q1.pdf#page=27) support low-power bus monitoring and local wake-up functionality.

##### What is INH?

**INH stands for Inhibit.**

In supported automotive transceivers, the INH output can control an external voltage regulator.

During sleep, the MCU supply can be disabled while the transceiver remains connected to the permanent battery supply.

When a valid wake-up occurs, INH enables the regulator and restores MCU power.

<img src="/static/ecu-power-inh.svg" style="width:100%;max-width:320px;height:auto" alt="The CAN transceiver enables the voltage regulator through INH">

---

#### 13. What is Selective Wake-up in CAN?

In conventional CAN wake-up, a qualifying wake-up pattern may wake multiple ECUs connected to the same network.

However, every ECU may not be required for a particular vehicle operation.

Selective wake-up allows supported transceivers to wake an ECU only when a matching wake-up frame is received under the configured conditions.

This functionality supports **CAN Partial Networking (PN)**.

##### Example — Remote Door Unlock

Suppose a parked vehicle receives a remote unlock request.

The following ECUs may be required:

- Body Control Module.
- Door Control Module.
- Security Controller.

Other ECUs may remain asleep.

<img src="/static/ecu-power-selective.svg" style="width:100%;max-width:778px;height:auto" alt="A selective unlock frame wakes the body and door modules while other ECUs sleep">

Selective wake-up transceivers can support filtering using configured identifiers, masks and data fields.

For example, [TI TCAN1145-Q1 and TCAN1146-Q1](https://www.ti.com/lit/ds/symlink/tcan1145-q1.pdf#page=39) support selective wake-up functionality.

##### Normal Wake-up vs Selective Wake-up

| Feature | Normal Wake-up | Selective Wake-up |
|---|---|---|
| Trigger | Valid bus wake-up pattern | Matching wake-up frame |
| Identifier filtering | Generally no | Supported |
| Unnecessary ECU wake-ups | More likely | Reduced |
| Battery consumption | Potentially higher | Potentially lower |
| Hardware complexity | Lower | Higher |
| Partial networking | Limited | Supported |

---

#### 14. What is Wake-up Validation?

Wake-up validation is the process of confirming that a detected wake-up event is genuine and requires the ECU to remain operational.

An ECU may receive an unintended wake-up indication because of:

- Electrical noise.
- Transient voltage disturbances.
- Switch bouncing.
- Unwanted network activity.
- Temporary sensor signals.

Without proper validation, the ECU may repeatedly wake up and discharge the vehicle battery.

##### Example — Ignition Wake-up Validation

Suppose the ECU detects an ignition signal transition.

Instead of immediately entering full operation, the ECU checks whether the ignition signal remains active for a configured debounce period.

```c
bool Validate_Ignition_Wakeup(void)
{
    if (Read_Ignition_Pin() == HIGH)
    {
        Delay_ms(20);

        if (Read_Ignition_Pin() == HIGH)
        {
            return true;
        }
    }

    return false;
}
```

This is a simplified debounce example. Production implementations generally use timer-based, non-blocking validation and appropriate signal qualification.

##### Wake-up Validation Flow

<img src="/static/ecu-power-validation.svg" style="width:100%;max-width:428px;height:auto" alt="A valid wake event leads to RUN. Invalid events return to sleep.">

---

#### 15. What is Controlled Shutdown or After-Run?

When ignition is switched OFF, an ECU does not necessarily switch off immediately.

It may continue executing for a configured period to complete important operations.

This period is commonly called:

- After-run.
- Post-run.
- Power latch period.
- Controlled shutdown period.

##### Why is After-Run Required?

The ECU may need to:

- Store Diagnostic Trouble Codes (DTCs).
- Save calibration parameters.
- Save odometer information.
- Complete EEPROM or flash writes.
- Complete communication shutdown.
- Move actuators into safe positions.
- Continue engine cooling.
- Perform battery thermal management.
- Complete required diagnostics.

##### Example — Engine ECU Shutdown

<img src="/static/ecu-power-afterrun.svg" style="width:100%;max-width:656px;height:auto" alt="The engine ECU saves data before releasing power hold after ignition off">

##### Simplified C Example

```c
void ECU_Shutdown(void)
{
    Stop_Normal_Application();

    Set_Actuators_Safe();

    Save_Diagnostic_Data();

    Save_Application_Data();

    Wait_For_Memory_Write_Completion();

    Request_Network_Shutdown();

    Configure_Wakeup_Sources();

    Release_Power_Hold();
}
```

Production shutdown software must handle timeouts, failed memory operations and wake-up requests arriving during shutdown.

---

#### 16. What is a Power Latch Circuit?

A power latch allows the ECU to maintain its power supply after the ignition signal becomes inactive.

This gives software sufficient time to complete the controlled shutdown process.

##### Architecture

<img src="/static/ecu-power-latch.svg" style="width:100%;max-width:436px;height:auto" alt="Ignition and MCU power hold control the main relay through enable logic">

##### Working Principle

1. Ignition ON enables the power supply.
2. MCU starts executing.
3. MCU asserts the Power Hold GPIO.
4. Ignition is switched OFF.
5. Power Hold keeps the ECU powered.
6. MCU completes shutdown operations.
7. MCU deasserts Power Hold.
8. PMIC or relay removes the ECU's main supply.

##### Example Code

```c
void ECU_Power_Hold_Enable(void)
{
    HAL_GPIO_WritePin(POWER_HOLD_GPIO_Port,
                      POWER_HOLD_Pin,
                      GPIO_PIN_SET);
}
```

```c
void ECU_Power_Hold_Disable(void)
{
    HAL_GPIO_WritePin(POWER_HOLD_GPIO_Port,
                      POWER_HOLD_Pin,
                      GPIO_PIN_RESET);
}
```

The actual GPIO polarity and circuit implementation depend on the hardware design.

---

#### 17. How Does AUTOSAR Handle ECU Power Management?

AUTOSAR Classic provides several Basic Software modules to coordinate ECU startup, shutdown, communication and sleep transitions.

##### Important AUTOSAR Modules

| Module | Full Form | Responsibility |
|---|---|---|
| EcuM | ECU State Manager | ECU startup, shutdown, sleep and wake-up handling |
| BswM | Basic Software Mode Manager | Mode arbitration and action execution |
| ComM | Communication Manager | Manage communication requests |
| Nm | Network Management Interface | Coordinate network management |
| CanNm | CAN Network Management | Manage CAN network sleep and wake-up |
| CanSM | CAN State Manager | Manage CAN communication states |
| NvM | Non-Volatile Memory Manager | Manage persistent data |
| Mcu | MCU Driver | Configure MCU clocks and power modes |
| CanTrcv | CAN Transceiver Driver | Control transceiver operating modes |
| WdgM | Watchdog Manager | Supervise software execution |

##### AUTOSAR Power Management Architecture

<img src="/static/ecu-power-autosar.svg" style="width:100%;max-width:521px;height:auto" alt="AUTOSAR power management connects application requests to MCU and transceiver drivers">

The exact module interactions depend on the AUTOSAR release and ECU configuration.

##### A. ECU State Manager (EcuM)

EcuM is responsible for coordinating ECU lifecycle operations.

Its responsibilities include:

- Startup initialization.
- Shutdown target selection.
- Sleep mode entry.
- Wake-up source management.
- Wake-up validation.
- Reset and switch-off coordination.

Important EcuM APIs include:

```c
EcuM_Init();

EcuM_StartupTwo();

EcuM_SelectShutdownTarget();

EcuM_SetWakeupEvent();

EcuM_ValidateWakeupEvent();

EcuM_GoDownHaltPoll();
```

These are representative API names. Their arguments and availability depend on the AUTOSAR release and configuration.

##### B. Basic Software Mode Manager (BswM)

BswM performs mode arbitration based on configured rules.

For example, it may evaluate:

- Ignition status.
- Communication requests.
- Application requests.
- Diagnostic activity.
- Memory write status.
- Wake-up events.

Based on these conditions, it executes configured action lists for startup, normal operation or shutdown.

##### C. Communication Manager (ComM)

ComM manages communication requirements from different software components.

It supports three primary communication modes.

| Mode | Description |
|---|---|
| `COMM_NO_COMMUNICATION` | Normal network communication disabled |
| `COMM_SILENT_COMMUNICATION` | Reception available while normal transmission is restricted |
| `COMM_FULL_COMMUNICATION` | Normal transmission and reception enabled |

When a wake-up is validated, [EcuM can notify ComM](https://www.autosar.org/fileadmin/standards/R25-11/CP/AUTOSAR_CP_SWS_COMManager.pdf#page=21) so that the appropriate communication channels are activated.

---

#### 18. What is AUTOSAR EcuM Sleep and Wake-up Handling?

EcuM supports sleep handling using mechanisms commonly referred to as HALT and POLL.

##### A. HALT Mode

The MCU enters a low-power mode and waits for a configured wake-up interrupt or hardware event.

<img src="/static/ecu-power-halt.svg" style="width:100%;max-width:317px;height:auto" alt="Hardware interrupt initiates wake-up validation in HALT">

##### B. POLL Mode

The ECU uses configured polling mechanisms to check wake-up sources that may not provide suitable hardware wake-up interrupts.

The MCU may periodically wake or remain in a suitable low-power execution mode to perform these checks.

<img src="/static/ecu-power-poll.svg" style="width:100%;max-width:392px;height:auto" alt="POLL checks wake-up sources periodically and validates detected events">

##### HALT vs POLL

| Feature | HALT | POLL |
|---|---|---|
| Wake-up detection | Hardware event or interrupt | Periodic software checking |
| CPU activity | Minimal | Periodic or continuous checking |
| Power consumption | Generally lower | Generally higher |
| Wake-up latency | Hardware dependent | Polling interval dependent |
| Example | CAN transceiver interrupt | Periodic status monitoring |

[EcuM](https://www.autosar.org/fileadmin/standards/R24-11/CP/AUTOSAR_CP_SWS_ECUStateManager.pdf#page=141) manages configured wake-up sources and their validation according to the selected sleep mode.

---

#### 19. How Does CAN Network Management Handle Sleep?

In automotive systems, multiple ECUs share a CAN network.

If one ECU enters sleep while other ECUs still require its functionality, communication may be disrupted.

AUTOSAR CAN Network Management (CanNm) coordinates network availability and transitions toward sleep.

##### CanNm States

<img src="/static/ecu-power-cannm.svg" style="width:100%;max-width:780px;height:auto" alt="CAN network management moves between bus sleep, repeat message, normal operation, ready sleep and prepare bus sleep">

##### A. Repeat Message State

- Entered during network startup or certain network management events.
- NM messages are transmitted according to configuration.
- Helps announce network participation.

##### B. Normal Operation State

- The ECU requires the network.
- NM communication continues according to configuration.
- Application communication can operate normally.

##### C. Ready Sleep State

- The local ECU no longer requires the network.
- Active NM message transmission generally stops.
- The ECU waits for other nodes to release the network.

##### D. Prepare Bus-Sleep Mode

- The network is preparing for sleep.
- Remaining communication activity can settle.
- The ECU waits for the configured bus-sleep delay.

##### E. Bus-Sleep Mode

- Normal network management communication stops.
- Wake-up detection may remain operational.
- The ECU can proceed toward low-power operation when other conditions permit.

These states are defined by [AUTOSAR CAN Network Management](https://www.autosar.org/fileadmin/standards/R24-11/CP/AUTOSAR_CP_SWS_CANNetworkManagement.pdf#page=27).

**Important interview point:** CAN Bus-Sleep does not necessarily mean that the entire ECU is sleeping. The ECU may remain active because of another communication channel, an application request or a pending shutdown operation.

---

#### 20. Complete ECU Sleep and Wake-up Sequence

Consider a Body Control Module in an AUTOSAR-based vehicle.

##### Sleep Sequence

<img src="/static/ecu-power-shutdown.svg" style="width:100%;max-width:820px;height:auto" alt="Sleep follows network release, non-volatile storage and wake-up configuration">

##### Wake-up Sequence

<img src="/static/ecu-power-wakeup.svg" style="width:100%;max-width:820px;height:auto" alt="The MCU reports the event to EcuM and communication resumes after wake validation">

These sequences illustrate a typical configuration. Actual ordering depends on the ECU's architecture and AUTOSAR configuration.

---

#### 21. Practical Embedded C Example — ECU Power Management State Machine

```c
typedef enum
{
    ECU_INIT,
    ECU_RUN,
    ECU_PREPARE_SLEEP,
    ECU_SLEEP,
    ECU_WAKEUP,
    ECU_SHUTDOWN
} ECU_PowerState;

static ECU_PowerState ecu_state = ECU_INIT;
```

##### State Machine Implementation

```c
void ECU_PowerManager(void)
{
    switch (ecu_state)
    {
        case ECU_INIT:

            Initialize_Hardware();
            Initialize_Communication();

            ecu_state = ECU_RUN;
            break;

        case ECU_RUN:

            if (!Ignition_Is_ON() &&
                !Communication_Required() &&
                !Application_Run_Required())
            {
                ecu_state = ECU_PREPARE_SLEEP;
            }

            break;

        case ECU_PREPARE_SLEEP:

            if (Wakeup_Requested())
            {
                ecu_state = ECU_WAKEUP;
                break;
            }

            if (Shutdown_Preparation_Complete())
            {
                Configure_Wakeup_Sources();

                ecu_state = ECU_SLEEP;
            }

            break;

        case ECU_SLEEP:

            Enter_Low_Power_Mode();

            ecu_state = ECU_WAKEUP;
            break;

        case ECU_WAKEUP:

            Restore_System_Clocks();
            Restore_Peripherals();

            if (Validate_Wakeup_Source())
            {
                Initialize_Communication();

                ecu_state = ECU_RUN;
            }
            else
            {
                ecu_state = ECU_PREPARE_SLEEP;
            }

            break;

        case ECU_SHUTDOWN:

            Release_Power_Hold();
            break;

        default:

            Handle_Power_State_Fault();
            break;
    }
}
```

This example assumes a context-retaining low-power mode and abstracts the asynchronous shutdown and wake-up handling.

A production implementation must also consider:

- Concurrent wake-up requests.
- Atomic sleep entry.
- Watchdog supervision.
- Non-volatile memory write completion.
- Communication shutdown confirmation.
- Power supply failure.
- Reset-based wake-up.
- Safe actuator handling.
- Shutdown timeouts.

---

#### 22. How is the Watchdog Handled During Sleep Mode?

Suppose an MCU enters deep sleep for 10 seconds while an independent watchdog has a timeout of one second.

If the watchdog continues operating during deep sleep, it may reset the MCU after one second.

Possible solutions include:

- Configure the watchdog's supported low-power mode behavior.
- Use a watchdog with an appropriate sleep timeout.
- Configure periodic RTC wake-up for permitted watchdog servicing.
- Use an external PMIC watchdog with a dedicated standby mode.
- Coordinate watchdog mode transitions through AUTOSAR WdgM and WdgIf.

The selected approach must satisfy the ECU's functional safety requirements.

---

#### 23. How to Debug an ECU That is Not Entering Sleep?

This is a frequently asked automotive embedded debugging question.

Suppose the vehicle ignition is OFF, but the ECU continues consuming 200 mA instead of the expected 100 µA.

##### Step 1. Check Ignition Status

Verify:

- KL15 voltage.
- Ignition GPIO status.
- Ignition CAN signals.
- GPIO debounce logic.
- Incorrect pull-up or pull-down configuration.

##### Step 2. Check CAN Network Activity

Verify whether:

- Another ECU is continuously transmitting NM messages.
- A diagnostic session is active.
- TesterPresent messages are being transmitted.
- An application is requesting full communication.
- A faulty ECU is repeatedly waking the network.

##### Step 3. Check AUTOSAR Module States

| Module | What to Check |
|---|---|
| EcuM | Selected shutdown target and pending wake-up events |
| BswM | Mode arbitration rules |
| ComM | Active communication requests |
| CanNm | Network management state |
| CanSM | CAN controller and communication state |
| NvM | Pending memory operations |
| WdgM | Supervision mode and failures |

##### Step 4. Check MCU Hardware Configuration

- Unnecessary clocks still enabled.
- ADC running continuously.
- DMA transfers still active.
- UART transmission pending.
- Periodic timer interrupts.
- SysTick interrupt enabled.
- Floating GPIO pins.
- Debugger preventing low-power entry.
- Incorrect voltage regulator configuration.

##### Step 5. Check External Hardware

- CAN transceiver operating mode.
- LIN transceiver operating mode.
- PMIC status registers.
- External sensor supply.
- Power Hold GPIO.
- Wake-up pin voltage.
- Leakage through external interfaces.
- Back-powering through GPIO pins.

##### Step 6. Measure Current Consumption

Use an appropriate current measurement instrument to observe ECU power transitions and distinguish steady-state consumption from periodic wake-ups.

| Observed Behavior | Possible Reason |
|---|---|
| Constant high current | ECU never enters sleep |
| Periodic current spikes | RTC, timer or network wake-up |
| Immediate wake-up after sleep | Pending interrupt or active wake-up pin |
| Repeated resets | Watchdog or brownout |
| MCU sleeping but high ECU current | External peripherals still powered |
| Current decreases after disconnecting CAN | Network-related wake-up |
| Current decreases after disconnecting debugger | Debug configuration preventing low-power operation |

---

#### 24. Important Automotive Power Management Terminologies

| Term | Description |
|---|---|
| KL30 | Permanent battery supply |
| KL15 | Ignition-switched supply |
| KL31 | Ground |
| PMIC | Power Management Integrated Circuit |
| SBC | System Basis Chip |
| EcuM | ECU State Manager |
| BswM | Basic Software Mode Manager |
| ComM | Communication Manager |
| CanNm | CAN Network Management |
| WFI | Wait For Interrupt |
| WFE | Wait For Event |
| RTC | Real-Time Clock |
| PN | Partial Networking |
| WUP | Wake-up Pattern |
| WUF | Wake-up Frame |
| INH | Inhibit output |
| Quiescent Current | Current consumed in an inactive or low-power condition |
| After-Run | Continued ECU operation after ignition OFF |
| Power Latch | Mechanism that maintains ECU power during shutdown |
| Brownout | Supply voltage dropping below an acceptable operating threshold |

---

#### Short Interview Answer

Automotive ECU power management controls the transition between active, idle, sleep, standby and power-off states to minimize battery consumption while maintaining required vehicle functionality.

When ignition is switched OFF, the ECU completes pending operations, saves non-volatile data, releases network communication, configures wake-up sources and enters a low-power state.

The ECU can wake up through ignition, CAN, LIN, GPIO, RTC or other supported hardware events.

In AUTOSAR Classic, EcuM manages ECU lifecycle and wake-up handling, BswM performs mode arbitration, ComM manages communication requests, and CanNm coordinates CAN network sleep and wake-up.

A low-power CAN transceiver can detect network wake-up activity even when the main microcontroller is sleeping or powered off.

### How would you debug an ECU that randomly resets or stops communicating on the CAN bus? Explain your step-by-step debugging approach. {M}

Debugging an automotive ECU that randomly resets or stops communicating requires a systematic approach to isolate whether the problem originates from hardware, power supply, embedded software, RTOS, watchdog, CAN controller, transceiver or network management.

The first step is to determine whether the **entire ECU is resetting, the CPU is hanging, or only CAN communication is failing.**

---

#### 1. Understand and Reproduce the Problem

Before starting debugging, I would collect information about the failure.

- Does the ECU reset or only stop transmitting CAN messages?
- Does the failure occur after a fixed time or randomly?
- Does it happen during ignition ON or OFF?
- Does it happen during engine cranking?
- Does it occur under high CPU or CAN bus load?
- Does it happen at high or low temperatures?
- Does the ECU recover automatically?
- Does the issue disappear when a debugger is connected?
- Does it occur only in the release build?
- Does it happen after a firmware update?

##### Initial Debugging Flow

<img src="/static/ecu-debug-initial.svg" style="width:100%;max-width:780px;height:auto" alt="Check for reset, CPU activity and Bus-Off to narrow down the source of the communication loss">

---

#### 2. Determine Whether the ECU is Resetting or Hanging

The absence of CAN messages does not necessarily mean that the MCU has reset.

I would monitor multiple independent indicators.

| Observation | Possible Cause |
|---|---|
| Bootloader executes again | MCU reset or restart |
| Reset counter increases | MCU reset |
| GPIO heartbeat stops | Software hang, reset or power failure |
| GPIO heartbeat continues but CAN stops | CAN communication or task-level failure |
| MCU supply drops | Power supply issue |
| RESET pin becomes active | External reset or propagated internal reset |
| CAN Bus-Off flag is set | CAN transmission failure |
| Only one CAN message disappears | Application or specific message scheduling issue |
| All ECUs stop communicating | Shared network or physical-layer problem |

##### GPIO Heartbeat Technique

I would configure a spare GPIO pin and toggle it periodically from the application.

```c
void Application_Heartbeat(void)
{
    HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
}
```

```c
int main(void)
{
    System_Init();
    CAN_Init();

    while (1)
    {
        Read_Sensors();

        Execute_Control_Algorithm();

        Process_CAN_Messages();

        Application_Heartbeat();

        Delay_ms(100);
    }
}
```

Using an oscilloscope or logic analyzer, I can monitor the GPIO along with CAN communication and the reset signal.

##### Recommended Oscilloscope Connections

| Channel | Signal |
|---|---|
| CH1 | MCU supply voltage |
| CH2 | MCU RESET pin |
| CH3 | Application heartbeat GPIO |
| CH4 | CAN TXD or CAN differential signal |

The heartbeat should preferably come from meaningful application execution. A timer interrupt may continue running even when an application task is deadlocked.

---

#### 3. Check MCU Reset Cause Registers

Most microcontrollers provide hardware registers that indicate the reason for the previous reset.

For example, STM32F4 provides reset status flags in the `RCC_CSR` register.

##### STM32 Reset Flags

| Flag | Reset Reason |
|---|---|
| `IWDGRSTF` | Independent watchdog reset |
| `WWDGRSTF` | Window watchdog reset |
| `SFTRSTF` | Software reset |
| `PORRSTF` | Power-on reset |
| `BORRSTF` | Brownout reset |
| `PINRSTF` | External reset pin |
| `LPWRRSTF` | Low-power reset |

##### Example Code

```c
void Check_Reset_Cause(void)
{
    uint32_t reset_status = RCC->CSR;

    if (reset_status & RCC_CSR_IWDGRSTF)
    {
        Log_Error("Independent Watchdog Reset");
    }

    if (reset_status & RCC_CSR_WWDGRSTF)
    {
        Log_Error("Window Watchdog Reset");
    }

    if (reset_status & RCC_CSR_BORRSTF)
    {
        Log_Error("Brownout Reset");
    }

    if (reset_status & RCC_CSR_SFTRSTF)
    {
        Log_Error("Software Reset");
    }

    if (reset_status & RCC_CSR_PINRSTF)
    {
        Log_Error("Reset Pin Flag");
    }

    if (reset_status & RCC_CSR_PORRSTF)
    {
        Log_Error("Power-On Reset");
    }

    /* Clear reset flags */
    RCC->CSR |= RCC_CSR_RMVF;
}
```

Reset flags should be captured as early as possible during startup, preferably before the bootloader or initialization code clears them.

Multiple reset flags may be set simultaneously. Their exact interpretation depends on the microcontroller.

##### Debugging Based on Reset Cause

<img src="/static/ecu-debug-reset.svg" style="width:100%;max-width:738px;height:auto" alt="Use the reset cause to choose which hardware signals and software paths to examine">

---

#### 4. Check Power Supply and Brownout Conditions

Power supply instability is one of the common causes of intermittent automotive ECU resets.

Automotive electrical systems experience disturbances caused by:

- Engine cranking.
- Battery voltage fluctuations.
- Motor switching.
- Relay switching.
- Alternator disturbances.
- Load dump.
- Ground bounce.
- Electromagnetic interference (EMI).
- Voltage regulator overheating.

##### ECU Power Supply Architecture

<img src="/static/ecu-debug-supply.svg" style="width:100%;max-width:548px;height:auto" alt="Follow battery power through protection and regulation to the MCU and transceiver">

##### What I Would Measure

- Battery input voltage.
- PMIC input and output voltage.
- MCU VDD and core voltage.
- CAN transceiver supply.
- RESET pin.
- Power-good signal.
- Ground potential difference.

##### Example — Brownout Reset

Suppose:

- MCU operating voltage = 3.3 V.
- Configured brownout threshold = 2.7 V.
- Voltage temporarily drops to 2.5 V.

<img src="/static/ecu-debug-brownout.svg" style="width:100%;max-width:262px;height:auto" alt="A motor starts and supply drops to 2.5 V, causing a brownout reset before voltage recovers">

A multimeter may fail to capture a voltage drop lasting only a few microseconds.

Therefore, I would use an oscilloscope with:

- Falling-edge voltage trigger.
- Single-shot acquisition.
- Pre-trigger capture.
- Sufficient sampling rate.
- Appropriate differential or isolated probes where required.

This allows me to examine what happened immediately before the reset.

---

#### 5. Check Watchdog Timeout

If the reset cause indicates a watchdog reset, I would investigate why software failed to refresh the watchdog.

##### Possible Causes

- Infinite loop.
- Task deadlock.
- Priority inversion.
- Stack overflow.
- Long-running ISR.
- Interrupts disabled for too long.
- Flash erase or programming operation.
- Incorrect watchdog timeout.
- Windowed watchdog refreshed too early.
- AUTOSAR watchdog supervision failure.

##### Example — Infinite Loop

```c
void Read_ADC(void)
{
    while (!(ADC1->SR & ADC_SR_EOC))
    {
        /* Waiting indefinitely */
    }
}
```

If ADC conversion never completes, the CPU remains inside the loop.

<img src="/static/ecu-debug-watchdog.svg" style="width:100%;max-width:311px;height:auto" alt="An ADC wait loop prevents watchdog refresh and causes a reset">

##### Improved Implementation

```c
bool Read_ADC(void)
{
    uint32_t start = Get_System_Time_ms();

    while (!(ADC1->SR & ADC_SR_EOC))
    {
        if ((Get_System_Time_ms() - start) >= 10U)
        {
            Report_ADC_Fault();
            return false;
        }
    }

    return true;
}
```

The timeout prevents an indefinite wait, provided the time source continues operating.

The application must also handle the ADC failure appropriately.

**Important interview point:** Increasing the watchdog timeout or disabling the watchdog may hide the actual software problem. I would identify which execution path prevented the watchdog from being serviced.

---

#### 6. Check HardFault, BusFault and Memory Corruption

Random resets may occur because of processor exceptions caused by invalid software execution.

Common causes include:

- NULL pointer dereference.
- Invalid memory access.
- Stack overflow.
- Buffer overflow.
- Corrupted function pointer.
- Access to an uninitialized peripheral.
- Invalid instruction execution.
- DMA writing outside its allocated buffer.
- Incorrect interrupt vector address.

##### ARM Cortex-M Fault Registers

| Register | Description |
|---|---|
| `SCB->CFSR` | Configurable Fault Status Register |
| `SCB->HFSR` | HardFault Status Register |
| `SCB->MMFAR` | Memory Management Fault Address Register |
| `SCB->BFAR` | Bus Fault Address Register |
| `SCB->SHCSR` | System Handler Control and State Register |
| `MSP` | Main Stack Pointer |
| `PSP` | Process Stack Pointer |
| `LR` | Link Register |
| `PC` | Program Counter |
| `xPSR` | Program Status Register |

##### What Happens During a Cortex-M HardFault?

For a basic exception stack frame, the processor automatically saves the following registers.

| Stack Offset | Register |
|---|---|
| `SP + 0x00` | R0 |
| `SP + 0x04` | R1 |
| `SP + 0x08` | R2 |
| `SP + 0x0C` | R3 |
| `SP + 0x10` | R12 |
| `SP + 0x14` | LR |
| `SP + 0x18` | PC |
| `SP + 0x1C` | xPSR |

The stacked PC helps identify the instruction associated with the fault.

##### HardFault Handler Example

```c
__attribute__((naked))
void HardFault_Handler(void)
{
    __asm volatile
    (
        "tst lr, #4        \n"
        "ite eq            \n"
        "mrseq r0, msp     \n"
        "mrsne r0, psp     \n"
        "mov r1, lr        \n"
        "b HardFault_Debug \n"
    );
}
```

```c
void HardFault_Debug(uint32_t *stack,
                     uint32_t exc_return)
{
    volatile uint32_t r0   = stack[0];
    volatile uint32_t r1   = stack[1];
    volatile uint32_t r2   = stack[2];
    volatile uint32_t r3   = stack[3];
    volatile uint32_t r12  = stack[4];
    volatile uint32_t lr   = stack[5];
    volatile uint32_t pc   = stack[6];
    volatile uint32_t xpsr = stack[7];

    volatile uint32_t cfsr = SCB->CFSR;
    volatile uint32_t hfsr = SCB->HFSR;
    volatile uint32_t bfar = SCB->BFAR;
    volatile uint32_t mmfar = SCB->MMFAR;

    while (1)
    {
        /* Inspect registers using debugger */
    }
}
```

This is a simplified Cortex-M3/M4-style debugging example assuming a valid basic stack frame. Production fault handlers must consider stack corruption, floating-point context, fault address validity and the required safety response.

##### Finding the Faulting Source Code

Suppose the captured PC is:

```text
PC = 0x080145A8
```

Using the matching firmware ELF file:

```bash
arm-none-eabi-addr2line -e firmware.elf -f -C 0x080145A8
```

Example output:

```text
Process_CAN_Message
can_driver.c:245
```

I would inspect the corresponding source code, assembly instructions, pointer values and calling context.

For imprecise bus faults, the stacked PC may not directly identify the instruction that originally caused the failure.

---

#### 7. Check RTOS Tasks, Deadlocks and Stack Overflow

If the ECU uses FreeRTOS, AUTOSAR OS or another RTOS, I would inspect the execution state of critical tasks.

##### Example Task Configuration

| Task | Priority | Period |
|---|---:|---:|
| Motor Control | 5 | 5 ms |
| Sensor Processing | 4 | 10 ms |
| CAN Communication | 3 | 20 ms |
| Diagnostics | 2 | 100 ms |
| Logging | 1 | 500 ms |

Suppose the Motor Control Task enters an infinite loop.

The CAN Communication Task may never receive CPU time.

Consequently, CAN transmission stops even though the MCU is still executing instructions.

##### A. Check Stack Usage

In FreeRTOS:

```c
UBaseType_t remaining_stack;

remaining_stack = uxTaskGetStackHighWaterMark(
                      CAN_Task_Handle);
```

The stack high-water mark indicates the minimum unused stack space observed since task creation, expressed in stack units, typically words in FreeRTOS.

A very low value may indicate insufficient stack allocation.

##### B. Enable Stack Overflow Detection

```c
#define configCHECK_FOR_STACK_OVERFLOW 2
```

```c
void vApplicationStackOverflowHook(
    TaskHandle_t task,
    char *task_name)
{
    Record_Stack_Fault(task_name);

    Enter_Safe_State();
}
```

Production implementations should use fault-recording mechanisms that remain safe when stack integrity is compromised.

##### C. Check Deadlock

Consider two tasks acquiring two mutexes in different orders.

<img src="/static/ecu-debug-deadlock.svg" style="width:100%;max-width:369px;height:auto" alt="Task A holds mutex 1 and waits for mutex 2 while task B holds mutex 2 and waits for mutex 1">

Neither task can continue execution.

If one of these tasks is responsible for CAN communication, the ECU may stop transmitting messages.

##### Additional RTOS Checks

- Task execution time.
- CPU utilization.
- Task starvation.
- Mutex ownership.
- Semaphore availability.
- Queue overflow.
- Interrupt nesting.
- Scheduler suspension.
- Critical section duration.
- Heap exhaustion.

---

#### 8. Check CAN Controller Error States

If the CPU is running normally but CAN communication has stopped, I would inspect the CAN controller's error status registers.

The CAN controller maintains two error counters.

- **TEC:** Transmit Error Counter.
- **REC:** Receive Error Counter.

##### CAN Error States

| State | Condition | Behavior |
|---|---|---|
| Error Active | TEC < 128 and REC < 128 | Normal communication |
| Error Passive | TEC or REC ≥ 128, TEC < 256 | Restricted error signaling |
| Bus-Off | TEC ≥ 256 | Normal bus participation disabled |

<img src="/static/ecu-debug-states.svg" style="width:100%;max-width:672px;height:auto" alt="Either counter reaching 128 triggers Error Passive. TEC reaching 256 leads to Bus-Off.">

##### STM32 bxCAN Example

```c
void CAN_Debug_Status(void)
{
    uint32_t esr = CAN1->ESR;

    uint8_t tec = (esr >> 16) & 0xFFU;
    uint8_t rec = (esr >> 24) & 0xFFU;
    uint8_t lec = (esr >> 4) & 0x07U;

    printf("TEC = %u\n", (unsigned)tec);
    printf("REC = %u\n", (unsigned)rec);
    printf("LEC = %u\n", (unsigned)lec);

    if (esr & CAN_ESR_BOFF)
    {
        printf("CAN Bus-Off\n");
    }
    else if (esr & CAN_ESR_EPVF)
    {
        printf("CAN Error Passive\n");
    }
    else
    {
        printf("CAN Error Active\n");
    }
}
```

The dedicated Bus-Off flag is important because the visible TEC register may not represent the protocol-level value of 256.

##### Last Error Code Analysis

| LEC | Error | Possible Cause |
|---|---|---|
| `000` | No Error | No currently recorded error |
| `001` | Stuff Error | Incorrect bit timing or noise |
| `010` | Form Error | Invalid frame format or signal disturbance |
| `011` | ACK Error | No acknowledging receiver |
| `100` | Bit Recessive Error | Unexpected dominant bus level |
| `101` | Bit Dominant Error | Expected dominant level missing |
| `110` | CRC Error | Frame corruption or signal integrity problem |
| `111` | Software-set value | Register monitoring mechanism |

For STM32 FDCAN or Bosch M_CAN-based controllers, I would inspect registers such as:

- `PSR` — Protocol Status Register.
- `ECR` — Error Counter Register.
- `IR` — Interrupt Register.
- `CCCR` — Core Control Register.

---

#### 9. Check CAN Physical Layer

If TEC or REC is continuously increasing, I would investigate the physical CAN network.

##### A. Check Termination Resistance

A conventional high-speed CAN network requires a 120 Ω termination resistor at each physical end.

<img src="/static/ecu-debug-termination.svg" style="width:100%;max-width:780px;height:auto" alt="The CAN bus has a 120 ohm terminator at each physical end">

With the network powered down and isolated appropriately, measure the resistance between CAN_H and CAN_L.

R = (120 × 120) / (120 + 120)

**R = 60 Ω**

##### Resistance Interpretation

| Measured Resistance | Possible Condition |
|---|---|
| Approximately 60 Ω | Two 120 Ω terminators |
| Approximately 120 Ω | One terminator missing or disconnected |
| Approximately 40 Ω | Three 120 Ω terminators |
| Near 0 Ω | Possible CAN_H to CAN_L short |
| Very high resistance | Open circuit or missing termination |

These interpretations assume a [conventional passive termination arrangement](https://www.ni.com/en/support/documentation/supplemental/09/can-physical-layer-and-termination-guide.html).

##### B. Check CAN Voltage Levels

Typical high-speed CAN voltage levels are:

| CAN State | CAN_H | CAN_L | Differential Voltage |
|---|---:|---:|---:|
| Recessive | 2.5 V | 2.5 V | 0 V |
| Dominant | 3.5 V | 1.5 V | 2 V |

Actual voltage levels depend on the transceiver, supply and operating conditions.

##### C. Check CAN Signal Integrity

Using an oscilloscope, I would check:

- Signal ringing.
- Overshoot and undershoot.
- Slow rise and fall times.
- Electrical noise.
- Ground potential differences.
- Reflections caused by incorrect termination.
- Excessive stub length.
- CAN_H or CAN_L short circuits.
- Bus stuck in the dominant state.

---

#### 10. Check CAN Transceiver TXD and RXD Signals

The CAN controller and CAN transceiver are separate hardware components.

<img src="/static/ecu-debug-transceiver.svg" style="width:100%;max-width:279px;height:auto" alt="MCU application, driver and CAN controller connect via TXD and RXD to the CAN transceiver and bus">

I would monitor [TXD, RXD, CAN_H and CAN_L simultaneously](https://www.ti.com/lit/an/slyt529/slyt529.pdf#page=4) to determine where communication is failing.

| Observation | Possible Problem |
|---|---|
| TXD toggles but CAN_H/CAN_L do not change | Transceiver disabled, unpowered or faulty |
| CAN_H/CAN_L show activity but RXD remains constant | Transceiver configuration or hardware issue |
| RXD toggles but MCU receives no frames | CAN controller, filter, timing or interrupt issue |
| TXD remains idle despite requested transmission | Driver, controller mode or pending transmission issue |
| TXD permanently dominant | MCU pin configuration or controller fault |
| CAN bus permanently dominant while TXD is recessive | Wiring fault or another faulty transceiver |

##### Check Transceiver Control Pins

- `EN` — Enable pin.
- `STB` — Standby pin.
- `INH` — Inhibit output.
- `VCC` — Transceiver supply.
- `VIO` — Digital interface supply.
- `WAKE` — Wake-up input.

A transceiver accidentally entering standby mode can stop CAN communication even when application software continues running.

---

#### 11. Check CAN Bit Timing Configuration

Incorrect CAN bit timing can result in intermittent communication failures, especially under temperature variation or oscillator drift.

##### CAN Bit Timing Parameters

- CAN peripheral clock frequency.
- Baud rate prescaler.
- Synchronization Segment.
- Time Segment 1.
- Time Segment 2.
- Synchronization Jump Width (SJW).
- Sample point.

##### CAN Baud Rate Formula

BaudRate = f<sub>CAN</sub> / (Prescaler × (1 + TSEG1 + TSEG2))

Suppose:

- CAN clock = 42 MHz.
- Prescaler = 6.
- TSEG1 = 11.
- TSEG2 = 2.

BaudRate = 42,000,000 / (6 × (1 + 11 + 2))

**BaudRate = 500 Kbps**

##### Sample Point Calculation

SamplePoint = (1 + TSEG1) / (1 + TSEG1 + TSEG2) × 100

= (12 / 14) × 100

**SamplePoint = 85.71%**

I would verify the actual CAN peripheral clock rather than relying solely on the configured clock value.

For CAN FD, I would independently verify nominal-phase and data-phase bit timing.

---

#### 12. Check CAN Driver, Interrupts and Message Buffers

If the physical layer is working correctly, the next step is to investigate the CAN software driver.

##### CAN Transmission Flow

<img src="/static/ecu-debug-transmit.svg" style="width:100%;max-width:475px;height:auto" alt="Trace transmission from the task through the queue and mailbox to the bus and back through the completion interrupt">

I would instrument each stage to determine where the message stops progressing.

##### Important Checks

- Is the application calling the transmission API?
- Is the CAN transmit function returning success?
- Are all transmit mailboxes occupied?
- Is the software transmit queue full?
- Is the CAN controller in initialization mode?
- Is automatic retransmission enabled?
- Is the transmission completion interrupt executing?
- Is the reception FIFO overflowing?
- Are acceptance filters configured correctly?
- Are interrupt priorities configured correctly?
- Are interrupts accidentally disabled?

##### Example — TX Mailbox Exhaustion

```c
if (HAL_CAN_GetTxMailboxesFreeLevel(&hcan1) == 0U)
{
    Record_Error(CAN_TX_MAILBOX_FULL);
}
```

Suppose the application continues requesting transmission, but messages cannot complete because of communication errors.

All hardware mailboxes may remain occupied.

Subsequent transmission requests fail, making it appear that CAN communication has stopped.

##### Add Diagnostic Counters

```c
typedef struct
{
    uint32_t tx_requests;
    uint32_t tx_accepted;
    uint32_t tx_completed;
    uint32_t tx_failed;
    uint32_t rx_received;
    uint32_t rx_overflow;
    uint32_t bus_off_count;
    uint32_t error_interrupts;

} CAN_DebugStats;
```

Example captured statistics:

| Counter | Value |
|---|---:|
| TX requests | 10,000 |
| TX accepted | 9,503 |
| TX completed | 9,500 |
| TX failed | 497 |
| Pending transmissions | 3 |
| RX received | 15,000 |
| Bus-Off count | 1 |

These statistics help distinguish transmission failures from application scheduling problems.

Shared counters accessed from interrupts and tasks require appropriate synchronization.

---

#### 13. Check Interrupt Handling and Interrupt Storms

An incorrectly implemented interrupt handler can keep the processor continuously servicing interrupts.

##### Example

```c
void Peripheral_IRQHandler(void)
{
    Process_Event();

    /* Interrupt source not cleared */
}
```

If the interrupt source remains asserted, the processor may repeatedly enter the ISR.

Consequently:

- Application tasks stop executing.
- CAN tasks miss deadlines.
- Lower-priority interrupts are delayed.
- Watchdog servicing fails.
- ECU resets.

<img src="/static/ecu-debug-storm.svg" style="width:100%;max-width:378px;height:auto" alt="An uncleared interrupt repeatedly invokes the ISR, starving tasks and causing watchdog reset">

##### Debugging Method

I would check:

- NVIC pending interrupts.
- Active interrupt status.
- Peripheral interrupt flags.
- Interrupt execution frequency.
- Interrupt execution duration.
- Interrupt priority configuration.
- `PRIMASK`, `BASEPRI` and `FAULTMASK` on supported Cortex-M cores.

A GPIO toggle at ISR entry and exit can help measure execution duration and frequency.

---

#### 14. Check AUTOSAR Communication Stack

If the ECU uses AUTOSAR Classic, I would identify whether the problem occurs inside the application, communication stack, CAN driver or network management.

##### AUTOSAR CAN Transmission Architecture

<img src="/static/ecu-debug-autosar.svg" style="width:100%;max-width:246px;height:auto" alt="AUTOSAR transmission path through RTE, COM, PduR, CanIf, MCAL and CAN hardware">

##### Module-Level Debugging

| AUTOSAR Module | What to Check |
|---|---|
| SWC | Is the application runnable executing? |
| RTE | Is application data being transferred? |
| COM | Are transmission modes and I-PDU groups enabled? |
| PduR | Is the correct PDU routing path enabled? |
| CanIf | Is the PDU mode online? |
| CAN Driver | Is the controller started and accepting messages? |
| CanSM | Is Bus-Off recovery active? |
| ComM | Is full communication requested? |
| CanNm | Has the network entered sleep? |
| CanTrcv | Is the transceiver in normal mode? |
| EcuM | Is the ECU preparing for sleep or shutdown? |
| BswM | Has a mode transition disabled communication? |
| WdgM | Has software supervision failed? |
| DEM | Are diagnostic events being recorded? |

##### Important Function Breakpoints

Depending on the AUTOSAR implementation, I would trace functions such as:

```c
Com_SendSignal();

PduR_ComTransmit();

CanIf_Transmit();

Can_Write();

CanIf_TxConfirmation();

CanIf_RxIndication();

CanIf_ControllerBusOff();

CanSM_ControllerBusOff();
```

These are representative API names.

##### Example

Suppose:

- `Com_SendSignal()` executes successfully.
- `CanIf_Transmit()` executes.
- `Can_Write()` returns `CAN_BUSY`.
- `CanIf_TxConfirmation()` never occurs.

I would investigate the hardware transmission objects, pending messages, CAN controller status and interrupt handling.

[CanSM](https://www.autosar.org/fileadmin/standards/R26-11/CP/AUTOSAR_CP_SWS_CANStateManager.pdf#page=59) also provides configurable Bus-Off recovery handling that should be inspected before concluding that the CAN driver has failed.

---

#### 15. Check ECU Power Management and Sleep Mode

An ECU may stop communicating because it has unintentionally entered a low-power state.

##### Possible Causes

- Ignition signal incorrectly detected as OFF.
- Incorrect network management timeout.
- Missing CAN NM messages.
- Application communication request released unexpectedly.
- Transceiver switched to standby.
- MCU entered deep sleep.
- PMIC disabled a required supply.
- Wake-up event validation failed.

##### Example

<img src="/static/ecu-debug-power.svg" style="width:100%;max-width:367px;height:auto" alt="A temporary ignition signal drop leads to unintended network sleep and transceiver standby">

I would correlate the failure timestamp with:

- KL15 ignition voltage.
- KL30 battery voltage.
- PMIC status.
- MCU power state.
- CAN transceiver operating mode.
- AUTOSAR communication state.

---

#### 16. Use CANoe, CANalyzer or SocketCAN for Debugging

##### A. Vector CANoe / CANalyzer

I would capture a CAN trace and inspect:

- Last transmitted CAN frame.
- Message cycle times.
- Missing periodic messages.
- Error frames.
- Bus load.
- Network management messages.
- Diagnostic communication.
- Message counters.
- Unexpected ECU startup messages.

##### Example CAN Trace

Suppose CAN ID `0x100` is transmitted every 10 ms.

| Timestamp | CAN ID | Description |
|---|---|---|
| 1.000 s | `0x100` | Normal transmission |
| 1.010 s | `0x100` | Normal transmission |
| 1.020 s | `0x100` | Normal transmission |
| 1.030 s | Error | Communication error |
| 1.031 s | Error | Communication error |
| 1.032 s | Error | Communication error |
| 1.040 s | — | Expected message missing |
| 1.500 s | `0x700` | Example ECU startup message |
| 1.600 s | `0x100` | Communication resumed |

This trace suggests a possible ECU restart following communication errors. I would confirm it using reset registers and boot counters.

##### B. Linux SocketCAN

Display CAN controller status and statistics:

```bash
ip -details -statistics link show can0
```

Example output:

```text
can state ERROR-PASSIVE
berr-counter tx 160 rx 5
bitrate 500000
```

Capture all CAN messages:

```bash
candump -t a can0
```

Capture normal frames and reported CAN errors:

```bash
candump -t a -e -d 'can0,0:0,#FFFFFFFF'
```

Capture a particular standard CAN identifier:

```bash
candump -t a can0,100:7FF
```

[Linux SocketCAN](https://www.kernel.org/doc/html/latest/networking/can.html) supports CAN error reporting, controller statistics and Bus-Off recovery management. [Error visibility](https://dyn.manpages.debian.org/trixie/can-utils/candump.1.en.html) depends on the adapter and driver configuration.

**Important:** The TEC and REC displayed by SocketCAN belong to the local CAN controller. They do not directly reveal the error counters of a remote ECU.

---

#### 17. Implement Persistent Crash Logging

Random failures may occur after several hours or days, making them difficult to reproduce with a debugger connected.

I would implement persistent crash logging to capture the ECU's last known state.

##### Crash Log Structure

```c
typedef struct
{
    uint32_t magic;
    uint32_t reset_count;
    uint32_t reset_reason;

    uint32_t last_task_id;
    uint32_t last_checkpoint;

    uint32_t fault_pc;
    uint32_t fault_lr;

    uint32_t cfsr;
    uint32_t hfsr;

    uint32_t can_esr;
    uint32_t can_tec;
    uint32_t can_rec;

    uint32_t timestamp;
    uint32_t crc;

} ECU_CrashLog;
```

##### Store in Retained RAM

```c
__attribute__((section(".noinit")))
volatile ECU_CrashLog crash_log;
```

A `.noinit` section can preserve debugging information across supported warm resets when configured correctly in the linker script and startup code.

It does not inherently preserve data across complete power loss.

##### Add Software Checkpoints

```c
#define CP_SENSOR_START   0x01
#define CP_SENSOR_END     0x02
#define CP_CAN_START      0x03
#define CP_CAN_END        0x04
#define CP_CONTROL_START  0x05
#define CP_CONTROL_END    0x06
```

```c
void Application_Task(void)
{
    crash_log.last_checkpoint = CP_SENSOR_START;

    Read_Sensors();

    crash_log.last_checkpoint = CP_SENSOR_END;

    crash_log.last_checkpoint = CP_CAN_START;

    CAN_Process();

    crash_log.last_checkpoint = CP_CAN_END;

    crash_log.last_checkpoint = CP_CONTROL_START;

    Execute_Control_Algorithm();

    crash_log.last_checkpoint = CP_CONTROL_END;
}
```

Suppose the ECU resets and the following information is recovered.

```text
Reset Reason    : Watchdog
Last Checkpoint : 0x03
CAN TEC         : 0
CAN REC         : 0
```

This indicates that the last recorded execution point was the beginning of `CAN_Process()`.

I would investigate that function and any interrupts or tasks that could have interrupted its execution.

##### Alternative Storage Options

- Backup SRAM.
- Retention RAM.
- RTC backup registers.
- EEPROM.
- FRAM.
- Dedicated non-volatile crash storage.
- AUTOSAR DEM event memory.

Crash logging should minimize execution overhead and avoid unsafe flash operations during fault handling.

---

#### 18. Debug Using Lauterbach TRACE32

For intermittent failures, hardware trace is particularly useful because conventional breakpoints may change software timing.

Using TRACE32, depending on the MCU's debug and trace capabilities, I would investigate:

- CPU register contents.
- Program counter.
- Call stack.
- Task execution history.
- Interrupt execution.
- Memory corruption.
- Peripheral registers.
- Watchdog servicing sequence.
- Execution before a processor exception.

##### Important Debugging Techniques

| Technique | Purpose |
|---|---|
| Instruction trace | Identify execution before failure |
| Data watchpoint | Detect unexpected memory writes |
| Conditional breakpoint | Stop execution when a specific condition occurs |
| Reset catch | Inspect MCU state during startup |
| Exception catch | Detect processor faults |
| RTOS awareness | Inspect tasks, mutexes and scheduling |
| Timing analysis | Identify execution deadline violations |
| Non-intrusive trace | Investigate timing-sensitive failures |

##### Example — Memory Corruption

Suppose the following variable unexpectedly changes.

```c
uint32_t can_state = CAN_RUNNING;
```

During the failure:

```c
can_state = CAN_STOPPED;
```

I would configure a hardware write watchpoint on `can_state`.

When a supported CPU write modifies this location, the debugger can identify the responsible instruction and calling context.

DMA-originated writes may require separate bus tracing or DMA instrumentation.

---

#### 19. Practical Debugging Scenario — ECU Randomly Resets Under High CAN Load

##### Problem Statement

An automotive ECU operates normally for several hours but randomly resets when CAN traffic increases.

##### Observations

| Parameter | Observation |
|---|---|
| MCU supply | Stable |
| RESET cause | Independent watchdog |
| CAN TEC | 0 |
| CAN REC | 0 |
| CAN bus load | 95% |
| CPU utilization | 99% |
| CAN RX interrupt frequency | Very high |
| Watchdog task | Missing execution deadlines |

##### Root Cause Investigation

The CAN receive interrupt handler performs excessive processing.

```c
void CAN_RX_IRQHandler(void)
{
    Read_CAN_Message();

    Decode_CAN_Message();

    Process_Application_Data();

    Update_Diagnostics();

    Send_Response();
}
```

Under high CAN traffic, the processor spends most of its time executing the CAN interrupt handler.

The watchdog supervisor task does not receive sufficient CPU time.

<img src="/static/ecu-debug-load.svg" style="width:100%;max-width:347px;height:auto" alt="High CAN load and heavy interrupt processing starve the watchdog task and reset the ECU">

##### Improved Implementation

Keep the ISR short and defer processing to an RTOS task.

```c
void CAN_RX_IRQHandler(void)
{
    CAN_Message msg;

    BaseType_t task_woken = pdFALSE;

    Read_CAN_Message(&msg);

    if (xQueueSendFromISR(can_queue,
                          &msg,
                          &task_woken) != pdPASS)
    {
        Record_CAN_Queue_Overflow();
    }

    portYIELD_FROM_ISR(task_woken);
}
```

##### CAN Processing Task

```c
void CAN_Processing_Task(void *arg)
{
    CAN_Message msg;

    while (1)
    {
        if (xQueueReceive(can_queue,
                          &msg,
                          portMAX_DELAY) == pdPASS)
        {
            Decode_CAN_Message(&msg);

            Process_Application_Data(&msg);

            Update_Diagnostics();
        }
    }
}
```

Additional improvements include:

- Configure hardware acceptance filters.
- Reduce unnecessary interrupt generation.
- Optimize CAN message processing.
- Configure appropriate task priorities.
- Monitor queue utilization.
- Define an overload-handling strategy.
- Verify worst-case execution time.
- Ensure critical tasks remain schedulable.

The actual ISR must also follow the controller's interrupt-clearing requirements and FreeRTOS interrupt-priority restrictions.

---

#### 20. Practical Debugging Scenario — ECU Stops Communicating but Does Not Reset

##### Problem Statement

An ECU stops transmitting CAN messages after approximately 30 minutes. Restarting the ECU restores communication temporarily.

##### Observations

| Parameter | Observation |
|---|---|
| Reset counter | Unchanged |
| Application heartbeat | Running |
| CPU utilization | Normal |
| CAN Bus-Off flag | Set |
| CAN error history | Repeated bit errors |
| Termination resistance | 120 Ω |
| Oscilloscope | Signal reflections visible |

##### Root Cause

One of the two CAN termination resistors is missing or disconnected.

Signal reflections cause communication errors under certain traffic and electrical conditions.

Repeated transmission errors increase TEC until the controller enters Bus-Off.

<img src="/static/ecu-debug-missing.svg" style="width:100%;max-width:331px;height:auto" alt="Missing termination causes reflections, repeated errors and eventually Bus-Off">

##### Solution

- Restore the correct termination.
- Verify approximately 60 Ω across the powered-down network.
- Verify signal integrity using an oscilloscope.
- Confirm bit timing configuration.
- Verify Bus-Off recovery.
- Repeat testing under high network load and temperature variation.

Both practical scenarios are illustrative examples of root cause analysis.

---

#### 21. Tools Used for ECU Debugging

| Tool | Purpose |
|---|---|
| Lauterbach TRACE32 | MCU debugging and execution trace |
| J-Link | Register, memory and firmware debugging |
| ST-Link | STM32 debugging |
| Oscilloscope | Voltage drops, reset signals and CAN waveforms |
| Logic Analyzer | Digital signal and timing analysis |
| Vector CANoe | ECU simulation, diagnostics and network analysis |
| Vector CANalyzer | CAN traffic monitoring and analysis |
| PCAN-View | CAN communication monitoring |
| SocketCAN | Linux CAN debugging |
| Multimeter | Resistance and supply measurements |
| Programmable Power Supply | Controlled voltage variation |
| Thermal Chamber | Temperature-dependent failure analysis |
| RTOS Trace Tools | Task scheduling and execution analysis |

---

#### 22. How Would You Verify the Fix?

After identifying and correcting the root cause, I would perform regression and stress testing on an appropriate bench or HIL setup.

- High CAN bus load testing.
- Long-duration endurance testing.
- Repeated ignition ON/OFF cycles.
- Cold and warm reset testing.
- Sleep and wake-up testing.
- Temperature variation testing.
- Supply voltage variation within the test specification.
- Communication interruption and recovery testing.
- Watchdog supervision testing.
- Memory usage and stack monitoring.
- Bus-Off recovery testing.
- Fault injection testing under controlled conditions.

The objective is to reproduce the original failure conditions and demonstrate that the correction resolves the problem without introducing new failures.

---

#### Short Interview Answer

If an automotive ECU randomly resets or stops communicating over CAN, I would follow this debugging approach:

1. **Identify the failure** — Determine whether the ECU is resetting, hanging or experiencing only a CAN communication failure.
2. **Check reset registers** — Identify watchdog, brownout, software or external reset.
3. **Verify power supply** — Monitor MCU voltage, PMIC outputs and RESET pin using an oscilloscope.
4. **Check software execution** — Investigate HardFault, stack overflow, deadlock, memory corruption and interrupt storms.
5. **Check CAN error registers** — Analyze TEC, REC, LEC and Bus-Off status.
6. **Verify the physical layer** — Check termination resistance, CAN_H, CAN_L, TXD, RXD and bit timing.
7. **Check the communication stack** — Inspect transmit queues, interrupts, CAN drivers and AUTOSAR modules.
8. **Check power management** — Verify ignition status, network management and transceiver sleep mode.
9. **Capture failure evidence** — Use TRACE32, CANoe, persistent crash logs and software checkpoints.
10. **Verify the fix** — Perform stress, regression and endurance testing.

My primary objective would be to correlate **reset history, software execution, CAN traffic and electrical signals using a common timestamp** to identify the actual root cause of the failure.
