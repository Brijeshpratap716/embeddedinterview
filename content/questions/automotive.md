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
