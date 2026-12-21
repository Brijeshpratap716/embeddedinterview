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
