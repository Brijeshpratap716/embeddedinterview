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
