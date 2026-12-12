---
slug: cpp-embedded
title: C++ for Embedded
icon: ➕
level: Intermediate
order: 14
desc: Classes, virtual functions and vtables, CRTP, RAII, move semantics, templates, constexpr, smart pointers, placement new, extern "C", std::array/span, and which C++ features are safe on a microcontroller.
---
More firmware teams now use a subset of modern C++ (C++17/20) on Cortex-M. Interviewers want to know which features are free, which cost RAM, flash or determinism, and how you would keep a codebase safe. Each answer gives the short version, then code and follow-ups.

### Explain encapsulation, abstraction, inheritance and polymorphism with embedded system use cases. {E}

Encapsulation, abstraction, inheritance and polymorphism are the four fundamental pillars of **Object-Oriented Programming (OOP)** in C++.

In embedded systems, these concepts help develop modular, reusable, maintainable and hardware-independent software for device drivers, firmware, hardware abstraction layers (HALs), communication protocols and application development.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 219" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Four pillars of object-oriented programming"><rect x="65" y="5" width="210" height="38" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="29" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Object-Oriented Programming</text><path d="M170 43 V57 H84 V73 M170 57 H256 V73 M170 57 V144 H84 V157 M170 144 H256 V157" stroke="currentColor" fill="none" opacity=".4"/><rect x="5" y="73" width="158" height="55" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="84" y="94" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Encapsulation</text><text x="84" y="113" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Protect internal data</text><rect x="177" y="73" width="158" height="55" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="256" y="94" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Abstraction</text><text x="256" y="113" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Hide implementation</text><rect x="5" y="157" width="158" height="55" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="84" y="178" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Inheritance</text><text x="84" y="197" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Reuse and extend</text><rect x="177" y="157" width="158" height="55" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="256" y="178" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Polymorphism</text><text x="256" y="197" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Multiple behaviors</text></svg>

## 1. Encapsulation

**Encapsulation is the process of combining data and functions into a single unit (class) and restricting direct access to internal data.**

It is implemented using access specifiers:

| Access specifier | Accessibility |
|---|---|
| `public` | Accessible from outside the class |
| `private` | Accessible by the class's members and friends |
| `protected` | Accessible by the class, derived classes and appropriate friends |

#### Embedded system use case: PWM motor controller

Consider a motor controller where PWM duty cycle must remain between 0% and 100%.

Allowing external software to directly modify the duty cycle could introduce invalid configurations.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 230" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Encapsulation in a motor controller"><rect x="75" y="5" width="190" height="32" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="25" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Application</text><path d="M170 37 V65 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><rect x="20" y="65" width="300" height="159" rx="7" fill="#3b82f6" fill-opacity=".04" stroke="#3b82f6"/><text x="170" y="84" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">MotorController Class</text><rect x="35" y="94" width="270" height="43" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="110" text-anchor="middle" font-size="10" font-weight="400" fill="#0d9488">PUBLIC INTERFACE</text><text x="170" y="126" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">setDutyCycle() / getDutyCycle()</text><path d="M170 137 V151" stroke="currentColor" fill="none" /><rect x="35" y="151" width="270" height="58" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="167" text-anchor="middle" font-size="10" font-weight="400" fill="#d97706">PRIVATE IMPLEMENTATION</text><text x="170" y="184" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Duty cycle and validation</text><text x="170" y="198" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">PWM register configuration</text></svg>

#### C++ implementation

```cpp
#include <iostream>

class MotorController {
private:
	int duty_cycle = 0;

	void updatePWM()
	{
		// Configure hardware PWM registers
		// using the validated duty cycle.
	}

public:
	bool setDutyCycle(int duty)
	{
		// Validate input
		if (duty < 0 || duty > 100)
			return false;

		duty_cycle = duty;

		updatePWM();

		return true;
	}

	int getDutyCycle() const
	{
		return duty_cycle;
	}
};

int main()
{
	MotorController motor;

	motor.setDutyCycle(75);

	std::cout << motor.getDutyCycle() << "\n";

	if (!motor.setDutyCycle(150))
		std::cout << "Invalid duty cycle\n";

	std::cout << motor.getDutyCycle() << "\n";

	return 0;
}
```

**Output:**

```text
75
Invalid duty cycle
75
```

The application cannot directly modify the private variable:

```cpp
motor.duty_cycle = 150;  // Compilation error
```

It must use the public `setDutyCycle()` function, which validates the input before updating the internal state.

#### Advantages in embedded systems

- Prevents invalid hardware configurations.
- Protects internal driver state.
- Provides controlled access to hardware resources.
- Reduces unintended software modifications.
- Improves maintainability and debugging.

#### Other embedded use cases

| Use case | Encapsulated data |
|---|---|
| UART driver | Baud rate and internal buffers |
| SPI driver | Clock frequency and operating mode |
| Ring buffer | Head, tail and buffer capacity |
| Battery management | Voltage and charging state |
| DMA driver | Channel state and descriptors |
| Watchdog driver | Timeout and configuration state |

**Important:** C++ access specifiers provide language-level access control, not hardware memory protection or thread safety. Synchronization and hardware protection mechanisms must be implemented separately.

---

## 2. Abstraction

**Abstraction is the process of exposing only the essential functionality while hiding unnecessary implementation details.**

The application knows **what an operation does**, without needing to know **how it is implemented internally**.

#### Embedded system use case: GPIO hardware abstraction

Different microcontrollers have different GPIO registers, clock configurations and pin-control mechanisms.

However, application software should ideally use a common interface.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 282" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="GPIO hardware abstraction"><rect x="45" y="5" width="250" height="36" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="27" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Application Software</text><path d="M170 41 V60" stroke="currentColor" fill="none" /><rect x="20" y="60" width="300" height="60" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="81" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">GPIO Abstraction Interface</text><text x="170" y="103" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">write() / read() / configure()</text><path d="M170 120 V139 H56 V155 M170 139 V155 M170 139 H284 V155" stroke="currentColor" fill="none" /><rect x="5" y="155" width="102" height="48" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="56" y="174" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">STM32</text><text x="56" y="190" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">GPIO registers</text><path d="M56 203 V224" stroke="currentColor" fill="none" /><rect x="5" y="224" width="102" height="34" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="56" y="245" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Hardware</text><rect x="119" y="155" width="102" height="48" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="174" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">ESP32</text><text x="170" y="190" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">GPIO peripheral</text><path d="M170 203 V224" stroke="currentColor" fill="none" /><rect x="119" y="224" width="102" height="34" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="245" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Hardware</text><rect x="233" y="155" width="102" height="48" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="284" y="174" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NXP</text><text x="284" y="190" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">GPIO registers</text><path d="M284 203 V224" stroke="currentColor" fill="none" /><rect x="233" y="224" width="102" height="34" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="284" y="245" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Hardware</text><text x="170" y="276" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Same application interface, different implementations</text></svg>

#### C++ implementation

```cpp
class GPIO {
public:
	virtual void write(bool state) = 0;
	virtual bool read() const = 0;

	virtual ~GPIO() = default;
};
```

The above class defines a common GPIO interface using pure virtual functions.

Now implement a hardware-specific GPIO driver.

```cpp
#include <stdint.h>

class STM32GPIO : public GPIO {
private:
	volatile uint32_t *bsrr;
	volatile uint32_t *idr;
	uint32_t pin_mask;

public:
	STM32GPIO(volatile uint32_t *set_reset_reg,
	          volatile uint32_t *input_reg,
	          uint32_t mask)
		: bsrr(set_reset_reg),
		  idr(input_reg),
		  pin_mask(mask)
	{
	}

	void write(bool state) override
	{
		if (state)
			*bsrr = pin_mask;
		else
			*bsrr = pin_mask << 16;
	}

	bool read() const override
	{
		return (*idr & pin_mask) != 0;
	}
};
```

This example uses the STM32 GPIO bit set/reset register (BSRR) and input data register (IDR).

It assumes the GPIO clock and pin configuration have already been initialized and that a valid GPIO pin mask is supplied.

#### Application code

```cpp
void turnOnLED(GPIO &gpio)
{
	gpio.write(true);
}

void turnOffLED(GPIO &gpio)
{
	gpio.write(false);
}
```

The application does not need to know:

- GPIO register addresses.
- Register bit positions.
- Hardware-specific register operations.
- Which microcontroller is being used.

The hardware-specific implementation handles these details.

#### Advantages in embedded systems

- Hardware-independent application development.
- Easier migration between microcontrollers.
- Separation of application and driver layers.
- Easier unit testing using mock drivers.
- Reduced software complexity.

#### Other embedded use cases

| Abstraction interface | Hidden implementation |
|---|---|
| `UART.send()` | UART registers and FIFO handling |
| `I2C.read()` | START, address, ACK and STOP conditions |
| `SPI.transfer()` | Clock generation and data shifting |
| `Flash.erase()` | Flash controller commands |
| `Display.show()` | Framebuffer and display controller configuration |
| `Storage.read()` | SD card, eMMC or flash operations |

Abstraction does not necessarily require virtual functions. It can also be implemented using ordinary classes, templates, functions and hardware abstraction APIs.

---

## 3. Inheritance

**Inheritance allows a derived class to acquire and extend the properties and behavior of an existing base class.**

It promotes code reuse and establishes relationships between related software components.

#### Embedded system use case: Common sensor driver interface

An embedded system may contain several types of sensors:

- Temperature sensor.
- Pressure sensor.
- Humidity sensor.
- Accelerometer.

All sensors require some common operations, such as initialization and reading data, but their hardware implementations differ.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 228" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Common sensor driver inheritance"><rect x="75" y="5" width="190" height="76" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="24" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Sensor — Base Class</text><path d="M75 32 H265" stroke="#8b5cf6" fill="none" opacity=".4"/><text x="170" y="47" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">init()</text><text x="170" y="61" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">read()</text><text x="170" y="74" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Common driver interface</text><path d="M170 81 V106 H56 V128 M170 106 V128 M170 106 H284 V128" stroke="currentColor" fill="none" /><rect x="5" y="128" width="102" height="71" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="56" y="145" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Temperature</text><text x="56" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Sensor</text><path d="M5 166 h102" stroke="#3b82f6" fill="none" opacity=".4"/><text x="56" y="180" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">init()</text><text x="56" y="193" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">read()</text><rect x="119" y="128" width="102" height="71" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="145" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Pressure</text><text x="170" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Sensor</text><path d="M119 166 h102" stroke="#3b82f6" fill="none" opacity=".4"/><text x="170" y="180" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">init()</text><text x="170" y="193" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">read()</text><rect x="233" y="128" width="102" height="71" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="284" y="145" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Humidity</text><text x="284" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Sensor</text><path d="M233 166 h102" stroke="#3b82f6" fill="none" opacity=".4"/><text x="284" y="180" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">init()</text><text x="284" y="193" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">read()</text><text x="170" y="220" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Derived classes inherit the common interface</text></svg>

#### C++ implementation

```cpp
#include <iostream>

class Sensor {
protected:
	bool initialized = false;

public:
	bool isInitialized() const
	{
		return initialized;
	}

	virtual bool init() = 0;
	virtual float read() = 0;

	virtual ~Sensor() = default;
};

class TemperatureSensor : public Sensor {
public:
	bool init() override
	{
		// Initialize temperature sensor hardware
		initialized = true;

		return true;
	}

	float read() override
	{
		// Read temperature from hardware
		return 28.5f;
	}
};

class PressureSensor : public Sensor {
public:
	bool init() override
	{
		// Initialize pressure sensor hardware
		initialized = true;

		return true;
	}

	float read() override
	{
		// Read pressure from hardware
		return 1013.25f;
	}
};

int main()
{
	TemperatureSensor temp;
	PressureSensor pressure;

	if (temp.init())
		std::cout << temp.read() << " C\n";

	if (pressure.init())
		std::cout << pressure.read() << " hPa\n";

	return 0;
}
```

**Output:**

```text
28.5 C
1013.25 hPa
```

Both derived classes inherit:

- The `initialized` member.
- The `isInitialized()` function.
- The common sensor interface.

Each derived class provides its own hardware-specific implementation.

The sensor readings in this example are illustrative values rather than measurements from physical hardware.

#### Types of inheritance

| Type | Description |
|---|---|
| Single | One derived class inherits from one base class |
| Multiple | One derived class inherits from multiple base classes |
| Multilevel | A class inherits from another derived class |
| Hierarchical | Multiple derived classes inherit from one base class |
| Hybrid | Combination of different inheritance types |

#### Inheritance access specifiers

| Base member | Public inheritance | Protected inheritance | Private inheritance |
|---|---|---|---|
| Public | Public | Protected | Private |
| Protected | Protected | Protected | Private |
| Private | Not directly accessible | Not directly accessible | Not directly accessible |

#### Advantages in embedded systems

- Common interfaces across multiple device drivers.
- Reuse of initialization and validation logic.
- Easier addition of new hardware devices.
- Reduced code duplication.
- Modular firmware architecture.

#### Limitations

Deep inheritance hierarchies can make embedded software harder to maintain and analyze.

Inheritance should primarily represent an **IS-A relationship**.

For example:

```text
TemperatureSensor IS-A Sensor
PressureSensor    IS-A Sensor
```

For a **HAS-A relationship**, composition is generally more appropriate.

```text
TemperatureSensor HAS-A I2CInterface
```

A temperature sensor uses an I2C controller, but it is not itself an I2C controller.

---

## 4. Polymorphism

**Polymorphism means one interface can represent multiple implementations or behaviors.**

In C++, polymorphism is primarily divided into two categories.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 184" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Compile-time and runtime polymorphism"><rect x="85" y="5" width="170" height="35" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="27" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Polymorphism</text><path d="M170 40 V57 H84 V72 M170 57 H256 V72" stroke="currentColor" fill="none" /><rect x="5" y="72" width="158" height="105" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="84" y="91" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Compile-time</text><text x="84" y="106" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Static polymorphism</text><path d="M15 114 h138" stroke="#3b82f6" fill="none" opacity=".4"/><text x="84" y="130" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Function overloading</text><text x="84" y="147" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Operator overloading</text><text x="84" y="164" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Templates / CRTP</text><rect x="177" y="72" width="158" height="105" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="256" y="91" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Run-time</text><text x="256" y="106" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Dynamic polymorphism</text><path d="M187 114 h138" stroke="#0d9488" fill="none" opacity=".4"/><text x="256" y="130" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Virtual functions</text><text x="256" y="147" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Function overriding</text><text x="256" y="164" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Dynamic dispatch</text></svg>

#### A. Compile-time polymorphism

The compiler determines which function or implementation to execute during compilation.

It can be implemented using:

- Function overloading.
- Operator overloading.
- Templates.
- CRTP (Curiously Recurring Template Pattern).

#### Embedded use case: UART data transmission

A UART driver may need to transmit a single byte, a string or a buffer.

```cpp
#include <stdint.h>
#include <stddef.h>

class UART {
public:
	void send(uint8_t data)
	{
		// Transmit a single byte
	}

	void send(const char *str)
	{
		// Transmit a null-terminated string
		while (*str)
			send(static_cast<uint8_t>(*str++));
	}

	void send(const uint8_t *buffer, size_t len)
	{
		// Transmit a data buffer
		for (size_t i = 0; i < len; i++)
			send(buffer[i]);
	}
};

int main()
{
	UART uart;

	uint8_t buffer[] = {0x10, 0x20, 0x30};

	uart.send(static_cast<uint8_t>(0x55));
	uart.send("Hello");
	uart.send(buffer, sizeof(buffer));

	return 0;
}
```

Although the function name is the same, the compiler selects the appropriate function based on its arguments.

```text
send(uint8_t)           → Single byte
send(const char *)      → String
send(uint8_t *, size_t) → Buffer
```

There is no virtual dispatch overhead for these overloaded calls.

#### Time and space complexity

For transmitting N bytes:

- Time complexity: O(N), excluding hardware-specific transmission delays.
- Auxiliary space complexity: O(1).

#### B. Runtime polymorphism

Runtime polymorphism allows the appropriate function implementation to be selected according to the actual object type at runtime.

It is commonly implemented using virtual functions and base-class pointers or references.

#### Embedded use case: Different communication interfaces

Suppose an application can communicate using UART, SPI or I2C.

The communication mechanism may be selected during system initialization according to board configuration.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 254" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Runtime selection of communication interface"><rect x="45" y="5" width="250" height="37" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="28" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Application: interface.send()</text><path d="M170 42 V61" stroke="currentColor" fill="none" /><rect x="45" y="61" width="250" height="49" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="80" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Communication Interface</text><text x="170" y="98" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">virtual send()</text><path d="M170 110 V132 H56 V151 M170 132 V151 M170 132 H284 V151" stroke="currentColor" fill="none" /><rect x="5" y="151" width="102" height="51" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="56" y="171" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">UART</text><text x="56" y="188" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">UART::send()</text><rect x="119" y="151" width="102" height="51" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="171" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">SPI</text><text x="170" y="188" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">SPI::send()</text><rect x="233" y="151" width="102" height="51" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="284" y="171" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">I2C</text><text x="284" y="188" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">I2C::send()</text><text x="170" y="226" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Actual object determines the implementation</text><text x="170" y="242" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Selected at runtime</text></svg>

#### C++ implementation

```cpp
#include <iostream>
#include <stdint.h>

class Communication {
public:
	virtual void send(uint8_t data) = 0;

	virtual ~Communication() = default;
};

class UART : public Communication {
public:
	void send(uint8_t data) override
	{
		// Hardware-specific UART transmission
		std::cout << "UART: " << (int)data << "\n";
	}
};

class SPI : public Communication {
public:
	void send(uint8_t data) override
	{
		// Hardware-specific SPI transmission
		std::cout << "SPI: " << (int)data << "\n";
	}
};

class I2C : public Communication {
public:
	void send(uint8_t data) override
	{
		// Hardware-specific I2C transmission
		std::cout << "I2C: " << (int)data << "\n";
	}
};

void transmit(Communication &interface, uint8_t data)
{
	interface.send(data);
}

int main()
{
	UART uart;
	SPI spi;
	I2C i2c;

	transmit(uart, 100);
	transmit(spi, 100);
	transmit(i2c, 100);

	return 0;
}
```

**Output:**

```text
UART: 100
SPI: 100
I2C: 100
```

The same `transmit()` function invokes different driver implementations depending on the object passed to it.

No dynamic memory allocation is required in this example.

The protocol-specific hardware operations are represented by console output for demonstration.

#### How does runtime polymorphism work internally?

Most C++ compilers implement virtual functions using:

- **vtable:** Virtual function table.
- **vptr:** Virtual table pointer.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 288" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Typical virtual function dispatch implementation"><rect x="5" y="5" width="150" height="83" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="80" y="23" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">UART Object</text><rect x="15" y="34" width="130" height="20" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="80" y="48" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">vptr</text><rect x="15" y="59" width="130" height="20" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="73" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Object data (if any)</text><rect x="185" y="5" width="150" height="83" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="260" y="23" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">UART vtable</text><rect x="195" y="34" width="130" height="20" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="260" y="48" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">UART::send()</text><rect x="195" y="59" width="130" height="20" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="260" y="73" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Destructor entries</text><path d="M145 44 H195 m-4 -4 l4 4 l-4 4 M260 88 V113" stroke="currentColor" fill="none" /><rect x="185" y="113" width="150" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="260" y="136" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">UART::send() Code</text><rect x="20" y="172" width="300" height="26" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="189" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">1. Read object vptr</text><path d="M170 198 v9" stroke="currentColor" fill="none" /><rect x="20" y="207" width="300" height="26" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="224" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">2. Read function address from vtable</text><path d="M170 233 v9" stroke="currentColor" fill="none" /><rect x="20" y="242" width="300" height="26" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="259" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">3. Indirect function call</text></svg>

*Typical virtual function dispatch implementation. Exact object layout depends on the compiler and ABI.*

When a virtual function is called through a base-class reference or pointer, the generated code typically:

1. Reads the object's virtual table pointer.
2. Obtains the corresponding virtual function address.
3. Performs an indirect function call.
4. Executes the derived class implementation.

The compiler may eliminate virtual dispatch when it can determine the actual object type through an optimization known as **devirtualization**.

#### Runtime polymorphism overhead

| Resource | Potential overhead |
|---|---|
| RAM | Virtual table pointer within objects |
| Flash | Virtual function tables and associated code |
| CPU | Indirect function calls |
| Optimization | May restrict function inlining |
| Real-time execution | Can complicate worst-case execution time analysis |

For a typical simple polymorphic class:

| Architecture | Typical vptr size |
|---|---:|
| 32-bit ARM | 4 bytes |
| 64-bit ARM | 8 bytes |

Actual memory overhead depends on object layout, alignment, inheritance and the compiler ABI.

Virtual functions do not inherently require heap allocation, exceptions or RTTI.

---

## 5. Static polymorphism using templates in embedded systems

For performance-sensitive embedded applications, templates can be used to achieve polymorphic behavior without requiring virtual function dispatch.

#### Example: Hardware-independent LED driver

```cpp
#include <iostream>

class STM32GPIO {
public:
	void write(bool state)
	{
		// Configure STM32 GPIO registers
		std::cout << "STM32 GPIO: " << state << "\n";
	}
};

class ESP32GPIO {
public:
	void write(bool state)
	{
		// Configure ESP32 GPIO registers
		std::cout << "ESP32 GPIO: " << state << "\n";
	}
};

template <typename GPIOType>
class LED {
private:
	GPIOType &gpio;

public:
	explicit LED(GPIOType &pin) : gpio(pin)
	{
	}

	void on()
	{
		gpio.write(true);
	}

	void off()
	{
		gpio.write(false);
	}
};

int main()
{
	STM32GPIO stm32;
	ESP32GPIO esp32;

	LED<STM32GPIO> led1(stm32);
	LED<ESP32GPIO> led2(esp32);

	led1.on();
	led2.off();

	return 0;
}
```

**Output:**

```text
STM32 GPIO: 1
ESP32 GPIO: 0
```

Here, the compiler knows the GPIO type at compile time. No virtual function table is required for this implementation.

#### Compile-time vs runtime polymorphism

| Feature | Compile-time | Runtime |
|---|---|---|
| Binding | Early binding | Late binding |
| Implementation | Templates and overloading | Virtual functions |
| Function selection | Compile time | Runtime |
| Virtual table | Not required | Typically required |
| Function inlining | Generally easier | May require devirtualization |
| RAM overhead | No inherent vptr overhead | Potential vptr overhead |
| Flash usage | May increase due to template instantiation | Depends on implementation |
| Runtime flexibility | Limited | High |
| Embedded suitability | Performance-sensitive firmware | Configurable driver frameworks |

Templates can generate multiple versions of the same code for different data types, potentially increasing flash consumption. This is commonly known as **template code bloat**.

---

## 6. Complete embedded system example using all four OOP concepts

Consider an environmental monitoring system that supports different sensors through a common driver architecture.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 340" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Environmental monitoring using four OOP concepts"><rect x="25" y="5" width="290" height="40" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Environmental Monitoring Application</text><text x="170" y="36" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Polymorphism: common sensor access</text><path d="M170 45 V66" stroke="currentColor" fill="none" /><rect x="35" y="66" width="270" height="47" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="84" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Abstract Sensor Interface</text><text x="170" y="101" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Abstraction: init() and read()</text><path d="M170 113 V132 H84 V151 M170 132 H256 V151" stroke="currentColor" fill="none" /><rect x="5" y="151" width="158" height="87" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="84" y="170" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">TemperatureSensor</text><text x="84" y="186" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Inheritance</text><rect x="14" y="196" width="140" height="31" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="84" y="209" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Private driver state</text><text x="84" y="220" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Encapsulation</text><path d="M84 238 V257" stroke="currentColor" fill="none" /><rect x="177" y="151" width="158" height="87" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="256" y="170" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">PressureSensor</text><text x="256" y="186" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Inheritance</text><rect x="186" y="196" width="140" height="31" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="256" y="209" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Private driver state</text><text x="256" y="220" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Encapsulation</text><path d="M256 238 V257" stroke="currentColor" fill="none" /><rect x="5" y="257" width="158" height="32" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="84" y="277" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">I2C Driver</text><rect x="177" y="257" width="158" height="32" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="256" y="277" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">SPI Driver</text><path d="M84 289 V305 M256 289 V305" stroke="currentColor" fill="none" /><rect x="5" y="305" width="330" height="29" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="323" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Physical Hardware</text></svg>

```cpp
#include <iostream>

class Sensor {
public:
	virtual bool init() = 0;
	virtual float read() = 0;

	virtual ~Sensor() = default;
};

class TemperatureSensor : public Sensor {
private:
	float offset = 0.0f;

public:
	bool init() override
	{
		// Initialize I2C temperature sensor
		return true;
	}

	void calibrate(float value)
	{
		offset = value;
	}

	float read() override
	{
		// Example hardware reading
		float raw = 28.0f;

		return raw + offset;
	}
};

class PressureSensor : public Sensor {
private:
	float offset = 0.0f;

public:
	bool init() override
	{
		// Initialize SPI pressure sensor
		return true;
	}

	void calibrate(float value)
	{
		offset = value;
	}

	float read() override
	{
		// Example hardware reading
		float raw = 1013.0f;

		return raw + offset;
	}
};

void processSensor(Sensor &sensor)
{
	if (!sensor.init())
		return;

	std::cout << sensor.read() << "\n";
}

int main()
{
	TemperatureSensor temperature;
	PressureSensor pressure;

	temperature.calibrate(0.5f);
	pressure.calibrate(0.25f);

	Sensor *sensors[] = {
		&temperature,
		&pressure
	};

	for (Sensor *sensor : sensors)
		processSensor(*sensor);

	return 0;
}
```

**Output:**

```text
28.5
1013.25
```

#### Where are the four OOP concepts used?

| OOP concept | Implementation |
|---|---|
| Encapsulation | Calibration offset is private and accessed through controlled functions |
| Abstraction | Application uses `init()` and `read()` without knowing hardware details |
| Inheritance | TemperatureSensor and PressureSensor inherit from Sensor |
| Polymorphism | `processSensor()` executes the appropriate derived class implementation |

A new sensor can be added by implementing the `Sensor` interface without modifying the existing `processSensor()` function.

All objects in this example have automatic storage duration. There is no explicit `new` or `delete`.

In a production implementation, sensor initialization would typically occur once, followed by periodic readings. Sensor data would also include appropriate units and error information.

## 7. Encapsulation vs abstraction vs inheritance vs polymorphism

| Feature | Encapsulation | Abstraction | Inheritance | Polymorphism |
|---|---|---|---|---|
| Primary purpose | Protect internal state | Hide implementation complexity | Reuse and extend behavior | Provide multiple implementations |
| Main question | Who can access the data? | What functionality is exposed? | What can be inherited? | Which implementation executes? |
| Implementation | Classes and access specifiers | Interfaces and APIs | Base and derived classes | Virtual functions, templates and overloading |
| Embedded example | PWM duty cycle validation | GPIO HAL | Common sensor driver | UART/SPI/I2C selection |
| Main benefit | Controlled access | Hardware independence | Code reuse | Flexibility |
| Inherent runtime overhead | None | Implementation-dependent | Implementation-dependent | Possible with virtual dispatch |

#### Important interview question: What is the difference between encapsulation and abstraction?

Encapsulation and abstraction are related but different concepts.

- **Encapsulation** controls access to internal data and state.
- **Abstraction** hides unnecessary implementation details and exposes essential functionality.

For example, in a UART driver:

```cpp
class UART {
private:
	unsigned int baud_rate;

	void configureRegisters()
	{
		// Hardware-specific configuration
	}

public:
	void init(unsigned int baud)
	{
		baud_rate = baud;
		configureRegisters();
	}

	void send(char data)
	{
		// Hardware-specific transmission
	}
};
```

Making `baud_rate` private demonstrates **encapsulation**.

Exposing `init()` and `send()` while hiding register configuration demonstrates **abstraction**.

## 8. Should OOP be used in resource-constrained embedded systems?

Yes. C++ OOP concepts can be used efficiently in resource-constrained embedded systems when their costs are understood.

| C++ feature | Embedded system consideration |
|---|---|
| Classes | No inherent overhead compared with equivalent C implementations |
| Encapsulation | No inherent runtime access-check overhead |
| Non-virtual member functions | Similar to ordinary functions with an implicit object parameter |
| Simple inheritance | Does not inherently require a vtable |
| Virtual functions | Potential memory and indirect call overhead |
| Templates | Efficient static dispatch, but possible code bloat |
| Multiple inheritance | Can introduce complex object layouts |
| Virtual inheritance | May introduce additional memory and access overhead |
| Exceptions | May increase code size and complicate timing analysis |
| RTTI | May introduce additional metadata |
| Dynamic memory allocation | Potential fragmentation and unpredictable allocation latency |

#### Recommended practices for embedded C++

- Prefer static or otherwise bounded memory allocation where appropriate.
- Use composition instead of unnecessary inheritance.
- Keep inheritance hierarchies simple.
- Use `override` for overridden virtual functions.
- Provide a virtual destructor when objects may be destroyed through base-class pointers.
- Use compile-time polymorphism for performance-critical operations when appropriate.
- Avoid unnecessary virtual dispatch in time-critical paths.
- Measure actual RAM usage, flash usage and execution time.
- Follow project-specific coding standards, such as MISRA C++ or AUTOSAR C++ guidelines where applicable.

## 9. Can OOP concepts be implemented in C?

Yes. Although C does not provide native class-based OOP features, similar design patterns can be implemented using structures, function pointers and opaque data types.

Linux device drivers frequently use structures containing function pointers to provide a common interface with multiple implementations.

#### Example: Polymorphism using function pointers in C

```c
#include <stdio.h>
#include <stdint.h>

struct communication_ops {
	void (*send)(uint8_t data);
};

void uart_send(uint8_t data)
{
	printf("UART: %u\n", (unsigned int)data);
}

void spi_send(uint8_t data)
{
	printf("SPI: %u\n", (unsigned int)data);
}

void transmit(const struct communication_ops *ops,
              uint8_t data)
{
	ops->send(data);
}

int main(void)
{
	const struct communication_ops uart = {
		.send = uart_send
	};

	const struct communication_ops spi = {
		.send = spi_send
	};

	transmit(&uart, 100);
	transmit(&spi, 100);

	return 0;
}
```

**Output:**

```text
UART: 100
SPI: 100
```

This approach is conceptually similar to runtime polymorphism using virtual functions in C++.

#### Real-world Linux kernel examples

| Kernel interface | Purpose |
|---|---|
| `struct file_operations` | Common file and character device operations |
| `struct net_device_ops` | Network device operations |
| `struct dev_pm_ops` | Device power management operations |
| `struct drm_driver` | DRM graphics driver callbacks |
| `struct irq_chip` | Interrupt controller operations |

Different drivers register their own implementations through function pointers while the kernel uses common interfaces.

## Conclusion

The four pillars of OOP provide important architectural benefits in embedded software development.

- **Encapsulation:** Protect internal driver state and prevent invalid configurations.
- **Abstraction:** Hide hardware-specific implementation details behind common APIs.
- **Inheritance:** Reuse and extend common driver interfaces and behavior.
- **Polymorphism:** Execute different hardware-specific implementations through a common interface.

C++ allows embedded engineers to develop reusable and hardware-independent firmware without necessarily sacrificing performance.

**The objective is not to use every OOP feature, but to select the appropriate abstraction while maintaining predictable execution time, low memory consumption and efficient hardware access.**

The hardware-specific code examples are educational implementations and require target-specific initialization and hardware integration for actual deployment.

### What are constructors and destructors? When are they called? {E}

In C++, a **constructor** initializes an object when its lifetime begins, and a **destructor** performs cleanup when the object is destroyed. They are especially useful in embedded firmware for initializing driver state and managing hardware resources through RAII (Resource Acquisition Is Initialization).

## 1. Constructor

A constructor has the same name as its class and has no return type. It can accept arguments and can be overloaded.

```cpp
#include <iostream>

class UART {
private:
	unsigned int baud_rate;

public:
	explicit UART(unsigned int baud)
		: baud_rate(baud)
	{
		std::cout << "UART initialized: " << baud_rate << "\n";
	}

	~UART()
	{
		std::cout << "UART cleanup\n";
	}
};

int main()
{
	UART uart(115200);
	std::cout << "Application running\n";

	return 0;
}
```

**Output:**

```text
UART initialized: 115200
Application running
UART cleanup
```

The constructor initializes the object's baud rate using a member initializer list. The destructor runs when the local object goes out of scope. The console messages simulate hardware initialization and cleanup.

## 2. Types of constructors

| Type | Purpose |
|---|---|
| Default constructor | Can be called without arguments |
| Parameterized constructor | Initializes an object with supplied values |
| Copy constructor | Initializes an object from another object of the same type |
| Move constructor | Initializes an object using resources or state transferred from another object |
| Delegating constructor | Calls another constructor of the same class |

A resource-owning driver may delete its copy constructor and copy assignment operator to avoid multiple objects accidentally owning the same hardware resource.

## 3. Destructor

A destructor has the class name preceded by a tilde, for example `~UART()`. It has no return type and takes no arguments.

Typical embedded uses include releasing a mutex, disabling a peripheral when exclusively owned, freeing a buffer, releasing a DMA channel or restoring an interrupt state. Cleanup must respect ownership, outstanding hardware operations and timing requirements.

## 4. When are constructors and destructors called?

| Object lifetime | Constructor | Destructor |
|---|---|---|
| Automatic local object | When execution reaches its initialization | When its scope exits |
| Namespace-scope static object | During static initialization or dynamic initialization, depending on the object | During normal program termination if constructed |
| Function-local static object | On first initialization (unless constant-initialized earlier) | During normal program termination if constructed |
| Dynamically allocated object | During a successful new-expression | During the corresponding delete-expression |
| Array of objects | In element order | In reverse element order |
| Placement new | When the placement new-expression constructs the object | Must be arranged explicitly before reuse when required |

On bare-metal firmware, global constructors are usually supported by startup code and the C++ runtime. Destructors of static objects may never execute if the firmware runs indefinitely or resets without normal program termination.

## 5. Constructor and destructor order in inheritance

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 230" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Construction and destruction order"><rect x="10" y="5" width="155" height="30" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="87" y="24" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Construction</text><rect x="175" y="5" width="155" height="30" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="252" y="24" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Destruction</text><rect x="10" y="49" width="155" height="38" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="87" y="73" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Base constructor</text><path d="M87 87 v21" stroke="currentColor" fill="none" /><rect x="10" y="108" width="155" height="38" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="87" y="132" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Member constructors</text><path d="M87 146 v21" stroke="currentColor" fill="none" /><rect x="10" y="167" width="155" height="38" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="87" y="191" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Derived constructor body</text><rect x="175" y="49" width="155" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="252" y="73" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Derived destructor body</text><path d="M252 87 v21" stroke="currentColor" fill="none" /><rect x="175" y="108" width="155" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="252" y="132" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Member destructors</text><path d="M252 146 v21" stroke="currentColor" fill="none" /><rect x="175" y="167" width="155" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="252" y="191" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Base destructor</text></svg>

For ordinary single inheritance, base classes are initialized first, then members in declaration order, and finally the derived constructor body executes. Destruction proceeds in reverse: derived destructor body, members in reverse declaration order, then base destructor.

```cpp
#include <iostream>

class Base {
public:
	Base()
	{
		std::cout << "Base constructor\n";
	}

	virtual ~Base()
	{
		std::cout << "Base destructor\n";
	}
};

class Derived : public Base {
public:
	Derived()
	{
		std::cout << "Derived constructor\n";
	}

	~Derived() override
	{
		std::cout << "Derived destructor\n";
	}
};

int main()
{
	Derived obj;
	return 0;
}
```

**Output:**

```text
Base constructor
Derived constructor
Derived destructor
Base destructor
```

When a derived object is deleted through a base-class pointer, the base class should have a virtual destructor. Otherwise, ordinary deletion through that pointer has undefined behavior. A virtual destructor is not required merely to destroy a local derived object correctly.

## 6. Embedded use case: RAII-based critical section

```cpp
#include <stdint.h>

// Target-specific functions supplied by the platform.
uint32_t irq_save();
void irq_restore(uint32_t state);

class CriticalSection {
private:
	uint32_t saved_state;

public:
	CriticalSection() : saved_state(irq_save())
	{
	}

	~CriticalSection()
	{
		irq_restore(saved_state);
	}

	CriticalSection(const CriticalSection &) = delete;
	CriticalSection &operator=(const CriticalSection &) = delete;
};

void updateSharedState()
{
	CriticalSection guard;

	// Update state protected against relevant local interrupts.
	// Interrupt state is restored automatically on scope exit.
}
```

The constructor saves and disables the relevant local interrupts using platform-specific APIs. The destructor restores the original interrupt state when the guard leaves scope. This avoids forgetting cleanup on an early return. Local interrupt masking alone does not protect shared state against other CPU cores; multicore synchronization requires appropriate additional mechanisms.

## 7. Important embedded considerations

- Prefer member initializer lists for initialization.
- Avoid heavy or failure-prone hardware initialization in global constructors before clocks and peripherals are ready.
- Use explicit initialization APIs when hardware initialization needs to report errors without exceptions.
- Use bounded, predictable cleanup in real-time paths.
- Constructors cannot be virtual; destructors can be virtual.
- Constructors and destructors do not inherently require heap allocation.
- Never release resources while DMA or other hardware is still accessing them.

## Interview takeaway

**Constructors initialize objects at creation, while destructors clean up resources when objects are destroyed.** In embedded C++, they enable predictable resource ownership and automatic cleanup using RAII, without requiring dynamic allocation.

The hardware operations in these examples require platform-specific implementations.

### What is the difference between a structure and a class in C++? {E}

In C++, both `struct` and `class` are user-defined data types that support object-oriented programming concepts such as encapsulation, inheritance, polymorphism and abstraction.

The two fundamental differences are **default member access** and **default inheritance access**.

## 1. Structure vs Class

| Feature | Structure (`struct`) | Class (`class`) |
|---|---|---|
| Default member access | `public` | `private` |
| Default inheritance | `public` | `private` |
| Member functions | Supported | Supported |
| Constructors | Supported | Supported |
| Destructors | Supported | Supported |
| Inheritance | Supported | Supported |
| Polymorphism | Supported | Supported |
| Encapsulation | Supported | Supported |
| Virtual functions | Supported | Supported |
| Static members | Supported | Supported |
| Templates | Supported | Supported |
| Memory layout | Same rules | Same rules |
| Typical usage | Grouping related data | Encapsulating data and behavior |

## 2. Default member access

#### Structure

Members of a structure are public by default.

```cpp
#include <iostream>

struct Sensor {
	int value;
};

int main()
{
	Sensor s;

	s.value = 100;  // Valid: public member

	std::cout << s.value;

	return 0;
}
```

**Output:**

```text
100
```

#### Class

Members of a class are private by default.

```cpp
#include <iostream>

class Sensor {
	int value;
};

int main()
{
	Sensor s;

	s.value = 100;  // Compilation error

	return 0;
}
```

To access the member directly, it must be explicitly declared `public`.

```cpp
class Sensor {
public:
	int value;
};
```

## 3. Default inheritance

#### Structure inheritance

```cpp
struct Base {
	int value;
};

struct Derived : Base {
	// Public inheritance by default
};

int main()
{
	Derived obj;

	obj.value = 100;  // Valid

	return 0;
}
```

This is equivalent to:

```cpp
struct Derived : public Base {
};
```

#### Class inheritance

```cpp
class Base {
public:
	int value;
};

class Derived : Base {
	// Private inheritance by default
};

int main()
{
	Derived obj;

	obj.value = 100;  // Compilation error

	return 0;
}
```

This is equivalent to:

```cpp
class Derived : private Base {
};
```

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 208" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Public structure inheritance versus private class inheritance"><text x="85" y="15" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Structure</text><rect x="15" y="27" width="140" height="45" rx="5" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".08"/><text x="85" y="44" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Base</text><text x="85" y="61" font-size="11" text-anchor="middle" fill="currentColor">public: int value</text><path d="M85 72 V113 m-4 -5 l4 5 l4 -5" stroke="#0d9488" fill="none"/><text x="85" y="92" font-size="10" text-anchor="middle" fill="#0d9488">Public inheritance</text><rect x="15" y="113" width="140" height="45" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".08"/><text x="85" y="131" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Derived</text><text x="85" y="146" font-size="10" text-anchor="middle" fill="currentColor">value remains public</text><text x="85" y="180" font-size="10" text-anchor="middle" fill="#0d9488">External access allowed</text><text x="255" y="15" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">Class</text><rect x="185" y="27" width="140" height="45" rx="5" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".08"/><text x="255" y="44" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Base</text><text x="255" y="61" font-size="11" text-anchor="middle" fill="currentColor">public: int value</text><path d="M255 72 V113 m-4 -5 l4 5 l4 -5" stroke="#d97706" fill="none"/><text x="255" y="92" font-size="10" text-anchor="middle" fill="#d97706">Private inheritance</text><rect x="185" y="113" width="140" height="45" rx="5" stroke="#d97706" fill="#d97706" fill-opacity=".08"/><text x="255" y="131" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Derived</text><text x="255" y="146" font-size="10" text-anchor="middle" fill="currentColor">value becomes private</text><text x="255" y="180" font-size="10" text-anchor="middle" fill="#d97706">External access denied</text></svg>

## 4. Can a structure have private members, constructors and member functions?

Yes. Unlike structures in C, structures in C++ support object-oriented programming features.

```cpp
#include <iostream>

struct Sensor {
private:
	int value;

public:
	// Constructor
	Sensor(int v)
	{
		value = v;
	}

	// Member function
	int getValue() const
	{
		return value;
	}

	// Destructor
	~Sensor()
	{
	}
};

int main()
{
	Sensor s(100);

	std::cout << s.getValue();

	return 0;
}
```

**Output:**

```text
100
```

This structure behaves like a class with the same explicitly declared access specifiers.

## 5. Is there any difference in memory consumption or performance?

No. Using `struct` instead of `class` does not inherently introduce any memory or performance overhead.

```cpp
#include <iostream>

struct A {
	int x;
	int y;
};

class B {
public:
	int x;
	int y;
};

int main()
{
	std::cout << sizeof(A) << std::endl;
	std::cout << sizeof(B) << std::endl;

	return 0;
}
```

**Typical output on a platform with 4-byte integers:**

```text
8
8
```

Memory consumption depends on:

- Member data types.
- Padding and alignment.
- Inheritance.
- Virtual functions and their implementation.
- Compiler and target architecture.

It does not depend on whether the type is declared using `struct` or `class`.

## 6. When should you use a structure or a class?

#### Use a structure when grouping related data

Structures are commonly used in embedded systems for configuration parameters, sensor data, register definitions, communication packets and hardware descriptors.

```cpp
struct SensorData {
	float temperature;
	float pressure;
	float humidity;
};

struct UARTConfig {
	unsigned int baud_rate;
	unsigned char data_bits;
	unsigned char stop_bits;
	unsigned char parity;
};
```

#### Use a class when encapsulating data and behavior

Classes are commonly used for device abstractions, hardware interfaces, resource management and objects that need to maintain internal state.

```cpp
class UART {
private:
	unsigned int baud_rate;

public:
	explicit UART(unsigned int baud)
	{
		baud_rate = baud;
	}

	unsigned int getBaudRate() const
	{
		return baud_rate;
	}

	void transmit(char data)
	{
		// Hardware-specific transmission
	}
};
```

Here, the internal configuration is protected from uncontrolled external modification.

However, these are programming conventions, not language restrictions. A structure can also encapsulate behavior, and a class can contain only public data.

## 7. Structure in C vs Structure in C++

| Feature | Structure in C | Structure in C++ |
|---|---|---|
| Data members | Supported | Supported |
| Member functions | Not supported | Supported |
| Constructors | Not supported | Supported |
| Destructors | Not supported | Supported |
| Access specifiers | Not supported | Supported |
| Inheritance | Not supported | Supported |
| Virtual functions | Not supported | Supported |
| Function pointers | Supported | Supported |
| Templates | Not supported | Supported |
| Operator overloading | Not supported | Supported |

## Interview takeaway

**The only fundamental language differences between `struct` and `class` in C++ are:**

- Structure members and base-class inheritance are `public` by default.
- Class members and base-class inheritance are `private` by default.

Both support the same object-oriented programming features and follow the same memory layout and performance rules when otherwise defined equivalently.

### What are the differences between function overloading, function overriding and operator overloading? {E}

Function overloading, function overriding and operator overloading are C++ features that enable polymorphism, code reuse and flexible software design.

- **Function overloading:** Same function name with different parameter lists.
- **Function overriding:** A derived class provides its own implementation of a base-class virtual function.
- **Operator overloading:** Provides a user-defined implementation of an existing operator for user-defined types.

## 1. Function overloading vs function overriding vs operator overloading

| Feature | Function Overloading | Function Overriding | Operator Overloading |
|---|---|---|---|
| Polymorphism | Compile-time | Runtime when called virtually | Typically compile-time |
| Purpose | Same function name for different inputs | Redefine inherited behavior | Define operator behavior for user-defined types |
| Inheritance required | No | Yes | No |
| Function name | Same | Same | Operator keyword |
| Parameters | Must have distinguishable parameter lists or qualifiers | Must match the required overriding signature | Depends on the operator |
| Virtual keyword | Not required | Base function must be virtual | Not normally required |
| Return type | Cannot distinguish overloads alone | Same or permitted covariant return type | Depends on implementation |
| Binding | Early binding | Typically late binding | Typically early binding |
| Runtime overhead | No inherent dispatch overhead | Potential virtual dispatch overhead | No inherent dispatch overhead |
| Embedded use case | UART transmission APIs | Hardware-specific device drivers | Register masks and sensor calculations |

## 2. Function overloading

**Function overloading allows multiple functions to have the same name but different parameter lists within the same scope.**

The compiler selects the appropriate function based on the supplied arguments.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 200" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Function overload resolution"><rect x="65" y="5" width="210" height="34" rx="5" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".10"/><text x="170" y="26" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Function Call: send()</text><path d="M170 39 V57" stroke="currentColor" fill="none"/><rect x="65" y="57" width="210" height="36" rx="5" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".10"/><text x="170" y="72" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Compiler</text><text x="170" y="85" font-size="9" font-weight="400" text-anchor="middle" fill="currentColor">Overload resolution</text><path d="M170 93 V113 H56 V132 M170 113 V132 M170 113 H284 V132" stroke="currentColor" fill="none"/><rect x="5" y="132" width="102" height="48" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".10"/><text x="56" y="151" font-size="10.5" font-weight="600" text-anchor="middle" fill="currentColor">send(byte)</text><text x="56" y="168" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Single byte</text><rect x="119" y="132" width="102" height="48" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".10"/><text x="170" y="151" font-size="10.5" font-weight="600" text-anchor="middle" fill="currentColor">send(string)</text><text x="170" y="168" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Text data</text><rect x="233" y="132" width="102" height="48" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".10"/><text x="284" y="151" font-size="10.5" font-weight="600" text-anchor="middle" fill="currentColor">send(buf, len)</text><text x="284" y="168" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Data buffer</text><text x="170" y="196" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Function selection occurs at compile time</text></svg>

Functions can be overloaded by changing:

- Number of parameters.
- Types of parameters.
- Order of parameter types.
- Applicable member-function qualifiers, such as `const`.

#### Embedded system use case: UART driver

A UART driver may need to transmit a single byte, a string or an entire data buffer.

Instead of creating three different function names, we can use function overloading.

```cpp
#include <iostream>
#include <stdint.h>
#include <stddef.h>

class UART {
public:
	// Send a single byte
	void send(uint8_t data)
	{
		std::cout << "Sending byte: "
		          << (int)data << "\n";
	}

	// Send a string
	void send(const char *str)
	{
		std::cout << "Sending string: "
		          << str << "\n";
	}

	// Send a data buffer
	void send(const uint8_t *buffer, size_t len)
	{
		std::cout << "Sending buffer: ";

		for (size_t i = 0; i < len; i++)
			std::cout << (int)buffer[i] << " ";

		std::cout << "\n";
	}
};

int main()
{
	UART uart;

	uint8_t buffer[] = {10, 20, 30};

	uart.send(static_cast<uint8_t>(100));
	uart.send("Hello");
	uart.send(buffer, sizeof(buffer));

	return 0;
}
```

**Output:**

```text
Sending byte: 100
Sending string: Hello
Sending buffer: 10 20 30
```

The compiler selects the appropriate `send()` function based on the arguments passed.

#### Can functions be overloaded by changing only their return type?

No.

```cpp
int readSensor()
{
	return 100;
}

float readSensor()
{
	return 100.5f;
}
```

This results in a compilation error because both functions have the same name and parameter list.

However, the following is valid:

```cpp
int readSensor(int channel)
{
	return 100;
}

float readSensor(float scale)
{
	return 100.5f * scale;
}
```

The parameter types are different, allowing the compiler to distinguish between the functions.

#### Advantages in embedded systems

- Provides a consistent API for different data types.
- Improves code readability.
- Does not require inheritance.
- Does not require virtual function tables.
- Allows compiler optimizations and function inlining.

#### Other embedded use cases

| Driver | Overloaded functions |
|---|---|
| UART | Send byte, string or buffer |
| SPI | Transfer byte or block of data |
| GPIO | Configure pin with different parameters |
| Display | Draw pixel, line or rectangle using distinguishable signatures |
| Logger | Log integer, floating-point or string values |
| Timer | Configure timeout using different duration types |

---

## 3. Function overriding

**Function overriding occurs when a derived class provides its own implementation of a virtual function declared in a base class.**

It enables runtime polymorphism when the function is called through a base-class pointer or reference.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 245" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Function overriding in sensor drivers"><rect x="75" y="5" width="190" height="65" rx="5" stroke="#8b5cf6" fill="#8b5cf6" fill-opacity=".10"/><text x="170" y="24" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Sensor — Base Class</text><path d="M75 33 H265" stroke="currentColor" fill="none"/><text x="170" y="51" font-size="11" font-weight="400" text-anchor="middle" fill="currentColor">virtual read()</text><path d="M170 70 V92 H84 V112 M170 92 H256 V112" stroke="currentColor" fill="none"/><rect x="5" y="112" width="158" height="68" rx="5" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".10"/><text x="84" y="132" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">TemperatureSensor</text><text x="84" y="150" font-size="11" font-weight="400" text-anchor="middle" fill="currentColor">read() override</text><text x="84" y="167" font-size="9.5" font-weight="400" text-anchor="middle" fill="currentColor">Temperature: 28.5°C</text><rect x="177" y="112" width="158" height="68" rx="5" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".10"/><text x="256" y="132" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">PressureSensor</text><text x="256" y="150" font-size="11" font-weight="400" text-anchor="middle" fill="currentColor">read() override</text><text x="256" y="167" font-size="9.5" font-weight="400" text-anchor="middle" fill="currentColor">Pressure: 1013.25 hPa</text><rect x="30" y="198" width="280" height="40" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".10"/><text x="170" y="214" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Same interface: sensor.read()</text><text x="170" y="229" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Different implementations at runtime</text></svg>

#### Embedded system use case: Sensor device drivers

Different sensors may use different communication protocols, registers and initialization sequences.

However, the application can access all sensors using a common interface.

```cpp
#include <iostream>

class Sensor {
public:
	virtual float read() = 0;

	virtual ~Sensor() = default;
};

class TemperatureSensor : public Sensor {
public:
	float read() override
	{
		// Read temperature sensor over I2C
		return 28.5f;
	}
};

class PressureSensor : public Sensor {
public:
	float read() override
	{
		// Read pressure sensor over SPI
		return 1013.25f;
	}
};

void readSensor(Sensor &sensor)
{
	std::cout << sensor.read() << "\n";
}

int main()
{
	TemperatureSensor temperature;
	PressureSensor pressure;

	readSensor(temperature);
	readSensor(pressure);

	return 0;
}
```

**Output:**

```text
28.5
1013.25
```

The same `readSensor()` function executes different implementations depending on the actual object passed to it.

The readings are illustrative values representing hardware-specific sensor operations.

#### Rules of function overriding

- The base-class function must be virtual.
- The function name must match.
- The parameter types must match.
- Relevant `const` and reference qualifiers must match.
- The return type must match or satisfy covariant return rules.
- The overriding function must satisfy applicable exception specification requirements.

Using the `override` keyword is strongly recommended because it allows the compiler to detect incorrect overriding signatures.

#### What happens if the function signature does not match?

```cpp
class Base {
public:
	virtual void send(int data)
	{
	}
};

class Derived : public Base {
public:
	void send(float data) override
	{
	}
};
```

This results in a compilation error because `send(float)` does not override `send(int)`.

Without the `override` keyword, the derived function would hide the base-class function name rather than override it.

#### How does function overriding work internally?

Most C++ compilers implement virtual function dispatch using a **vtable (virtual function table)** and **vptr (virtual table pointer)**.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 275" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Virtual function dispatch"><rect x="20" y="5" width="300" height="42" rx="5" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".10"/><text x="170" y="22" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Base-Class Pointer / Reference</text><text x="170" y="37" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Sensor *sensor</text><path d="M170 47 v12" stroke="currentColor" fill="none"/><rect x="20" y="59" width="300" height="42" rx="5" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".10"/><text x="170" y="76" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Derived Object</text><text x="170" y="91" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">TemperatureSensor</text><path d="M170 101 v12" stroke="currentColor" fill="none"/><rect x="20" y="113" width="300" height="42" rx="5" stroke="#94a3b8" fill="#94a3b8" fill-opacity=".10"/><text x="170" y="130" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Virtual Table Pointer (vptr)</text><text x="170" y="145" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Points to the associated virtual table</text><path d="M170 155 v12" stroke="currentColor" fill="none"/><rect x="20" y="167" width="300" height="42" rx="5" stroke="#8b5cf6" fill="#8b5cf6" fill-opacity=".10"/><text x="170" y="184" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Virtual Function Table (vtable)</text><text x="170" y="199" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Address of TemperatureSensor::read()</text><path d="M170 209 v12" stroke="currentColor" fill="none"/><rect x="20" y="221" width="300" height="45" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".10"/><text x="170" y="239" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Execute TemperatureSensor::read()</text><text x="170" y="254" font-size="10" font-weight="400" text-anchor="middle" fill="currentColor">Hardware-specific implementation</text></svg>

A typical virtual function call involves:

1. Reading the object's vptr.
2. Accessing the corresponding vtable entry.
3. Obtaining the function address.
4. Performing an indirect function call.
5. Executing the derived-class implementation.

The exact implementation depends on the compiler and ABI. The compiler may eliminate virtual dispatch through devirtualization when the actual object type is known.

#### Advantages and limitations in embedded systems

| Advantages | Limitations |
|---|---|
| Hardware-independent application code | Potential virtual dispatch overhead |
| Common driver interfaces | Additional object memory for vptr |
| Runtime driver selection | Virtual tables consume storage |
| Easier hardware migration | Can complicate execution-time analysis |
| Easier mocking and unit testing | May restrict function inlining |

Virtual functions do not inherently require dynamic memory allocation, exceptions or RTTI.

---

## 4. Operator overloading

**Operator overloading allows existing C++ operators to perform user-defined operations on class or structure objects.**

For example, the `+` operator normally adds numerical values. Operator overloading allows it to also add two sensor-data objects, vectors or fixed-point numerical objects.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 181" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Overloaded vector addition"><rect x="5" y="5" width="150" height="46" rx="5" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".10"/><text x="80" y="23" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Vector A</text><text x="80" y="39" font-size="12" font-weight="400" text-anchor="middle" fill="currentColor">(10, 20, 30)</text><rect x="185" y="5" width="150" height="46" rx="5" stroke="#3b82f6" fill="#3b82f6" fill-opacity=".10"/><text x="260" y="23" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Vector B</text><text x="260" y="39" font-size="12" font-weight="400" text-anchor="middle" fill="currentColor">(5, 10, 15)</text><path d="M80 51 V68 H170 M260 51 V68 H170 M170 68 V80" stroke="currentColor" fill="none"/><rect x="70" y="80" width="200" height="37" rx="5" stroke="#8b5cf6" fill="#8b5cf6" fill-opacity=".10"/><text x="170" y="103" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">operator+()</text><path d="M170 117 V135" stroke="currentColor" fill="none"/><rect x="70" y="135" width="200" height="40" rx="5" stroke="#0d9488" fill="#0d9488" fill-opacity=".10"/><text x="170" y="151" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Result Vector</text><text x="170" y="166" font-size="12" font-weight="400" text-anchor="middle" fill="currentColor">(15, 30, 45)</text></svg>

#### Embedded system use case: Three-axis sensor data processing

Accelerometers, gyroscopes and magnetometers frequently produce three-dimensional vector data.

Operator overloading can simplify vector calculations used in robotics, aerospace, automotive systems and sensor fusion.

```cpp
#include <iostream>

class Vector3D {
public:
	float x;
	float y;
	float z;

	Vector3D(float a, float b, float c)
		: x(a), y(b), z(c)
	{
	}

	// Overload addition operator
	Vector3D operator+(const Vector3D &other) const
	{
		return Vector3D(
			x + other.x,
			y + other.y,
			z + other.z
		);
	}

	// Overload subtraction operator
	Vector3D operator-(const Vector3D &other) const
	{
		return Vector3D(
			x - other.x,
			y - other.y,
			z - other.z
		);
	}

	void display() const
	{
		std::cout << x << ", "
		          << y << ", "
		          << z << "\n";
	}
};

int main()
{
	Vector3D sensor1(10, 20, 30);
	Vector3D sensor2(5, 10, 15);

	Vector3D sum = sensor1 + sensor2;
	Vector3D diff = sensor1 - sensor2;

	sum.display();
	diff.display();

	return 0;
}
```

**Output:**

```text
15, 30, 45
5, 10, 15
```

The expression:

```cpp
Vector3D sum = sensor1 + sensor2;
```

Is equivalent to calling the member function:

```cpp
Vector3D sum = sensor1.operator+(sensor2);
```

#### Time and space complexity

For the fixed three-dimensional vector implementation:

- Time complexity: O(1).
- Auxiliary space complexity: O(1).

No heap allocation or virtual function dispatch is required by these operator implementations.

## 5. Operator overloading for embedded register masks

Operator overloading can also be used to implement type-safe register masks.

Consider a peripheral control register containing the following bits.

<section data-cpp-register-mask style="border:1px solid #94a3b8;border-radius:12px;padding:1em;margin:1em 0">
<h4>Peripheral register mask simulator</h4>
<p>Select flags to see how the bitwise OR operation combines register masks.</p>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px">
<div style="text-align:center"><small>Bit 7</small><div data-mask-bit="7" style="border:1px solid #94a3b8;background:transparent;border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">0</div><small>Reserved</small></div><div style="text-align:center"><small>Bit 6</small><div data-mask-bit="6" style="border:1px solid #94a3b8;background:transparent;border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">0</div><small>Reserved</small></div><div style="text-align:center"><small>Bit 5</small><div data-mask-bit="5" style="border:1px solid #94a3b8;background:transparent;border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">0</div><small>Reserved</small></div><div style="text-align:center"><small>Bit 4</small><div data-mask-bit="4" style="border:1px solid #94a3b8;background:transparent;border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">0</div><small>Reserved</small></div><div style="text-align:center"><small>Bit 3</small><div data-mask-bit="3" style="border:1px solid #94a3b8;background:transparent;border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">0</div><small>INT_ENABLE</small></div><div style="text-align:center"><small>Bit 2</small><div data-mask-bit="2" style="border:1px solid #94a3b8;background:transparent;border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">0</div><small>RX_ENABLE</small></div><div style="text-align:center"><small>Bit 1</small><div data-mask-bit="1" style="border:1px solid #0d9488;background:rgba(13,148,136,.15);border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">1</div><small>TX_ENABLE</small></div><div style="text-align:center"><small>Bit 0</small><div data-mask-bit="0" style="border:1px solid #0d9488;background:rgba(13,148,136,.15);border-radius:6px;padding:.5em;font-size:1.5em;font-weight:bold">1</div><small>ENABLE</small></div>
</div>
<p><label><input type="checkbox" data-mask-flag="0" checked> ENABLE</label></p>
<p><label><input type="checkbox" data-mask-flag="1" checked> TX_ENABLE</label></p>
<p><label><input type="checkbox" data-mask-flag="2" > RX_ENABLE</label></p>
<p><label><input type="checkbox" data-mask-flag="3" > INT_ENABLE</label></p>
<div style="display:flex;gap:1em;flex-wrap:wrap"><div>Binary: <strong data-mask-binary>00000011</strong></div><div>Hexadecimal: <strong data-mask-hex>0x03</strong></div><div>Decimal: <strong data-mask-decimal>3</strong></div></div>
<p><code data-mask-expression>Control flags = Control::ENABLE | Control::TX_ENABLE;</code></p>
</section>
<script src="/static/cpp-register-mask.js?v=1" defer></script>

#### C++ implementation

```cpp
#include <iostream>
#include <stdint.h>

enum class Control : uint32_t {
	NONE       = 0,
	ENABLE     = 1U << 0,
	TX_ENABLE  = 1U << 1,
	RX_ENABLE  = 1U << 2,
	INT_ENABLE = 1U << 3
};

// Overload bitwise OR operator
constexpr Control operator|(Control a, Control b)
{
	return static_cast<Control>(
		static_cast<uint32_t>(a) |
		static_cast<uint32_t>(b)
	);
}

// Overload bitwise AND operator
constexpr Control operator&(Control a, Control b)
{
	return static_cast<Control>(
		static_cast<uint32_t>(a) &
		static_cast<uint32_t>(b)
	);
}

int main()
{
	Control config = Control::ENABLE |
	                 Control::TX_ENABLE |
	                 Control::RX_ENABLE;

	uint32_t value = static_cast<uint32_t>(config);

	std::cout << "Register value: 0x"
	          << std::hex << value << "\n";

	if ((config & Control::TX_ENABLE) != Control::NONE)
		std::cout << "TX enabled\n";

	return 0;
}
```

**Output:**

```text
Register value: 0x7
TX enabled
```

Using `enum class` with overloaded bitwise operators provides stronger type safety than using unrestricted integer masks.

The generated mask can be used to configure a hardware register according to the peripheral's register specification.

This example calculates the register value; it does not directly access a physical hardware register.

#### Common overloaded operators in embedded systems

| Operator | Embedded use case |
|---|---|
| `+` | Vector addition and fixed-point arithmetic |
| `-` | Sensor offset compensation |
| `*` | Matrix multiplication and scaling |
| `[]` | Accessing ring buffer or array elements |
| `==` | Comparing hardware configurations |
| `&` | Register bit masking |
| <code>&#124;</code> | Combining register flags |
| `<<` | Bit shifting and stream interfaces |
| `=` | Custom object assignment and resource management |
| `()` | Callable objects and callback interfaces |

## 6. Rules and limitations of operator overloading

Operator overloading has certain language restrictions.

- Cannot create new operators.
- Cannot change operator precedence.
- Cannot change operator associativity.
- Cannot change the number of operands required by an operator.
- For ordinary overloaded operators, at least one operand must have a class or enumeration type.
- Cannot redefine an operator for built-in types alone.

#### Operators that cannot be overloaded

| Operator | Description |
|---|---|
| `::` | Scope resolution |
| `.` | Member access |
| `.*` | Pointer-to-member access |
| `?:` | Conditional operator |
| `sizeof` | Object or type size |
| `alignof` | Type alignment |
| `typeid` | Type information |

For example, the following is invalid:

```cpp
int operator+(int a, int b)
{
	return a - b;
}
```

C++ does not allow redefining the behavior of addition between two built-in integer operands.

Operator overloading should preserve intuitive operator semantics. Overloading `+` to perform unrelated hardware initialization, for example, would make firmware harder to understand and maintain.

---

## 7. Function overloading vs function overriding: Important interview scenario

Consider the following program.

```cpp
#include <iostream>

class Base {
public:
	virtual void show(int value)
	{
		std::cout << "Base: " << value << "\n";
	}
};

class Derived : public Base {
public:
	// Function overriding
	void show(int value) override
	{
		std::cout << "Derived int: "
		          << value << "\n";
	}

	// Function overloading
	void show(float value)
	{
		std::cout << "Derived float: "
		          << value << "\n";
	}
};

int main()
{
	Derived obj;

	Base *ptr = &obj;

	obj.show(10);
	obj.show(10.5f);

	ptr->show(20);

	return 0;
}
```

**Output:**

```text
Derived int: 10
Derived float: 10.5
Derived int: 20
```

#### Step-by-step execution

<div style="border:1px solid #94a3b8;border-radius:10px;padding:1em;margin:1em 0">
<div style="display:grid;grid-template-columns:1fr auto 1fr;gap:.75em;align-items:center;padding:.75em 0;"><div><strong><code>obj.show(10)</code></strong><br><small>Integer argument</small></div><div>→</div><div><strong>Derived::show(int)</strong><br><small>Overload resolution</small></div></div><div style="display:grid;grid-template-columns:1fr auto 1fr;gap:.75em;align-items:center;padding:.75em 0;border-top:1px solid #94a3b8;"><div><strong><code>obj.show(10.5f)</code></strong><br><small>Floating-point argument</small></div><div>→</div><div><strong>Derived::show(float)</strong><br><small>Overload resolution</small></div></div><div style="display:grid;grid-template-columns:1fr auto 1fr;gap:.75em;align-items:center;padding:.75em 0;border-top:1px solid #94a3b8;"><div><strong><code>ptr-&gt;show(20)</code></strong><br><small>Base-class pointer</small></div><div>→</div><div><strong>Derived::show(int)</strong><br><small>Virtual dispatch</small></div></div>
</div>

An important concept is that **overload resolution occurs at compile time, while virtual dispatch may occur at runtime.**

Both mechanisms can participate in the same function call.

---

## 8. What is function hiding in C++?

Function hiding occurs when a derived class declares a function with the same name as a base-class function, hiding the base-class overloads from ordinary name lookup through the derived class.

```cpp
#include <iostream>

class Base {
public:
	void send(int data)
	{
		std::cout << "Integer: " << data << "\n";
	}
};

class Derived : public Base {
public:
	void send(const char *str)
	{
		std::cout << "String: " << str << "\n";
	}
};

int main()
{
	Derived obj;

	obj.send("Hello");

	// Compilation error:
	// Base::send(int) is hidden
	// obj.send(100);

	return 0;
}
```

#### How can function hiding be prevented?

Use a `using` declaration to introduce base-class overloads into the derived-class scope.

```cpp
class Derived : public Base {
public:
	using Base::send;

	void send(const char *str)
	{
		std::cout << "String: " << str << "\n";
	}
};
```

Now both calls are valid:

```cpp
Derived obj;

obj.send(100);
obj.send("Hello");
```

**Output:**

```text
Integer: 100
String: Hello
```

#### Overloading vs overriding vs hiding

| Concept | Description |
|---|---|
| Overloading | Multiple functions with distinguishable signatures |
| Overriding | Derived implementation of a base-class virtual function |
| Hiding | Derived declaration hides base-class functions with the same name |
| `using Base::function` | Makes base-class overloads visible in the derived-class scope |

## 9. Memory and performance impact in embedded systems

| Resource | Function Overloading | Function Overriding | Operator Overloading |
|---|---|---|---|
| Object RAM overhead | None inherently | Potential vptr overhead | None inherently |
| Flash consumption | Separate function implementations | Virtual tables and implementations | Operator implementations |
| CPU overhead | Normal function call | Potential indirect function call | Normal function call |
| Function inlining | Generally possible | May require devirtualization | Generally possible |
| Dynamic allocation required | No | No | No |
| Real-time suitability | Excellent for bounded implementations | Depends on implementation and timing requirements | Excellent for bounded implementations |

Function overloading and operator overloading are generally zero-overhead abstractions when compared with equivalent ordinary function implementations.

However, their actual cost depends on the implementation. An overloaded operator that dynamically allocates memory or performs a large matrix multiplication can still be expensive.

## 10. Which technique should be used in embedded systems?

| Requirement | Suitable technique |
|---|---|
| Send different types of data through UART | Function overloading |
| Support different sensor implementations | Function overriding |
| Perform three-axis vector calculations | Operator overloading |
| Select hardware drivers at runtime | Function overriding |
| Provide different initialization parameters | Function overloading |
| Implement fixed-point arithmetic | Operator overloading |
| Build type-safe register masks | Operator overloading |
| Implement a common hardware abstraction layer | Function overriding |
| Provide multiple interfaces without virtual dispatch | Function overloading |
| Compare peripheral configurations | Operator overloading |

## Conclusion

- **Function overloading:** Same function name, different parameters. Used for flexible APIs and compile-time polymorphism.
- **Function overriding:** Same virtual function interface, different derived-class implementations. Used for runtime polymorphism and hardware-independent driver frameworks.
- **Operator overloading:** Provides custom behavior for existing operators. Used for vector calculations, fixed-point arithmetic, register masks and other user-defined types.

**In embedded C++, function overloading and operator overloading help create efficient and readable interfaces, while function overriding enables flexible and extensible hardware abstraction layers.**

The appropriate technique should be selected based on memory constraints, execution-time requirements, hardware portability and software maintainability.

### What is the difference between C and C++ for embedded systems? {E}
C and C++ can both produce efficient embedded software. C++ adds language features for abstraction, type safety and resource management, while retaining low-level hardware access.

| C | C++ |
|---|---|
| Functions, structs and explicit interfaces | Classes, templates, RAII and overloads |
| Manual resource cleanup | Destructors can manage resource lifetime |
| Function pointers for dynamic dispatch | Function pointers or virtual functions |
| Straightforward small runtime common | Runtime requirements depend on features used |

#### 1. Example

A C driver can expose init/read/deinit functions. A C++ driver can wrap the same operations in an object whose destructor releases an owned resource.

#### 2. Embedded considerations

Templates and inline functions can provide abstraction without runtime dispatch. Exceptions, dynamic allocation, RTTI and some library components can increase memory or timing complexity. They are not mandatory features for every C++ firmware project.

#### 3. Interoperability

Use extern "C" interfaces to call C libraries or expose selected functions to C code.

**Interview takeaway:** C++ is not inherently slower than C. Evaluate the generated code, runtime configuration, allocation policy and worst-case behavior of the features actually used.

### How do virtual functions work? What is a vtable? {M}
A virtual function supports runtime polymorphism: calling through a base reference or pointer selects the override belonging to the object's dynamic type.

#### 1. Example

```cpp
struct Device {
    virtual void start() = 0;
    virtual ~Device() = default;
};

struct Uart : Device {
    void start() override { /* Enable UART */ }
};

void enable(Device& d)
{
    d.start();
}
```

Calling enable with a Uart object invokes Uart::start.

#### 2. Typical implementation

```text
Object: [vptr | data members]
          |
          v
Virtual table: [start address | destructor entries | ...]
          |
          v
Indirect call to selected override
```

Most common C++ ABIs use a hidden virtual-table pointer and tables of function entries, but the language does not mandate a particular layout. The compiler can sometimes devirtualize a call.

#### 3. Embedded impact

Virtual dispatch can add object storage and an indirect branch, and complicate worst-case timing. A virtual destructor is needed if objects are deleted polymorphically through the base pointer.

**Interview takeaway:** Virtual functions enable runtime substitution. A vtable is a common implementation technique, not a required C++ object layout.

### How is memory organized in a C++ program? Explain stack, heap, text, data and BSS segments. {E}

A typical C++ program is organized into several memory regions. Each region serves a different purpose.

| Segment | Purpose |
|---|---|
| Text | Compiled executable instructions |
| Read-only data | String literals and other read-only constants |
| Data | Nonzero-initialized global and static variables |
| BSS | Zero-initialized global and static variables |
| Heap | Dynamically allocated memory |
| Stack | Function call frames and automatic local variables when stored in memory |

```text
Higher addresses
+-----------------+
| Stack           | grows down (typical)
+-----------------+
|                 |
+-----------------+
| Heap            | grows up (typical)
+-----------------+
| .bss            |
| .data           |
| .text / .rodata |
+-----------------+
Lower addresses
```

This is an illustrative conventional layout. Actual placement depends on the architecture, linker script and operating system.

```cpp
int global = 10;           // Typically .data
int counter;               // Typically .bss
static int status = 0;     // Typically .bss

void process()
{
    int local = 20;        // Typically stack or register
    int* ptr = new int(5); // Dynamically allocated object

    delete ptr;
}
```

In a bare-metal embedded system, .text and .rodata typically reside in flash, while .data, .bss, stack and heap reside in RAM.

During startup, the startup code typically copies initial values for .data from flash to RAM, clears .bss, establishes the stack and runs required C++ initialization before calling main().

**Interview takeaway:** Understanding memory sections is essential for debugging stack overflow, memory corruption, linker errors and RAM or flash utilization.

### What is the difference between malloc()/free() and new/delete? {E}

Both allocate or release dynamic memory, but malloc/free manage raw storage while new/delete normally manage C++ object lifetimes as well.

| Feature | malloc/free | new/delete |
|---|---|---|
| Header | <cstdlib> | Language expressions; <new> for allocation utilities |
| Result | void* | Typed pointer |
| Constructor/destructor | Not called | Called for class objects |
| Allocation failure | Returns nullptr | Ordinary new throws std::bad_alloc; nothrow new may return nullptr |
| Size | Explicit byte count | Derived from type and array count |
| Customization | Allocator-specific APIs | Class/global operator new/delete can be overloaded |

```cpp
#include <cstdlib>

struct Device {
    Device() { /* Acquire resource */ }
    ~Device() { /* Release resource */ }
};

void example()
{
    void* raw = std::malloc(sizeof(Device));
    std::free(raw);              // No Device object was constructed

    Device* dev = new Device;
    delete dev;                  // Destructor then deallocation

    Device* list = new Device[4];
    delete[] list;
}
```

Never mix malloc with delete or new with free, and match new[] with delete[]. The allocation function operator new is distinct from a new-expression: it supplies storage; the expression also initializes the object. Neither mechanism guarantees deterministic execution. Bare-metal toolchains may use a small custom heap or no heap at all.

**Interview takeaway:** Prefer explicit ownership and bounded storage. In C++, use automatic objects or RAII owners rather than manually pairing allocations and deallocations.

### Why is dynamic memory allocation often avoided in embedded and real-time systems? {E}

Dynamic allocation is not inherently forbidden, but general-purpose heap allocators may introduce nondeterministic timing and memory usage.

- **Fragmentation:** Free space may be split into small blocks, so a large allocation fails even with enough total free memory.
- **Latency:** Searching, splitting or coalescing blocks can take variable time; allocator locks can introduce contention.
- **Failure and leaks:** Limited RAM makes allocation failures, memory leaks and use-after-free especially costly.
- **Interrupt safety:** A normal allocator may not be reentrant or safe in an ISR.
- **Overhead:** Allocation metadata, alignment padding and synchronization consume RAM and CPU cycles.

For example, a periodic motor-control task should not allocate a new buffer on every 1 ms iteration. Allocate fixed storage at initialization instead.

```cpp
#include <array>
#include <cstdint>

std::array<std::uint8_t, 256> rx_buffer{};

void receive()
{
    // Reuse rx_buffer on every invocation.
}
```

Other options include fixed-size memory pools, ring buffers, arenas, bounded containers and initialization-only allocation. A properly designed bounded allocator may be appropriate if its worst-case latency, capacity and failure handling are analyzed. Do not assume stack allocation is unlimited: budget task stacks too.

**Interview takeaway:** Avoid unpredictable allocation in time-critical paths, not necessarily every dynamic allocation in the entire system.

### What is RAII (Resource Acquisition Is Initialization)? How can it be used to manage hardware resources, locks and memory? {M}

RAII ties resource ownership to the lifetime of an object. A constructor establishes ownership (or a valid non-owning/failed state), and the destructor releases the resource when that object's lifetime ends.

This prevents forgotten cleanup on normal returns, early returns and exception unwinding when exceptions are enabled.

```cpp
#include <mutex>

std::mutex bus_mutex;

void transfer()
{
    std::lock_guard<std::mutex> lock(bus_mutex);
    // Perform SPI transfer; lock is released on scope exit.
}
```

A hardware example is a scoped chip-select guard:

```cpp
class ChipSelect {
public:
    explicit ChipSelect(unsigned pin) : pin_(pin)
    {
        gpio_write(pin_, false);
    }

    ~ChipSelect() { gpio_write(pin_, true); }

    ChipSelect(const ChipSelect&) = delete;
    ChipSelect& operator=(const ChipSelect&) = delete;

private:
    unsigned pin_;
};

void spi_transaction()
{
    ChipSelect cs(4);
    spi_transfer(); // Assume board-specific GPIO/SPI APIs.
}
```

RAII also works with clocks, power domains, file descriptors, DMA mappings and memory via std::unique_ptr or fixed pools. Disable copying for exclusive resources, or implement safe move operations. Destructors should not throw; account for cleanup latency and ensure peripheral operations happen in an allowed context. RAII does not require exceptions or heap allocation, and does not guarantee cleanup after a reset or abrupt termination.

**Interview takeaway:** RAII makes resource ownership explicit and deterministic at scope exit, making error paths simpler and safer.

### What are smart pointers? Explain unique_ptr, shared_ptr and weak_ptr, including their runtime overhead. {M}

Smart pointers are RAII types that express ownership or observation of dynamically managed objects.

| Type | Ownership | Typical runtime and memory overhead |
|---|---|---|
| std::unique_ptr | Exclusive; movable, not copyable | Often one pointer with stateless deleter; destruction calls deleter |
| std::shared_ptr | Shared ownership | Typically two pointers plus a control block; reference-count updates often use atomic operations |
| std::weak_ptr | Non-owning observer of shared ownership | Usually references same control block; lock() obtains a shared owner if alive |

```cpp
#include <memory>

void example()
{
    auto device = std::make_unique<int>(42);
    auto owner = std::move(device);  // Transfer exclusive ownership

    auto shared = std::make_shared<int>(7);
    std::weak_ptr<int> observer = shared;
    if (auto live = observer.lock()) {
        // Object remains alive while live owns it.
    }
}
```

unique_ptr can use a custom deleter for a memory-pool object or hardware handle instead of the general heap. shared_ptr typically allocates a control block; make_shared often combines object and control-block allocation. It destroys the object when the strong count reaches zero; weak owners may keep the control block alive afterward. weak_ptr helps break ownership cycles. Thread-safe control-block operations do not make the pointed-to object thread-safe.

Actual object sizes and timing depend on the implementation, target and deleter. Destruction can run on whichever thread drops the final owner; avoid unbounded cleanup in ISR or hard real-time paths.

**Interview takeaway:** Prefer unique_ptr for exclusive ownership, references/pointers for non-owning access, and shared_ptr only when shared lifetime is genuinely needed.

### What is placement new? How is it useful in embedded systems? {M}

Placement new constructs a C++ object in storage already supplied by the caller. The standard non-allocating placement new does not allocate heap memory.

```cpp
#include <new>
#include <cstddef>

struct Device {
    explicit Device(int id) : id_(id) {}
    ~Device() { /* Release device resources */ }
    int id_;
};

void example()
{
    alignas(Device) std::byte storage[sizeof(Device)];
    Device* dev = ::new (static_cast<void*>(storage)) Device(3);

    // Use dev here.

    dev->~Device(); // Explicitly end the object's lifetime.
}
```

The supplied storage must be large enough, suitably aligned and valid for the object's lifetime. The destructor must be called when required; do not use ordinary delete for an object constructed in an automatic buffer. Reuse storage only after the relevant lifetime ends, following C++ object-lifetime rules.

Use cases include fixed-size object pools, RTOS static storage, preallocated message buffers and deterministic initialization. It is not a substitute for correct MMIO register access; constructing an ordinary C++ object directly over hardware registers may perform unwanted writes.

**Interview takeaway:** Placement new separates storage allocation from object construction and permits controlled memory usage without a general-purpose heap.

### What are shallow copy and deep copy? Explain copy constructors, move constructors and the Rule of Three, Five and Zero. {M}

A shallow copy duplicates member values, including pointer addresses. A deep copy duplicates the owned resource so each object has independent ownership. Shallow copying a raw owning pointer can cause double-free and dangling pointers; copying a non-owning pointer may be intentional.

| Operation | Purpose |
|---|---|
| Copy constructor | Construct a new object from an existing one |
| Copy assignment | Replace an existing object's value with a copy |
| Move constructor | Construct from an rvalue, often transferring ownership |
| Move assignment | Replace an existing object's value by moving |
| Destructor | Release owned resources |

```cpp
#include <memory>
#include <utility>

class Buffer {
    std::unique_ptr<int> value_;
public:
    explicit Buffer(int n) : value_(std::make_unique<int>(n)) {}

    Buffer(const Buffer& other)
        : value_(other.value_ ?
                 std::make_unique<int>(*other.value_) : nullptr) {}

    Buffer& operator=(const Buffer& other)
    {
        if (this != &other) {
            Buffer copy(other);
            value_.swap(copy.value_);
        }
        return *this;
    }

    Buffer(Buffer&&) noexcept = default;
    Buffer& operator=(Buffer&&) noexcept = default;
    ~Buffer() = default;
};
```

Here copying creates independent storage; moving transfers ownership without allocating. A moved-from object remains valid but its state is defined by its type.

- **Rule of Three:** If you need a custom destructor, copy constructor or copy assignment, consider all three.
- **Rule of Five:** Also consider move construction and move assignment.
- **Rule of Zero:** Prefer members that already manage resources, so custom special member functions are unnecessary.

For embedded firmware, prefer fixed arrays or exclusive handles; delete copy operations for hardware resources that cannot safely be duplicated. Deep copies may consume time and memory; moving an inline fixed-size array may still copy every element.

**Interview takeaway:** Copying and moving express ownership semantics. Use Rule of Zero whenever possible and make hardware resource ownership explicit.

### What is the difference between compile-time and runtime polymorphism? {E}

Polymorphism means providing a common interface with different implementations.

| Feature | Compile-time polymorphism | Runtime polymorphism |
|---|---|---|
| Resolution | Compile-time | Dynamic type at runtime |
| Mechanisms | Overloading, templates, CRTP | Virtual functions |
| Dispatch | Typically direct; can inline | Typically indirect; may be devirtualized |
| Flexibility | Types known during compilation | Implementation can be selected at runtime |
| Cost | Potential template instantiation code growth | Possible vptr, vtable and indirect-call cost |

```cpp
template<class Bus>
void send(Bus& bus)
{
    bus.write(0x55);
}

struct IBus {
    virtual void write(unsigned value) = 0;
    virtual ~IBus() = default;
};

void send_dynamic(IBus& bus)
{
    bus.write(0x55);
}
```

A fixed Cortex-M firmware can instantiate send() for a known SPI or I2C type, enabling inlining and constant propagation. A Linux application or board family that selects hardware at runtime may benefit from IBus interfaces. Virtual functions do not inherently require heap allocation or RTTI.

**Interview takeaway:** Choose compile-time polymorphism when hardware is known at build time and runtime polymorphism when substitution at runtime is required. Measure the actual footprint and timing.

### What are virtual functions? Explain how vtables and vptrs typically work internally and their memory and performance overhead. {M}

A virtual function allows a call through a base pointer or reference to select an override according to the dynamic type of the object.

```cpp
struct Device {
    virtual void start() = 0;
    virtual ~Device() = default;
};

struct Uart : Device {
    void start() override { /* Enable UART */ }
};

void enable(Device& d)
{
    d.start(); // Calls Uart::start if d refers to a Uart.
}
```

Typical ABI implementation:

```text
Device* / reference
        |
        v
Object [vptr | data members]
        |
        v
Vtable [start function | destructor entries | ...]
        |
        v
Indirect call to selected override
```

The compiler usually initializes the vptr during construction. A virtual call loads the vptr, accesses the function entry at a known slot and branches indirectly, possibly adjusting the this pointer.

- **RAM:** Often one pointer-sized vptr per polymorphic base subobject, plus possible padding (commonly 4 bytes on 32-bit or 8 bytes on 64-bit targets).
- **Flash/read-only storage:** Vtables typically hold function entries and ABI metadata.
- **Performance:** Additional loads and indirect branch may inhibit inlining and affect cache/branch prediction and worst-case timing.
- **Optimization:** Compilers can devirtualize when they prove the dynamic type, especially with final or link-time optimization.

C++ does not require vtables or a particular object layout; multiple inheritance and ABI details can change the cost. Virtual dispatch in constructors/destructors is limited to the class currently being constructed/destructed.

**Interview takeaway:** Virtual functions enable runtime substitution. Vptr/vtable costs are implementation-specific and should be measured using sizeof, map files and disassembly.

### What is a pure virtual function? What is an abstract class, and how can it be used to design hardware abstraction layers? {M}

A pure virtual function is declared using = 0. A class with an unimplemented pure virtual final overrider is abstract and cannot be instantiated directly. Concrete derived classes implement the required interface.

```cpp
#include <cstdint>

class IUart {
public:
    virtual bool write(std::uint8_t data) = 0;
    virtual ~IUart() = default;
};

class BoardUart : public IUart {
public:
    bool write(std::uint8_t data) override
    {
        return board_uart_write(data); // Board-specific API
    }
};

void transmit(IUart& uart)
{
    uart.write(0x55);
}
```

Application code uses IUart without knowing the actual UART registers or platform. A different board driver or a test double can implement the same interface. Objects can be allocated statically or on the stack; heap allocation is unnecessary.

An abstract class may contain data, constructors and implemented methods as well as pure virtual methods. A pure virtual destructor still needs a definition if used.

For real-time firmware with a fixed hardware configuration, a template-based HAL may remove indirect dispatch. A virtual interface is useful when interchangeable implementations are needed at runtime.

**Interview takeaway:** A pure virtual function defines a required interface; an abstract class decouples application logic from hardware-specific implementations.

### Why should a polymorphic base class have a virtual destructor when objects are deleted through base-class pointers? {M}

Deleting a derived object through an ordinary base pointer with a nonvirtual base destructor generally causes undefined behavior. Derived resource cleanup is not guaranteed.

```cpp
struct Driver {
    virtual ~Driver() = default;
};

struct Uart : Driver {
    ~Uart() override
    {
        // Stop UART and release owned resources.
    }
};

void example()
{
    Driver* driver = new Uart;
    delete driver; // Uart destructor, then Driver destructor.
}
```

A virtual destructor allows the delete expression to invoke the appropriate derived destructor and then base destructors. It also helps the implementation select appropriate deallocation behavior.

If polymorphic deletion must not be supported, a protected nonvirtual base destructor is a useful alternative: external callers cannot delete through the base pointer. A base class used only for static polymorphism usually does not need a virtual destructor.

A virtual destructor may add a vptr if the class was not already polymorphic; in an existing polymorphic class it typically adds vtable entries rather than another per-object pointer.

**Interview takeaway:** Use a public virtual destructor for ordinary deletion through base pointers, or explicitly prohibit such deletion with a protected nonvirtual destructor.

### What is the diamond problem in C++? How does virtual inheritance solve it? {H}

The diamond problem occurs when a derived class inherits from two classes that themselves inherit from the same base.

```text
      Device
      /    \
    Rx      Tx
      \    /
     Uart
```

Without virtual inheritance, Uart contains two separate Device base subobjects. Access to Device members or conversion to Device* may be ambiguous.

```cpp
struct Device {
    int id = 0;
};

struct Rx : virtual Device {};
struct Tx : virtual Device {};

struct Uart : Rx, Tx {};

void example()
{
    Uart uart;
    uart.id = 1;      // One shared Device base.
    Device* d = &uart;
    (void)d;
}
```

Virtual inheritance ensures a single shared virtual Device base subobject in the most-derived Uart object. The most-derived class is responsible for initializing virtual bases.

Depending on the ABI, virtual inheritance can introduce extra pointers or offset tables, more complex object layout and additional address adjustments. It is unrelated to whether member functions are virtual.

In embedded HALs, composition or small independent interfaces often provide simpler layout and ownership than a complex inheritance hierarchy.

**Interview takeaway:** Virtual inheritance resolves duplicated base subobjects in a diamond, but its layout and access costs should be evaluated on the target.

### What are the differences between static and dynamic binding? {E}

Binding determines which function implementation a call refers to.

| Feature | Static binding | Dynamic binding |
|---|---|---|
| Selection | Compile-time based on static types | Runtime based on dynamic type for virtual calls |
| Examples | Nonvirtual functions, overload resolution | Virtual function calls |
| Call implementation | Often direct or inlined | Often indirect |
| Embedded use | Fixed hardware implementation | Runtime-selectable driver interface |

```cpp
struct Base {
    void normal() {}
    virtual void run() {}
    virtual ~Base() = default;
};

struct Derived : Base {
    void normal() {}
    void run() override {}
};

void example()
{
    Derived d;
    Base& b = d;

    b.normal(); // Base::normal: static binding
    b.run();    // Derived::run: dynamic binding
}
```

The compiler resolves overloads using static types even for virtual functions; virtual dispatch then selects the final override of the selected virtual function. A qualified call such as b.Base::run() suppresses virtual dispatch. A compiler may devirtualize a virtual call if it can prove its target.

**Interview takeaway:** Nonvirtual calls bind to the implementation determined by the static type, whereas virtual calls normally select the override belonging to the dynamic type.

### Explain const, constexpr, volatile, static and mutable in C++. How are they used in embedded systems? {M}

These keywords control different aspects of values, object access, storage duration and linkage.

| Keyword | Meaning | Embedded use |
|---|---|---|
| const | Prevents modification through that access path | Read-only configuration or register view |
| constexpr | Enables constant evaluation when requirements are met | Compile-time masks, sizes and clock settings |
| volatile | Accesses are observable according to implementation rules | Memory-mapped I/O |
| static | Static storage duration, internal linkage or class-wide member depending on context | Persistent counters and shared driver state |
| mutable | Allows a nonstatic member to change even in a const object | Logical-const bookkeeping or locking |

```cpp
#include <cstdint>

constexpr std::uint32_t enable_mask = 1u << 3;
const std::uint32_t baud_rate = 115200;

void enable(volatile std::uint32_t& reg)
{
    // Only for a register that safely supports read-modify-write.
    reg = reg | enable_mask;
}

class Device {
    mutable unsigned reads_ = 0;
public:
    unsigned status() const
    {
        ++reads_; // Requires synchronization if concurrently accessed.
        return 0;
    }
};
```

A const volatile register view can model a read-only status register. volatile does not provide atomicity, interthread synchronization, cache maintenance or general CPU memory barriers. Use platform MMIO accessors and required barriers. constexpr functions may also execute at runtime; only a constant-expression context requires compile-time evaluation. A local static persists across calls, whereas a static member function has no this pointer. Local static initialization may involve a guard.

**Interview takeaway:** Use constexpr for compile-time configuration, const for read-only access, volatile for hardware access where appropriate, static for persistent/shared state and mutable sparingly for logical constness.

### What are C++ templates? How can templates provide zero-overhead hardware abstraction, and when can they cause code bloat? {M}

Templates define functions or classes parameterized by types, values or other templates. The compiler instantiates suitable versions for the arguments used.

```cpp
#include <cstdint>

template<class Bus>
class Sensor {
    Bus& bus_;
public:
    explicit Sensor(Bus& bus) : bus_(bus) {}

    std::uint8_t read_id()
    {
        return bus_.read_register(0x00);
    }
};
```

Instantiate Sensor<SpiBus> or Sensor<I2cBus> with appropriate bus implementations. The application has a common abstraction while the compiler knows the exact bus type, permitting direct calls, inlining and constant propagation. No vtable or allocation is inherently required.

Non-type template parameters can encode register masks, addresses, buffer sizes or hardware configuration. C++20 concepts or static_assert can reject unsupported configurations at compile time.

**Code bloat:** Multiple type or value combinations can generate separate machine-code instantiations, increasing flash usage and build time. Inlining large functions can increase size too. Share non-template implementation code, limit instantiation combinations, use explicit instantiation where useful, and measure linker output with LTO and size optimization.

**Interview takeaway:** Templates can express static polymorphism without inherent runtime dispatch overhead, but zero overhead is a design goal, not a guarantee of smaller code.

### What is the difference between pointers and references in C++? When should each be used? {E}

A pointer stores a pointer value and can usually be reassigned. A reference is an alias bound to an existing object or function.

| Feature | Pointer | Lvalue reference |
|---|---|---|
| Syntax | T* | T& |
| Nullability | May hold nullptr | Must refer to a valid object/function in correct use |
| Rebinding | Pointer variable can change target | Reference cannot be reseated |
| Access | Dereference with * or -> | Used like the referred-to object |
| Arithmetic | Allowed within appropriate arrays | No reference arithmetic |
| Ownership | Not implied | Not implied |

```cpp
struct Device { void start(); };

void start_required(Device& dev)
{
    dev.start();
}

void start_optional(Device* dev)
{
    if (dev != nullptr)
        dev->start();
}
```

Use references for mandatory non-owning parameters and pointers for optional objects, reseatable handles, buffer access or C APIs. Use std::span for pointer-plus-length views and smart pointers for ownership when appropriate.

A reference may be implemented as a pointer, but the language does not require a separate storage representation. Both pointers and references can dangle if the target lifetime ends. References are not automatically thread-safe.

**Interview takeaway:** Choose based on API semantics: reference for a required alias, pointer for optional/reseatable access, and explicit RAII types for ownership.

### What are C++ exceptions and RTTI? Why are they often disabled in embedded and safety-critical systems? {M}

Exceptions provide nonlocal error propagation via throw, try and catch. When an exception propagates through scopes, stack unwinding normally destroys fully constructed automatic objects. RTTI (run-time type information) supports operations such as typeid and checked dynamic_cast in relevant polymorphic cases.

```cpp
struct Device {
    virtual ~Device() = default;
};
struct Uart : Device {};

bool is_uart(Device* dev)
{
    return dynamic_cast<Uart*>(dev) != nullptr;
}
```

Why teams may disable them:

- Exception handling can add unwind tables, runtime support and failure-path latency; throwing may not have a simple worst-case bound.
- RTTI may add type metadata and runtime type-checking cost.
- Bare-metal runtimes may not support all features; certification or project coding rules may restrict them.
- Error handling across ISRs, C boundaries and real-time tasks needs clear, controlled semantics.

GCC/Clang commonly provide -fno-exceptions and -fno-rtti, but verify compatibility with linked libraries and platform policy. Virtual dispatch and RAII work without RTTI or exceptions. Depending on the toolchain, disabling exceptions changes how some allocation or library failures are handled; do not assume ordinary new returns nullptr.

Alternatives include explicit status codes, result types, std::optional or std::expected (C++23), tagged variants and compile-time polymorphism. Safety-critical software does not universally prohibit exceptions or RTTI; follow the applicable project's requirements.

**Interview takeaway:** Disable these features only as part of a deliberate runtime, timing, footprint and safety policy, with consistent error handling across the codebase.

### Can the C++ Standard Template Library (STL) be used in embedded systems? Which containers are suitable for resource-constrained devices? {M}

Yes. Many standard library facilities are useful in embedded systems, provided their memory, execution time and toolchain requirements are compatible with the target.

| Facility | Memory behavior | Embedded suitability |
|---|---|---|
| std::array | Fixed capacity; inline storage | Fixed buffers |
| std::span (C++20) | Non-owning view | Buffer APIs |
| std::bitset | Fixed number of bits | Flags and bitmaps |
| std::optional | Inline optional value | Explicit result/state handling |
| std::vector | Normally dynamically allocated storage | Bounded capacity and allocation policy needed |
| std::list / std::map | Typically allocate nodes | Often poor for small hard real-time targets |
| std::unordered_map | Buckets and nodes; rehashing | Analyze worst-case behavior |
| std::string | May allocate | Avoid unbounded growth in critical paths |

```cpp
#include <array>
#include <span>
#include <cstdint>

void transmit(std::span<const std::uint8_t> data);

void example()
{
    std::array<std::uint8_t, 4> packet{1, 2, 3, 4};
    transmit(packet);
}
```

Algorithms such as std::find and std::copy can work on fixed buffers without allocating memory themselves. Use fixed-capacity ring buffers or suitable pool/arena allocators where necessary. Reserving a vector prevents reallocations until capacity is exceeded, but does not enforce a maximum size. Check freestanding library support, allocator behavior, exceptions, stack usage and algorithm complexity.

**Interview takeaway:** STL is not inherently unsuitable for embedded systems. Prefer bounded memory, predictable algorithms and facilities that do not require dynamic allocation.

### What is extern "C"? Explain name mangling and how C++ code interacts with existing C-based device drivers and libraries. {E}

C++ supports overloaded functions and namespaces, so compilers commonly encode additional information in external symbol names. This is called name mangling. C APIs use C language linkage and generally follow the platform's C symbol naming and calling conventions.

extern "C" declares C language linkage, allowing C++ code to link to compatible C functions and expose C-callable entry points.

```cpp
// driver.h -- usable from C and C++
#ifndef DRIVER_H
#define DRIVER_H

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

int uart_write(uint8_t byte);

#ifdef __cplusplus
}
#endif

#endif
```

A C++ application can include this header and call uart_write() implemented in a C source file. Conversely, a C++ wrapper can define uart_write() and invoke an internal C++ driver:

```cpp
#include "driver.h"

int uart_write(uint8_t byte)
{
    return cpp_uart_write(byte); // Internal C++ implementation
}
```

The earlier declaration establishes C linkage. Use C-compatible parameter types, opaque handles and explicit lifetime APIs. Do not propagate C++ exceptions across a C ABI or assume class layouts are portable. extern "C" does not compile the function body as C or guarantee compatibility across incompatible toolchains.

**Interview takeaway:** extern "C" is the standard bridge between C++ and C-based HALs, BSPs, RTOS APIs and interrupt entry points when the platform requires C linkage.

### How are global and static C++ objects initialized before main()? What is the static initialization order fiasco? {M}

Objects with static storage duration undergo static initialization (constant initialization when possible, otherwise zero-initialization), followed where needed by dynamic initialization. On typical bare-metal ELF targets, startup code establishes the execution environment, copies .data, clears .bss and invokes constructor routines (often through .init_array) before main(). Exact details depend on the toolchain; the language permits some dynamic initialization to be deferred.

```text
Reset handler
    -> Establish stack and required hardware/runtime state
    -> Copy .data from load image to RAM
    -> Zero .bss
    -> Run required C/C++ initialization routines
    -> main()
```

The static initialization order fiasco occurs when initialization of a global object depends on another global object in a different translation unit whose dynamic initialization order is not guaranteed.

A common solution is a function-local static:

```cpp
Device& get_device()
{
    static Device device;
    return device;
}
```

It is initialized on first use, with thread-safe initialization under the usual C++11-and-later rules. Initialization may involve guard synchronization and recursive initialization is unsafe. For MCU firmware, an explicit startup sequence is often better: initialize clocks and pins first, then dependent drivers, then interrupts/tasks. Prefer constant initialization where possible; C++20 constinit enforces static initialization for eligible variables without making them const.

**Interview takeaway:** Do not assume arbitrary globals across translation units are initialized in dependency order. Make hardware startup dependencies explicit.

### What is the difference between volatile, std::atomic and mutexes? Explain their roles in interrupt handling and multithreaded applications. {M}

volatile describes observable accesses, atomic operations synchronize access to an atomic object, and mutexes protect a critical section or shared invariant.

| Feature | volatile | std::atomic | Mutex |
|---|---|---|---|
| Typical purpose | MMIO access | Atomic shared-state operations | Mutual exclusion for larger operations |
| Atomic read-modify-write | No | Yes, for supported operations | Protected by locking |
| Interthread synchronization | No | Yes, with appropriate memory order | Yes, via lock/unlock |
| May block | Not a locking mechanism | Some implementations may use locks | Yes |
| ISR use | Appropriate for MMIO per platform | Only if platform guarantees suitable ISR safety | Generally avoid blocking mutexes |

```cpp
#include <atomic>

std::atomic<bool> ready{false};

void producer()
{
    // Publish data before signaling.
    ready.store(true, std::memory_order_release);
}

bool consumer()
{
    return ready.load(std::memory_order_acquire);
}
```

Release/acquire can publish earlier writes when the acquire observes the release (or appropriate release sequence). The example assumes proper ownership of the data and no concurrent reuse. memory_order_relaxed provides atomicity but not the same publication ordering.

In an ISR-to-task design, prefer the RTOS's documented ISR-safe notification or queue APIs. If using atomics, verify lock freedom, interrupt/platform semantics and bounded timing; even a lock-free operation is not necessarily wait-free. For task-to-task complex data, use a mutex with appropriate priority policy. On bare metal, short interrupt-masked critical sections may be needed; masking local interrupts alone does not synchronize other cores.

**Interview takeaway:** volatile is not a substitute for atomic operations, locks, memory barriers or cache coherency. Select synchronization according to execution context and shared invariant.

### How do C++ threads, mutexes, condition variables and lock guards work? What challenges arise when using them in real-time systems? {M}

std::thread represents a thread of execution, std::mutex protects shared state, std::condition_variable allows a thread to wait for a condition, and std::lock_guard / std::unique_lock manage lock ownership using RAII.

| Facility | Purpose |
|---|---|
| std::thread | Start and manage a thread; join before destruction unless detached |
| std::mutex | Exclusive access to a shared resource |
| std::lock_guard | Scope-based mutex ownership |
| std::unique_lock | Movable lock with explicit lock/unlock, suitable for condition-variable waits |
| std::condition_variable | Sleep until notified or a timed wait expires, then recheck a predicate |

```cpp
#include <mutex>
#include <condition_variable>

std::mutex m;
std::condition_variable cv;
bool ready = false;

void producer()
{
    {
        std::lock_guard<std::mutex> lock(m);
        ready = true;
    }
    cv.notify_one();
}

void consumer()
{
    std::unique_lock<std::mutex> lock(m);
    cv.wait(lock, [] { return ready; });
    // Process the event while holding the lock.
    ready = false;
}
```

The wait atomically releases the mutex and blocks, then reacquires it before returning. The predicate handles spurious wakeups and notifications occurring before the wait. A boolean event can coalesce multiple signals; use a bounded queue or counter if every event must be processed.

Real-time challenges include priority inversion, deadlock, unbounded blocking, scheduler jitter, thread stack consumption and possible allocation during thread creation. C++ standard thread APIs do not guarantee real-time scheduling or priority inheritance. Use the target OS/RTOS's supported scheduling and ISR-safe APIs, bounded queues, short critical sections and a consistent lock order. Prefer creating threads during startup. On C++20 targets, std::jthread offers automatic joining and cooperative stop support, but joining can still block.

**Interview takeaway:** Standard concurrency primitives improve correctness, but deterministic scheduling and bounded latency depend on the OS, implementation and system design.

### How would you design a reusable C++ hardware abstraction layer for UART, SPI, I2C and GPIO without introducing unnecessary runtime overhead? {H}

Separate application logic, peripheral interfaces, platform-specific implementations and low-level register access. Choose static polymorphism when hardware is known at build time, and use virtual interfaces only where runtime substitution is required.

```text
Application / sensor driver
          |
          v
Typed HAL interfaces (UART / SPI / I2C / GPIO)
          |
          v
Board-specific implementation
          |
          v
Vendor HAL / BSP / MMIO / IRQ / DMA
```

Example: compile-time SPI abstraction with a reusable sensor driver.

```cpp
#include <cstdint>
#include <span>

enum class Status { ok, timeout, io_error };

template<class Spi, class Gpio>
class Sensor {
    Spi& spi_;
    Gpio& cs_;

    struct Select {
        Gpio& pin;
        explicit Select(Gpio& p) : pin(p) { pin.low(); }
        ~Select() { pin.high(); }
        Select(const Select&) = delete;
        Select& operator=(const Select&) = delete;
    };

public:
    Sensor(Spi& spi, Gpio& cs) : spi_(spi), cs_(cs) {}

    Status read(std::span<const std::uint8_t> tx,
                std::span<std::uint8_t> rx)
    {
        Select guard(cs_);
        return spi_.transfer(tx, rx); // Synchronous, bounded transfer.
    }
};
```

The same Sensor template can work with different SPI/GPIO implementations or test doubles. The compiler can inline calls without a vtable. For asynchronous DMA, keep buffers and chip-select ownership alive until completion, not just until the initiating function returns.

Design rules:

- Give UART explicit transmit/receive operations, SPI explicit full-duplex transaction semantics, I2C address and combined-transfer support, and GPIO typed direction/level operations.
- Use fixed buffers and non-owning views; define buffer lifetimes, DMA alignment and cache maintenance.
- Keep MMIO access in platform-specific code using correct register semantics and memory barriers.
- Define initialization order, timeouts, error codes, interrupt ownership, bus locking and power management.
- Avoid unnecessary heap allocation, deep hierarchies and excessive template instantiations.
- Test against fake buses, then validate on hardware using a logic analyzer and timing measurements.

**Interview takeaway:** A good HAL hides hardware details without hiding ownership, timing or errors. Static polymorphism enables low-overhead abstraction; select dynamic dispatch only when flexibility justifies it.

### How would you optimize a C++ application for deterministic execution, low memory consumption, small binary size and real-time performance on an embedded target? {H}

Start with explicit timing, RAM, flash and power budgets. Optimize measured bottlenecks rather than disabling C++ features indiscriminately.

| Goal | Techniques |
|---|---|
| Deterministic execution | Bound loops, retries, allocation and blocking; use fixed-capacity queues and deadlines |
| Low RAM | Fixed buffers, right-sized task stacks, explicit ownership, memory pools and non-owning views |
| Small binary | Measure template instantiations; use size optimization, LTO and dead-section removal where supported |
| Low latency | Short ISRs, deferred processing, DMA, minimal copying, appropriate interrupt priorities |
| Predictable concurrency | Bounded critical sections, priority inheritance where supported, avoid unbounded waits |

#### 1. Memory and ownership

Allocate predictable resources during initialization. Prefer stack or static storage where appropriate, but measure stack high-water marks. Use RAII for resources, move ownership instead of copying large dynamically owned buffers, and avoid shared_ptr when ownership is exclusive. Moving a fixed inline array may still copy its elements.

#### 2. Compiler and linker

Compare -O2, -Os or other supported optimization levels. Evaluate -flto, -ffunction-sections, -fdata-sections and linker garbage collection (--gc-sections) where appropriate. Verify that interrupt vectors and registration tables are retained by the linker script. Decide whether exceptions and RTTI are required based on the project policy and library dependencies. Avoid assuming that inlining always reduces size or latency.

#### 3. Real-time hardware

Keep ISR work short and transfer noncritical processing to tasks. Use DMA for suitable large transfers, respecting coherency, alignment, cache maintenance and buffer ownership. Avoid unnecessary copies, blocking calls and logging in deadline-critical paths. Account for memory bus contention, cache misses, interrupt nesting and frequency changes.

#### 4. Measure and validate

Inspect the linker map, section sizes and symbol sizes (for example arm-none-eabi-size, nm and objdump on compatible targets). Use cycle counters, GPIO toggles and oscilloscopes, RTOS trace tools, stack monitoring and worst-case workload tests. Check scheduling response times and worst-case execution time with interference and contention; average timing is insufficient for hard real-time guarantees.

**Interview takeaway:** Optimize for bounded behavior first, then measured RAM, flash and execution time. A carefully chosen subset of modern C++ can provide abstraction and safety without sacrificing real-time performance.

### What are lvalues, rvalues, lvalue references and rvalue references in C++? {M}

Value categories describe expressions, not simply whether a variable is located in memory.

| Category | Meaning | Example |
|---|---|---|
| lvalue | Expression identifying an object or function, not an xvalue | x, *ptr |
| prvalue | Expression computing a value or initializing an object | 42, Device{} |
| xvalue | Expression identifying an object whose resources may be reused | std::move(x) |

An rvalue is a prvalue or xvalue; a glvalue is an lvalue or xvalue.

```cpp
#include <utility>

int x = 10;
int& a = x;             // lvalue reference
const int& b = 20;      // Binds temporary; lifetime extended here
int&& c = 30;           // rvalue reference

void example()
{
    int&& d = std::move(x); // Refers to x; no data moved
    // The expression d itself is an lvalue because it is named.
}
```

A nonconst lvalue reference normally binds to an lvalue; an rvalue reference binds to an appropriate rvalue. A const lvalue reference can bind to many rvalues. A deduced T&& in an appropriate template context is a forwarding reference and can bind to either category via reference collapsing.

For embedded drivers, use references for mandatory resources, rvalue references to transfer exclusive ownership of DMA buffers or handles, and const references to avoid copying large configuration objects. Binding a reference does not by itself transfer ownership.

**Interview takeaway:** lvalues identify objects, rvalues include temporary values and expiring expressions, and reference categories enable efficient overload selection and ownership transfer.

### What is move semantics? How does std::move() work internally, and does it actually move data? {M}

Move semantics lets an object initialize or assign from an rvalue, allowing an implementation to transfer ownership rather than duplicate expensive resources.

std::move does not itself move data. It casts its argument to an rvalue reference (an xvalue expression), enabling overload resolution to select a move operation.

```cpp
#include <type_traits>

template<class T>
constexpr std::remove_reference_t<T>&& my_move(T&& t) noexcept
{
    return static_cast<std::remove_reference_t<T>&&>(t);
}
```

Example with an exclusive buffer:

```cpp
#include <memory>
#include <utility>

auto a = std::make_unique<int[]>(128);
auto b = std::move(a); // unique_ptr move transfers ownership
// a is now null; b owns the allocation.
```

A move constructor typically transfers a pointer or handle, but the actual behavior is defined by the type. Moving an inline array can require moving every element, and moving a const object often selects a copy instead. A moved-from standard library object is generally valid but unspecified unless a stronger guarantee is documented.

In an embedded DMA pool, a move-only handle can transfer responsibility for releasing the buffer without copying its payload. Hardware must have stopped using the buffer before its ownership permits reuse. Prefer noexcept move operations when they truly cannot fail.

**Interview takeaway:** std::move is a cast, not a memory copy or transfer. The selected constructor or assignment operator determines what happens.

### What is the difference between pass by value, pass by reference and pass by pointer? {E}

These parameter styles determine whether a function receives its own value or accesses an existing object.

| Feature | Value (T) | Reference (T&) | Pointer (T*) |
|---|---|---|---|
| Parameter | Independent object | Alias | Copy of pointer value |
| Modify caller object | Not directly | Yes | Yes, through dereference |
| Optional target | Not applicable | Normally no | Can be null |
| Copy cost | Depends on type and optimization | No object copy required | No object copy required |

```cpp
void by_value(int x) { ++x; }
void by_reference(int& x) { ++x; }
void by_pointer(int* x)
{
    if (x)
        ++*x;
}
```

For embedded systems, pass small scalar values and register masks by value. Pass large immutable configuration objects as const T&, and mandatory mutable driver objects as T&. Use pointers for optional resources or C API interoperability. Pass a pointer by reference (T*&) if the function must reseat the caller's pointer.

For buffers, std::span conveys both pointer and length without owning the memory. References and pointers can introduce aliasing and do not automatically guarantee better code generation than passing small values.

**Interview takeaway:** Choose value for independent data, reference for required aliasing, and pointer for optional or reseatable access. Measure performance rather than assuming one mechanism is always faster.

### Explain static_cast, dynamic_cast, const_cast and reinterpret_cast. When should each be used in embedded systems? {M}

C++ named casts make the purpose and risk of a conversion explicit.

| Cast | Purpose | Key limitation |
|---|---|---|
| static_cast | Well-defined numeric and related-type conversions | Narrowing can lose information; downcasts require correct dynamic type |
| dynamic_cast | Checked runtime conversion within polymorphic hierarchies | RTTI typically required for down/cross casts |
| const_cast | Add or remove const/volatile qualifiers | Modifying an originally const object is undefined |
| reinterpret_cast | Low-level conversions such as integer-to-pointer | Does not make an arbitrary address or type access valid |

```cpp
#include <cstdint>

enum class Mode : unsigned { idle, active };
unsigned mode = static_cast<unsigned>(Mode::active);

struct Device { virtual ~Device() = default; };
struct Uart : Device {};
Uart* as_uart(Device* d)
{
    return dynamic_cast<Uart*>(d); // nullptr on failed pointer cast
}

volatile std::uint32_t* reg(std::uintptr_t address)
{
    return reinterpret_cast<volatile std::uint32_t*>(address);
}
```

For MMIO, the last conversion is meaningful only when the platform defines the address mapping, access width and alignment. Use vendor/OS accessors, correct barriers and register semantics. Do not use const_cast to write read-only registers or remove volatile from actual volatile objects. Use memcpy or std::bit_cast (C++20, with its constraints) for representation conversions instead of unsafe type punning.

**Interview takeaway:** Prefer static_cast for intentional normal conversions, dynamic_cast for checked polymorphic conversion when supported, and restrict const_cast/reinterpret_cast to carefully justified low-level interfaces.

### What are inline functions? What is the difference between inline functions and macros? {E}

An inline function is a normal typed C++ function with special definition/linkage rules. The inline keyword allows qualifying identical definitions in multiple translation units, typically through a header. It does not force the compiler to substitute the function body at each call.

| Feature | Inline function | Macro |
|---|---|---|
| Processing | Compiler | Preprocessor token substitution |
| Type checking | Yes | Expansion checked only in resulting code |
| Evaluation | Arguments evaluated once per call | May evaluate arguments repeatedly |
| Scope | C++ scope rules | Preprocessor visibility |
| Debugging | Usually easier | Expanded text can obscure intent |

```cpp
#define SQUARE(x) ((x) * (x))

inline unsigned square(unsigned x)
{
    return x * x;
}

// SQUARE(i++) is unsafe: repeated unsequenced modifications.
// square(i++) evaluates the argument once.
```

For register masks, prefer constexpr functions and typed constants. Macros remain useful for conditional compilation, include guards and platform-specific configuration. The compiler may inline a function without the keyword or emit a call for an inline function. Excessive inlining can increase flash footprint and instruction-cache pressure.

**Interview takeaway:** Inline functions provide type safety and ordinary function semantics. Use macros for preprocessing requirements, not as a default replacement for small functions.

### What are lambda expressions in C++? Explain capture by value and capture by reference, along with their memory overhead. {M}

A lambda expression creates a callable object of a unique, unnamed closure type. It is useful for small callbacks, predicates and deferred operations.

```cpp
int threshold = 100;
auto above = [threshold](int sample) {
    return sample > threshold;
};
auto update = [&threshold](int value) {
    threshold = value;
};
```

| Capture | Meaning | Typical overhead |
|---|---|---|
| [] | No capture | No captured state; standalone closure typically at least one byte |
| [x] | Copy x into closure | Storage for captured value and padding |
| [&x] | Refer to original x | Often pointer-sized storage, implementation-dependent |
| [this] | Capture current object pointer | Typically one pointer; does not extend object lifetime |

A value capture can be expensive for large objects; a reference capture can dangle when callbacks outlive local variables. Capturing a pointer by value does not extend the pointed-to object's lifetime. A noncapturing lambda can convert to a compatible function pointer; a capturing lambda generally needs a context-aware callback API or callable wrapper.

Direct/template invocation can inline with no inherent dispatch overhead. std::function may introduce type erasure, indirect calls and allocation depending on the implementation and closure size.

**Embedded example:** register a statically owned callback for a peripheral, ensure its context outlives asynchronous DMA or interrupt completion, and keep ISR callback work bounded.

**Interview takeaway:** Lambdas are ordinary callable objects. Their storage and timing depend on captures and how they are invoked, not on lambda syntax alone.

### What are friend functions and friend classes? When should they be used? {E}

A friend declaration grants a particular function or class access to another class's private and protected members without making those members public.

```cpp
class RegisterMask {
    unsigned bits_;
public:
    explicit RegisterMask(unsigned bits) : bits_(bits) {}

    friend RegisterMask operator|(RegisterMask a, RegisterMask b)
    {
        return RegisterMask(a.bits_ | b.bits_);
    }
};

class DmaChannel {
    friend class DmaController;
    unsigned channel_id_ = 0;
};
```

The nonmember operator can read both private masks. DmaController can manage internal state of DmaChannel while ordinary callers use its public interface.

Friendship is neither reciprocal, transitive nor inherited automatically. It does not make a friend function a member function, add storage to the object, or introduce inherent runtime overhead.

Use friendship for tightly coupled resource managers, factories, operators and limited implementation helpers when a public interface would expose invalid operations. Avoid granting broad access merely to bypass encapsulation. Prefer a small, well-defined public API when possible.

**Interview takeaway:** Friendship provides selective compile-time access control. It can preserve a narrow public HAL interface, but excessive use increases coupling.

### What is the difference between enum and enum class? Which is more suitable for hardware register definitions? {E}

Both declare enumeration types. enum class (scoped enumeration) provides stronger scoping and prevents implicit conversion to integers.

| Feature | enum | enum class |
|---|---|---|
| Enumerator scope | Enclosing scope (unscoped) | Enumeration scope |
| Implicit integer conversion | Usually available | No |
| Underlying type | Can specify; otherwise chosen under language rules | int by default; can specify |
| Type safety | Easier to mix with integers | Explicit conversion required |

```cpp
#include <cstdint>

enum class UartParity : std::uint32_t {
    none = 0u,
    even = 1u << 4,
    odd  = 2u << 4
};

constexpr std::uint32_t parity_mask = 3u << 4;

std::uint32_t set_parity(std::uint32_t value, UartParity parity)
{
    return (value & ~parity_mask) |
           static_cast<std::uint32_t>(parity);
}
```

Using a fixed underlying type and scoped names is valuable for register fields and driver states. Scoped enumerations do not automatically support bitwise operators; implement explicit, type-safe flag operations if needed. An enum value is not itself an MMIO access; actual hardware updates must follow register semantics, width and synchronization requirements. Validate values derived from untrusted inputs.

**Interview takeaway:** Prefer enum class for typed hardware configuration and states; use explicit conversions at the hardware boundary.

### How is a C++ object laid out in memory? Explain padding, alignment, member variables and inherited members. {M}

An object representation occupies sizeof(T) bytes, including any padding. Its layout depends on member types, alignment, inheritance, target ABI and compiler options.

```cpp
#include <cstdint>
#include <cstddef>

struct Sample {
    std::uint8_t tag;
    std::uint32_t value;
    std::uint16_t flags;
};
```

On a common ABI where uint32_t is aligned to 4 bytes:

```text
Offset 0:    tag (1 byte)
Offset 1-3:  padding
Offset 4-7:  value
Offset 8-9:  flags
Offset 10-11: tail padding
sizeof(Sample) = 12; alignof(Sample) = 4
```

Padding enables correctly aligned members and array elements. Reordering members from larger alignment to smaller may reduce padding. Static data members and ordinary member functions are not stored in each object. Base subobjects contribute to layout, possibly using empty-base optimization or tail padding under ABI rules. Polymorphic classes typically contain hidden virtual-table pointers, and multiple/virtual inheritance can make layout more complex.

Use sizeof, alignof and offsetof for standard-layout types, plus compiler layout reports. Do not assume identical layout across compilers or architectures. Avoid blindly packing structs: unaligned accesses can be slower or fault. For wire protocols use explicit serialization, and for register layouts validate offsets and access semantics.

**Interview takeaway:** C++ object size is not simply the sum of member sizes. ABI, alignment, padding and inheritance must be considered for embedded RAM and hardware interfaces.

### What is the size of an empty class in C++? Why is it not zero? {E}

A complete object of an empty class has nonzero size. On most implementations sizeof(Empty) is 1 byte, although C++ does not mandate exactly one.

```cpp
struct Empty {};

static_assert(sizeof(Empty) >= 1);

Empty objects[2]; // Distinct complete array elements
```

The nonzero size allows distinct complete objects and array elements to have distinct addresses and gives pointer arithmetic a meaningful stride.

However, a base class subobject may occupy no additional storage through empty base optimization (EBO).

```cpp
struct Policy {};
struct Driver : Policy {
    int state;
};

struct Driver2 {
    [[no_unique_address]] Policy policy; // C++20
    int state;
};
```

On typical implementations Driver and Driver2 can have the same size as int. These layout optimizations have conditions and are not universal. An empty class containing a virtual function is not an empty class in this sense and commonly has a vptr.

For embedded C++, stateless policy types and stateless custom deleters can often be represented without increasing an enclosing object's size.

**Interview takeaway:** Complete empty objects require nonzero size, but empty base subobjects and eligible no_unique_address members can avoid additional storage.

### What is the difference between object lifetime, scope and storage duration? {M}

Scope describes where a name is visible. Storage duration describes how long its storage is available. Lifetime describes when an object exists and can be used according to C++ object-lifetime rules.

| Concept | Meaning |
|---|---|
| Scope | Region where a declaration's name can be found |
| Storage duration | Automatic, static, thread or dynamic storage duration |
| Object lifetime | Begins when suitable storage and required initialization are complete, subject to language rules; ends on destruction, release or reuse of storage |

```cpp
void example()
{
    int local = 0;         // Block scope, automatic storage
    static int count = 0;  // Block scope, static storage
    int* p = new int(5);   // p is automatic; *p is dynamic
    delete p;              // Allocated object's lifetime ends
}
```

A local static's name is scoped to its block, but its initialized object normally remains alive until program termination. A pointer may go out of scope without freeing its allocation. Placement new can start a new object lifetime within existing storage, so the storage may outlive multiple objects. For class types, lifetime formally ends when the destructor call starts; special rules allow access during construction and destruction.

For embedded drivers, ensure an asynchronously accessed DMA buffer outlives the transfer. A local buffer is unsafe if the function returns before the hardware finishes accessing it.

**Interview takeaway:** Scope is name visibility, storage duration concerns storage, and lifetime concerns the validity of the object itself. They are related but not interchangeable.

### What are dangling pointers, dangling references, memory leaks and use-after-free errors? How do you detect them? {M}

These are common memory and ownership problems.

| Problem | Meaning |
|---|---|
| Dangling pointer | Pointer refers to storage/object that is no longer valid for the intended access |
| Dangling reference | Reference refers to an object whose lifetime has ended |
| Memory leak | Allocated resources are no longer reachable or released as required |
| Use-after-free | Access through a pointer/reference after the allocation has been freed |

```cpp
int* p = new int(10);
delete p;
// *p = 20;  // Undefined behavior: use-after-free
p = nullptr;
```

Returning a reference to an ordinary local variable is another common lifetime error. Setting one pointer to nullptr after deletion does not fix other aliases.

#### Detection

- On a supported host or embedded Linux target, use AddressSanitizer (ASan), LeakSanitizer, Valgrind and static analysis as applicable.
- On an MCU, enable allocator integrity checks, allocation/free tracing, buffer canaries, stack guards and MPU protection.
- Inspect fault registers, backtraces, heap metadata and suspicious addresses with GDB/JTAG. Hardware watchpoints can catch the writer that corrupts a known location.

#### Prevention

Prefer RAII, unique ownership, fixed buffers and bounded pools. Make non-owning references and asynchronous callback lifetimes explicit. Cancel and synchronize pending work before releasing objects. Remember that an ISR or DMA engine may access a buffer after the initiating function returns.

**Interview takeaway:** Diagnose the first invalid operation rather than the later crash. Make ownership and lifetime explicit, and use the most suitable memory checker for the target.

### What is object slicing in C++? How can it be prevented? {M}

Object slicing occurs when a derived object is copied or otherwise converted into a separate base object by value. Derived-specific state and dynamic type are not preserved in that base object.

```cpp
struct Device {
    virtual int type() const { return 0; }
    virtual ~Device() = default;
};
struct Uart : Device {
    int baud = 115200;
    int type() const override { return 1; }
};

void by_value(Device d) { d.type(); } // Base object
void by_ref(const Device& d) { d.type(); } // Dynamic type retained

void example()
{
    Uart uart;
    by_value(uart); // Slices UART-specific state
    by_ref(uart);   // Calls Uart::type()
}
```

The same issue occurs when inserting derived objects into a container of base objects. Assigning through a base reference can update just the base subobject, which may also violate invariants.

Use base references or pointers for polymorphic APIs. Use a container of owning smart pointers only if dynamic ownership fits the system; otherwise use statically owned instances and a fixed array of non-owning base pointers. Making a base abstract, restricting its copying or using a tagged variant of concrete types can prevent accidental slicing.

**Interview takeaway:** Pass polymorphic objects by reference or pointer, not by base-class value, unless intentionally copying only the base state.

### In what order are constructors and destructors called in multilevel and multiple inheritance? {M}

Construction proceeds from base subobjects to members and then the derived constructor body. Destruction reverses successful construction order.

For a most-derived object, the order is:

1. Virtual bases (depth-first, left-to-right traversal of the inheritance graph).
2. Direct nonvirtual bases in base-specifier declaration order.
3. Nonstatic data members in class declaration order.
4. Constructor body.

```cpp
struct A {};
struct B : A {};
struct C {};
struct Resource {};

struct Driver : B, C {
    Resource clock;
    Resource dma;
    Driver() : B{}, C{}, clock{}, dma{} {}
};
```

The construction order is A, B, C, clock, dma, Driver constructor body. Destruction begins with Driver destructor body, then dma, clock, C, B and A.

The initializer-list spelling order does not change base or member initialization order. The most-derived constructor initializes virtual bases. If construction fails by throwing, already constructed subobjects are destroyed in reverse order.

In firmware, declare prerequisite resources before dependent resources: for instance, a clock guard before a DMA channel guard so DMA shuts down before the clock is disabled. Avoid calling overridable functions expecting most-derived behavior during base construction/destruction.

**Interview takeaway:** Base and member declaration order controls initialization, and reverse destruction supports safe resource dependency management.

### What is a memory pool? How can custom memory allocators improve deterministic memory allocation in embedded C++? {H}

A memory pool reserves a fixed region and divides it into reusable blocks. A fixed-size free-list pool can allocate and release a block with a bounded number of bookkeeping operations, avoiding general heap searches and external fragmentation within that size class.

```text
Preallocated storage:
[Block 0][Block 1][Block 2][Block 3]
Free list: 0 -> 2 -> 3 -> end
Allocated: block 1
allocate(): pop head
release():  push block back
```

Illustrative single-context pool for a fixed number of aligned raw blocks:

```cpp
#include <cstddef>

template<class T, std::size_t N>
class Pool {
    static_assert(N > 0);
    struct Slot { alignas(T) std::byte bytes[sizeof(T)]; };
    Slot slots_[N];
    std::size_t free_[N];
    std::size_t count_ = N;
public:
    Pool()
    {
        for (std::size_t i = 0; i < N; ++i)
            free_[i] = i;
    }
    Pool(const Pool&) = delete;
    Pool& operator=(const Pool&) = delete;

    void* acquire(std::size_t& id)
    {
        if (count_ == 0)
            return nullptr;
        id = free_[--count_];
        return slots_[id].bytes;
    }

    // Caller must supply a valid, currently allocated id exactly once.
    void release(std::size_t id)
    {
        free_[count_++] = id;
    }
};
```

Construct objects in acquired storage using placement new or std::construct_at (C++20); destroy them before returning the block. A production pool must validate ownership, reject double-free, enforce synchronization and keep the pool alive longer than its objects. The example intentionally omits these checks.

Allocation/release bookkeeping is O(1); initialization is O(N); storage is O(N). Object construction, locking and hardware interference can still affect total latency. Multiple size classes reduce internal waste; bounded capacity requires a defined exhaustion policy. C++ allocator-aware containers or std::pmr resources can integrate custom storage, subject to toolchain support and container growth behavior.

**Interview takeaway:** Pools improve predictability by making allocation capacity and bookkeeping bounded. Correct alignment, object lifetime, concurrency and exhaustion handling remain essential.

### What are memory alignment, alignas and alignof? Why are they important for DMA buffers, cache lines and hardware registers? {M}

Alignment specifies the address boundary required for an object. For example, an object with 4-byte alignment must be placed at an address satisfying that alignment. alignof(T) returns the alignment requirement of a type; alignas specifies a suitable stronger alignment for an object or type.

```cpp
#include <cstdint>
#include <cstddef>

struct Descriptor {
    std::uint32_t address;
    std::uint32_t length;
};

static_assert(alignof(Descriptor) >= alignof(std::uint32_t));

// Example only: assume this target requires 64-byte DMA alignment.
alignas(64) std::byte dma_buffer[256];
```

| Area | Why alignment matters |
|---|---|
| CPU loads/stores | Misaligned accesses may be slower or fault |
| DMA | Controllers can require aligned addresses, lengths and descriptors |
| Cache | Cache maintenance is often performed at cache-line granularity |
| MMIO | Hardware may require naturally aligned, exact-width accesses |

For noncoherent DMA, use appropriately isolated buffers, round cache-maintenance ranges according to the platform, and follow the DMA ownership and cache synchronization API. Alignment alone does not ensure physical contiguity, DMA addressability, coherency or correct memory attributes. Cache-line sizes and DMA requirements are hardware-specific. Linux drivers should use the DMA mapping API instead of assuming a virtual pointer is a DMA address.

Check size and alignment using static_assert, verify linker placement for special sections, and do not force packed layouts unless the protocol and target require them.

**Interview takeaway:** Alignment is a correctness requirement as well as a performance consideration. Use target-specific DMA and MMIO rules rather than assuming alignas solves all hardware constraints.

### Explain the complete C++ compilation process, including preprocessing, compilation, assembly and linking. {E}

A typical native C++ build transforms source files into object files and links them into an executable or firmware image.

```text
.cpp + included headers
          |
     Preprocessing
          v
.i / .ii (expanded source)
          |
     Compilation
          v
.s (target assembly)
          |
       Assembly
          v
.o (relocatable object)
          |
Linker + startup objects + libraries + linker script
          v
ELF executable / firmware
          |
     objcopy (if needed)
          v
.bin / .hex
```

| Stage | Main work |
|---|---|
| Preprocessing | Includes headers, expands macros and processes conditional compilation |
| Compilation | Parses C++, checks types, instantiates templates, optimizes and generates target instructions |
| Assembly | Encodes instructions into object sections, symbols and relocations |
| Linking | Resolves symbols, lays out sections, applies relocations and creates the executable |

Example using a compatible Arm GNU bare-metal toolchain (target flags and startup files depend on the board):

```sh
arm-none-eabi-g++ -mcpu=cortex-m4 -mthumb -E main.cpp -o main.ii
arm-none-eabi-g++ -mcpu=cortex-m4 -mthumb -S main.ii -o main.s
arm-none-eabi-g++ -mcpu=cortex-m4 -mthumb -c main.s -o main.o
arm-none-eabi-g++ -mcpu=cortex-m4 -mthumb -T board.ld main.o startup.o -o firmware.elf
arm-none-eabi-objcopy -O binary firmware.elf firmware.bin
```

Compilers may combine stages internally. The linker script defines flash/RAM regions and placement of sections such as .text, .data, .bss, vector tables and constructor arrays. Startup code initializes memory and runtime before main(). LTO may defer optimization and code generation until linking.

**Interview takeaway:** Understand each build stage to distinguish syntax/type errors, missing symbols, relocation problems and incorrect firmware memory placement.

### What is the One Definition Rule (ODR)? What causes multiple-definition and undefined-reference linker errors? {M}

The One Definition Rule constrains how C++ entities are defined within and across translation units. Ordinary non-inline functions and variables that are odr-used generally require one program-wide definition. Classes, templates and eligible inline entities may have equivalent definitions in multiple translation units under specific ODR conditions.

Incorrect header:

```cpp
// driver.h
int counter = 0; // Multiple definitions if included by several .cpp files
```

Correct alternatives:

```cpp
// driver.h
extern int counter;
void start_driver();

// driver.cpp
int counter = 0;
void start_driver() {}
```

A C++17 inline variable defined in a header is another option: inline int counter = 0;.

| Error | Typical causes |
|---|---|
| Multiple definition | Non-inline definition in a shared header; duplicate object/library symbols |
| Undefined reference | Declaration without linked definition; missing library/object; signature or linkage mismatch; template definition unavailable |
| Silent ODR violation | Non-equivalent class/inline/template definitions across translation units, possibly due to inconsistent macros |

Include guards prevent repeated inclusion within one translation unit, not duplicate external definitions across translation units. GNU-style static archive ordering can also affect symbol resolution. Use nm -C, linker map files, readelf and the actual link command to investigate. Some ODR violations require no diagnostic.

**Interview takeaway:** Keep declarations and definitions appropriately separated, use inline and templates correctly in headers, and ensure compatible build flags and C/C++ linkage across modules.

### What is template specialization? Explain full and partial template specialization. {M}

Template specialization provides a different implementation for particular template arguments.

```cpp
template<class T>
struct Traits {
    static constexpr bool dma_supported = false;
};

// Full specialization: exact type.
template<>
struct Traits<unsigned char> {
    static constexpr bool dma_supported = true;
};

// Partial specialization: a family of pointer types.
template<class T>
struct Traits<T*> {
    static constexpr bool dma_supported = false;
};
```

| Type | Meaning |
|---|---|
| Primary template | Default implementation |
| Full (explicit) specialization | Implementation for a complete argument list |
| Partial specialization | Implementation for a pattern of arguments; supported for class and variable templates |

Function templates can be explicitly specialized, but cannot be partially specialized; use function overloads, constraints or a helper class template instead. The compiler selects a matching specialization according to template rules; ambiguous matches can cause errors.

Embedded use cases include compile-time register traits, platform-specific bus policies, different integer-width implementations and optional hardware capabilities. Keep the specialization visible before uses that would implicitly instantiate the corresponding primary template, and respect ODR rules. Different specializations may increase binary size, so share common non-template code when useful.

**Interview takeaway:** Specialization selects type-specific behavior at compile time without requiring runtime dispatch. Use it for meaningful hardware differences rather than duplicating large implementations.

### What is CRTP (Curiously Recurring Template Pattern)? How does it enable static polymorphism without virtual function dispatch? {M}

CRTP is a pattern where a derived class inherits from a base class template parameterized with the derived class itself. The base can call derived behavior using a compile-time downcast.

```cpp
#include <cstdint>

template<class Derived>
class Bus {
public:
    void send(std::uint8_t byte)
    {
        static_cast<Derived&>(*this).send_impl(byte);
    }
};

class Spi : public Bus<Spi> {
public:
    void send_impl(std::uint8_t byte)
    {
        // Write byte using platform-specific SPI API.
        (void)byte;
    }
};

void example()
{
    Spi spi;
    spi.send(0x55);
}
```

The compiler instantiates Bus<Spi> and knows the derived type. It can generate a direct call or inline send_impl. No virtual table or runtime type check is inherently required.

| CRTP | Virtual interface |
|---|---|
| Implementation selected at compile time | Override selected by dynamic type |
| No inherent vptr/virtual dispatch | Typically vptr and indirect call |
| Different instantiations are distinct types | Common base pointer/reference supports runtime substitution |
| Potential code bloat | Often shares common implementation code |

CRTP is useful for fixed board configurations, GPIO policies and compile-time HALs. Ensure the base subobject really belongs to the expected derived type; incorrect downcasts are unsafe. Prefer composition, ordinary templates or C++20 concepts when they express the design more simply.

**Interview takeaway:** CRTP enables a base class to reuse derived behavior through compile-time polymorphism, trading runtime flexibility for potential inlining and simpler dispatch.

### What are auto, decltype and type inference in C++? Do they introduce runtime overhead? {E}

auto and decltype let the compiler determine types at compile time. They do not introduce dynamic typing, runtime type lookup or inherent runtime overhead.

```cpp
#include <cstdint>

std::uint32_t value = 10;
const std::uint32_t& ref = value;

auto a = ref;          // uint32_t: copy, drops top-level const/reference
auto& b = ref;         // const uint32_t&
decltype(ref) c = ref; // const uint32_t&
decltype((value)) d = value; // uint32_t&: parenthesized lvalue expression
```

| Feature | Meaning |
|---|---|
| auto | Deduces a type from the initializer, using template-like deduction rules |
| decltype(expr) | Determines a type using the expression's declaration or value category |
| decltype(auto) | Deduces using decltype rules, including references |

For an unparenthesized identifier or member access, decltype generally yields the declared type; otherwise it yields T& for an lvalue, T&& for an xvalue and T for a prvalue.

In embedded systems, these features simplify iterator types, template-based HALs and typed register access. However, plain auto may silently copy large objects or drop top-level volatile. For example, auto snapshot = reg reads a volatile register once and stores an ordinary value, whereas auto& alias = reg preserves the qualified reference.

Be careful with deduced return types and references to local variables. Explicit types can improve readability at hardware and ABI boundaries.

**Interview takeaway:** Type inference occurs at compile time. Runtime cost comes from the resulting type and operations, not from auto or decltype itself.

### What are the differences between constexpr, consteval and constinit? {M}

These features control constant evaluation and initialization. constexpr was introduced in C++11, while consteval and constinit were introduced in C++20.

| Keyword | Purpose |
|---|---|
| constexpr | Declares a constant-expression-capable function or an object requiring constant initialization |
| consteval | Declares an immediate function; applicable calls must produce a constant expression |
| constinit | Requires static initialization of a static or thread-storage variable; does not make it const |

```cpp
#include <cstdint>

constexpr std::uint32_t mask(unsigned bit)
{
    return 1u << bit; // Caller must supply a valid bit index.
}

consteval unsigned buffer_size(unsigned packets)
{
    return packets * 32u;
}

constexpr auto enable_bit = mask(3);
constexpr auto bytes = buffer_size(8);
constinit unsigned irq_count = 0; // Mutable, statically initialized

void update(unsigned bit)
{
    auto m = mask(bit); // May execute at runtime
    ++irq_count;
    (void)m;
}
```

constexpr enables compile-time calculation when arguments and context permit it; a constexpr function can also run at runtime. consteval enforces immediate constant evaluation rather than merely allowing it. constinit prevents dynamic initialization of the declared variable, helping avoid startup dependency problems.

Embedded uses include register masks, lookup tables, protocol constants and compile-time configuration validation. constinit alone does not place a variable in flash, make it thread-safe or eliminate linker/startup requirements.

**Interview takeaway:** constexpr permits constant evaluation, consteval requires it for immediate invocations, and constinit ensures static initialization without imposing read-only semantics.

### What is undefined behavior in C++? Explain common examples and their consequences in embedded systems. {M}

Undefined behavior (UB) means the C++ standard imposes no requirements on the execution for the offending behavior. The result need not be a crash; optimizations may remove checks or transform code based on assumptions that UB does not occur.

| Example | Risk |
|---|---|
| Out-of-bounds array access | Corrupt stack, heap or adjacent object |
| Dereferencing an invalid pointer | Fault or memory corruption |
| Signed integer overflow | Unexpected optimized behavior |
| Shift count outside valid range | Invalid bit manipulation |
| Use-after-free or invalid lifetime access | Random corruption and crashes |
| Data race on non-atomic shared state | Undefined concurrent behavior |
| Misaligned or invalid type access | Fault, corruption or incorrect code generation |

```cpp
#include <cstdint>

bool make_mask(unsigned bit, std::uint32_t& result)
{
    if (bit >= 32)
        return false;
    result = std::uint32_t{1} << bit;
    return true;
}
```

Unlike signed overflow, unsigned integer arithmetic wraps modulo its representable range, subject to integer promotions. Avoid assuming every low-level C++ operation is portable: MMIO and interrupt interactions rely on documented compiler/platform behavior.

Use compiler warnings, static analysis, UBSan/ASan on supported builds, boundary tests and target fault diagnostics. Inspect optimized disassembly if debug and release builds behave differently. Do not treat disabling optimization as a fix.

**Interview takeaway:** UB can invalidate the compiler's assumptions and produce unpredictable firmware behavior. Prevent it through valid lifetimes, checked bounds, safe arithmetic and correct synchronization.

### Explain the C++ memory model and memory ordering. What are relaxed, acquire, release and sequentially consistent operations? {H}

The C++ memory model defines how threads access objects and how atomic operations establish ordering and synchronization. A data race on ordinary shared memory generally causes undefined behavior. Atomics make individual atomic accesses race-free; ordering determines what other memory accesses become visible through synchronization.

| Order | Meaning |
|---|---|
| relaxed | Atomicity and per-object modification order; no additional interthread ordering |
| acquire | Load-side ordering; can synchronize with a release it observes |
| release | Store-side ordering; publishes preceding operations to a matching acquire |
| acq_rel | Acquire and release semantics for suitable read-modify-write operations |
| seq_cst | Acquire/release semantics as appropriate plus a single total order of sequentially consistent operations |

```cpp
#include <atomic>

int payload = 0;
std::atomic<bool> ready{false};

void producer()
{
    payload = 42;
    ready.store(true, std::memory_order_release);
}

bool consumer(int& result)
{
    if (!ready.load(std::memory_order_acquire))
        return false;
    result = payload;
    return true;
}
```

For this one-shot publication, the acquire that observes the release establishes a happens-before relationship for the payload write. Repeated publication needs additional ownership or handshake synchronization.

Use relaxed for independent statistical counters, release/acquire for appropriate publication protocols, and seq_cst when the simpler stronger model is suitable. On Arm, the compiler may use acquire/release instructions or barriers depending on architecture and operation; inspect generated code rather than assuming a fixed instruction sequence.

C++ atomics do not automatically synchronize noncoherent DMA or device registers. For ISRs, verify the implementation's interrupt-safety and timing guarantees.

**Interview takeaway:** Atomicity prevents torn/conflicting accesses to the atomic object; memory ordering establishes the synchronization needed for related data. Choose the weakest order that is demonstrably correct, not simply the cheapest.

### What is the difference between lock-free, wait-free and blocking algorithms? Why are they important in real-time systems? {H}

These terms describe progress guarantees, not just whether an algorithm uses a mutex.

| Algorithm | Progress guarantee |
|---|---|
| Blocking | A participant may have to wait for another participant or resource |
| Lock-free | System-wide progress: some operation completes despite contention |
| Wait-free | Each participating operation completes within a bounded number of its own steps |

For example, a compare-exchange retry loop can be lock-free but not wait-free: one thread can repeatedly lose to competitors.

```cpp
#include <atomic>

std::atomic<unsigned> counter{0};

void increment()
{
    unsigned expected = counter.load(std::memory_order_relaxed);
    while (!counter.compare_exchange_weak(
        expected, expected + 1u, std::memory_order_relaxed)) {
        // Retry; expected is updated on failure.
    }
}
```

Even this loop should not be called lock-free unless the underlying operations and algorithm satisfy the required progress guarantees. std::atomic<T>::is_always_lock_free (C++17) and is_lock_free() help inspect atomic support; they do not prove wait-free execution.

Real-time systems require bounded response times. Lock-free algorithms avoid certain lock-holder delays but may suffer starvation and contention; wait-free step bounds still need hardware and scheduling analysis to translate into time bounds. Blocking mutexes may be appropriate when critical sections and priority inversion are bounded using RTOS mechanisms.

**Interview takeaway:** Lock-free guarantees system progress, wait-free guarantees per-operation step bounds, and neither alone proves a real-time deadline. Analyze WCET, contention and scheduling on the target.

### What are race conditions, data races, deadlocks, livelocks and starvation? How can they be prevented? {M}

These are distinct concurrency failures. A program can have no C++ data races and still have a race condition or a progress problem.

| Problem | Meaning | Prevention |
|---|---|---|
| Race condition | Correctness depends on uncontrolled timing or interleaving | Protect complete operations and invariants |
| Data race | Conflicting potentially concurrent accesses, at least one non-atomic, without required happens-before ordering | Atomics, locks, ownership or synchronization |
| Deadlock | Participants wait indefinitely for resources held by each other | Consistent lock order, avoid circular waits |
| Livelock | Participants keep acting but fail to make useful progress | Bounded retry and suitable arbitration/backoff |
| Starvation | A participant repeatedly fails to obtain resources or execution time | Fair scheduling, bounded contention and appropriate priorities |

```cpp
#include <mutex>

std::mutex bus_mutex;
std::mutex state_mutex;

void update()
{
    std::scoped_lock lock(bus_mutex, state_mutex); // C++17
    // Update shared state and bus while both are locked.
}
```

std::scoped_lock uses a deadlock-avoidance strategy for the specified mutexes. It does not prevent every system-wide deadlock or guarantee bounded waiting. For hard real-time designs, analyze critical-section duration and scheduling; use RTOS priority-inheritance or priority-ceiling mechanisms where appropriate. Do not acquire a blocking task mutex inside an ISR.

Debug using scheduler traces, lock ownership/wait graphs, watchdog snapshots, thread backtraces and ThreadSanitizer on supported host builds. Reproduce under realistic interrupt and load patterns.

**Interview takeaway:** Protect both data correctness and progress. Atomic access alone does not make a multi-step operation safe, and deadlock freedom does not guarantee fairness or deadlines.

### How does the C++ compiler reorder memory operations? What are compiler barriers, memory barriers and atomic fences? {H}

Compilers optimize ordinary memory operations under the as-if rule. CPUs may also execute or make memory operations visible in an order different from program order, subject to the architecture's memory model. Correct synchronization constrains these transformations where observable behavior requires it.

| Mechanism | Purpose |
|---|---|
| Compiler barrier | Restricts specified compiler reordering; does not inherently emit a CPU barrier |
| CPU memory barrier | Enforces architectural ordering/completion requirements for specified operations |
| std::atomic_thread_fence | C++ interthread ordering and synchronization when used with the required atomic operations |
| std::atomic_signal_fence | Compiler-level ordering for relevant same-thread signal-handler interactions |

```cpp
#include <atomic>

int payload = 0;
std::atomic<bool> ready{false};

void publish()
{
    payload = 123;
    std::atomic_thread_fence(std::memory_order_release);
    ready.store(true, std::memory_order_relaxed);
}

bool read(int& out)
{
    if (!ready.load(std::memory_order_relaxed))
        return false;
    std::atomic_thread_fence(std::memory_order_acquire);
    out = payload;
    return true;
}
```

This one-shot publication works when the relaxed load observes the relevant store; the fences establish synchronization through that atomic object. Direct release-store/acquire-load is usually clearer. A fence alone does not make arbitrary conflicting non-atomic accesses safe.

On Arm, DMB orders relevant memory accesses, DSB additionally waits for required completion, and ISB synchronizes subsequent instruction execution with relevant context changes. Scope and barrier variants matter. A compiler-specific memory clobber is not a replacement for these instructions. In Linux drivers, use documented primitives such as readl/writel, dma_rmb/dma_wmb and other barriers where appropriate, rather than inventing portable ordering from volatile.

**Interview takeaway:** Compiler ordering, CPU ordering and C++ happens-before are distinct. Use atomics for shared C++ objects and platform-specific accessors, cache maintenance and barriers for hardware/DMA.

### What are MISRA C++ and AUTOSAR C++ guidelines? Why are they important in automotive and safety-critical embedded systems? {M}

MISRA C++ and AUTOSAR C++ are coding guidelines intended to reduce language-related risks and improve the analyzability, reliability and maintainability of critical C++ software.

| Guideline | Language baseline | Focus |
|---|---|---|
| MISRA C++:2008 | C++03 | Earlier critical-system C++ guidance |
| AUTOSAR C++14 | C++14 | Modern C++ guidance for critical and safety-related software |
| MISRA C++:2023 | C++17 | Updated MISRA guidance integrating AUTOSAR C++ work |

MISRA and AUTOSAR announced their integration in 2019. The applicable edition depends on the project, toolchain, customer requirements and safety plan; legacy projects may still use older baselines.

Typical concerns include implicit conversions, undefined behavior, object lifetime, predictable resource use, exception/error handling, type-safe interfaces and concurrency. Guidelines do not simply ban all modern C++ features.

```cpp
#include <cstdint>

bool make_mask(unsigned bit, std::uint32_t& mask) noexcept
{
    if (bit >= 32u)
        return false;

    mask = std::uint32_t{1} << bit;
    return true;
}
```

This illustrates explicit types, a checked shift and clear error handling; it is not a claim of full guideline compliance.

A compliance process normally defines the coding baseline, configures static analysis, reviews findings, documents justified deviations, and combines analysis with testing, traceability and safety engineering. Coding-guideline compliance alone does not establish ISO 26262 compliance or prove a system safe.

References: [MISRA C++:2023](https://misra.org.uk/product/misra-cpp2023/) and [AUTOSAR announcement on integration with MISRA](https://www.autosar.org/news-events/detail?cHash=e4f521f7b674bdfd7c1fade308cf2ea8&tx_news_pi1%5Baction%5D=detail&tx_news_pi1%5Bcontroller%5D=News&tx_news_pi1%5Bnews%5D=39).

**Interview takeaway:** These guidelines help teams use a controlled, reviewable subset of C++ in critical systems. Select the correct edition and demonstrate compliance through a defined engineering process.

### How would you implement memory-mapped hardware register access using C++ classes and templates while ensuring correct volatile access, alignment and register size? {H}

Use typed register wrappers that encode access width, address and permission at compile time. The actual access must follow the target's documented MMIO mapping, compiler semantics, memory attributes and ordering requirements.

Example for a bare-metal platform supporting direct, naturally aligned 32-bit MMIO:

```cpp
#include <cstdint>
#include <climits>

template<std::uintptr_t Address>
struct Reg32 {
    static_assert(sizeof(std::uint32_t) * CHAR_BIT == 32);
    static_assert(Address % alignof(std::uint32_t) == 0);
    static_assert(Address % 4u == 0);

    static std::uint32_t read() noexcept
    {
        return *reinterpret_cast<volatile const std::uint32_t*>(Address);
    }

    static void write(std::uint32_t value) noexcept
    {
        *reinterpret_cast<volatile std::uint32_t*>(Address) = value;
    }
};

// Illustrative addresses only: use actual vendor register definitions.
using Control = Reg32<0x40001000u>;
using InterruptClear = Reg32<0x40001004u>;
constexpr std::uint32_t enable = 1u << 0;

void enable_device()
{
    // Only if Control is documented as safe for read-modify-write
    // and competing accesses are properly synchronized.
    Control::write(Control::read() | enable);
}

void clear_interrupt(std::uint32_t mask)
{
    InterruptClear::write(mask); // Example write-one-to-clear register.
}
```

The stateless wrapper needs no per-instance storage and enables compile-time address checking. For production, separate read-only, write-only, ordinary read/write and write-one-to-clear register policies. Never apply generic read-modify-write to a register with read side effects, reserved-bit restrictions or write-one-to-clear semantics. Prefer dedicated set/clear aliases where available.

For register blocks, use fixed-width members and static_assert with offsetof on standard-layout types. Do not rely on portable bit-field ordering. Validate access size in disassembly and follow hardware endianness and alignment requirements. volatile does not make RMW atomic or provide CPU/device ordering; apply platform synchronization, memory barriers and cache rules as necessary.

On Linux, use ioremap and the kernel's MMIO accessors rather than directly dereferencing a physical address. The example is platform-specific bare-metal C++, not a portable Linux kernel driver.

**Interview takeaway:** A typed register HAL can eliminate unnecessary runtime abstraction while preventing invalid accesses. Hardware semantics, not just C++ type safety, determine correctness.

### An embedded C++ application crashes randomly after running for several hours. How would you debug stack corruption, heap corruption, invalid object lifetimes, corrupted vtable pointers and concurrency issues? {H}

Treat an intermittent crash as a system-level investigation. Preserve evidence, identify the faulting instruction and trace corruption back to the first invalid operation rather than assuming the crashing function caused it.

#### 1. Capture the crash context

- Preserve the exact ELF, symbols, build ID, firmware version and linker map.
- On Cortex-M, capture stacked PC, LR, xPSR, general registers, MSP/PSP, EXC_RETURN and applicable CFSR/HFSR/MMFAR/BFAR registers. Check validity bits and fault type before trusting fault addresses.
- On AArch64, inspect the relevant ESR_ELx, ELR_ELx, FAR_ELx, SP and saved registers as appropriate for the exception.
- On embedded Linux, collect kernel logs, core dumps or persistent crash records and symbolize the backtrace. Use addr2line, GDB and objdump with the correct load addresses.

#### 2. Investigate likely corruption sources

| Suspected issue | What to check | Diagnostic approach |
|---|---|---|
| Stack overflow | SP outside stack bounds, damaged return address, task high-water marks | Stack guards, canaries, MPU, stack-usage reports |
| Heap corruption | Damaged allocator metadata, double-free, invalid block sizes | Heap checks, allocation tracing, ASan on supported builds |
| Invalid lifetime | Stale callbacks, dangling references, premature release of DMA buffers | Ownership tracing, generation counters, ASan |
| Corrupted vptr | Invalid indirect-call target, object pointer or vtable address | Inspect object memory and ABI layout; watch suspected overwritten word |
| Concurrency | Shared state accessed without synchronization, deadlocks, ISR/task races | RTOS traces, lock analysis, ThreadSanitizer on supported builds |

#### 3. Example: virtual call failure

```text
Crash at indirect branch during device->start()
    -> Is device a valid live object of the expected type?
    -> Does its vptr point into the expected mapped vtable region?
    -> Does the selected slot resolve to a valid function?
    -> Was the object freed, reused or overwritten?
    -> Identify the first invalid writer or lifetime transition.
```

Vptr placement is ABI-dependent. Inspect constructor/destructor transitions, object-pool reuse, buffer overruns and races. A corrupted vptr can be a symptom of an earlier error rather than a dispatch problem.

#### 4. Reproduce and isolate

Add a bounded timestamped event ring buffer for allocation/free, object lifecycle, task switches, IRQ/DMA completion and reset causes. Stress the relevant workloads, test boundary conditions, vary interrupt timing and enable allocator/stack checks selectively. Use hardware watchpoints or MPU guard regions to stop at the offending CPU access where feasible; CPU watchpoints may not catch DMA writes. Check DMA descriptor lengths, cache coherency, hardware faults and power/reset evidence too.

#### 5. Fix and validate

Replace ambiguous ownership with RAII, cancel and synchronize callbacks before destruction, enforce DMA buffer lifetime, correct bounds and use appropriate atomic/RTOS synchronization. Repeat long-duration tests, regression tests and timing measurements with the production optimization configuration. Keep diagnostic overhead in mind because instrumentation can change the race timing.

**Interview takeaway:** Capture the exact fault state, distinguish symptoms from causes, narrow the corruption window and validate the fix under the same workload and timing conditions that originally triggered the crash.

### What is CRTP and how does static polymorphism compare with virtual functions? {H}
CRTP (Curiously Recurring Template Pattern) uses a derived type as a template argument to its base class, enabling compile-time polymorphism.

#### 1. Example

```cpp
template<class Derived>
struct Driver {
    void start() {
        static_cast<Derived&>(*this).start_impl();
    }
};

struct Uart : Driver<Uart> {
    void start_impl() { /* Enable UART */ }
};

Uart uart;
uart.start();
```

The compiler knows Derived is Uart and can resolve the call statically.

| CRTP | Virtual functions |
|---|---|
| Compile-time dispatch | Runtime dispatch |
| Often easy to inline | Indirect call may be needed |
| Separate template instantiations | Common base interface |
| Does not inherently support heterogeneous base-pointer collections | Supports runtime substitution |

#### 2. Embedded use

CRTP can implement common driver algorithms while allowing target-specific register operations. Template instantiations may increase code size; misuse of the derived-type contract can be unsafe.

**Interview takeaway:** Static polymorphism trades runtime flexibility for compile-time knowledge. Use virtual dispatch when runtime selection is genuinely needed.

### What is RAII? {E}
RAII (Resource Acquisition Is Initialization) associates resource ownership with an object's lifetime. A constructor or factory establishes ownership; the destructor releases it.

#### 1. Example: mutex guard

```cpp
class LockGuard {
    Mutex& m;
public:
    explicit LockGuard(Mutex& mutex) : m(mutex) {
        m.lock();
    }
    ~LockGuard() { m.unlock(); }

    LockGuard(const LockGuard&) = delete;
    LockGuard& operator=(const LockGuard&) = delete;
};

void update(Mutex& m)
{
    LockGuard guard(m);
    update_shared_state();
}
```

The lock is released when guard leaves scope, including an early return. Mutex is an illustrative platform type.

#### 2. Embedded uses

GPIO resource ownership, interrupt-mask restoration, peripheral clocks, mutexes, file descriptors and buffer handles. Destruction must be valid in the execution context; a blocking destructor is not suitable in an ISR.

**Interview takeaway:** RAII makes cleanup follow scope and ownership. It does not require heap allocation or exception support, and should be designed around acquisition failure.

### What are move semantics and why do they matter even without a heap? {M}
Move semantics transfer ownership or state from one object to another instead of copying expensive or exclusive resources. They are useful even when the resource is a fixed hardware channel rather than heap memory.

#### 1. Example

```cpp
#include <utility>

class Channel {
    int id = -1;
public:
    explicit Channel(int n) : id(n) {}
    ~Channel() { if (id >= 0) release_channel(id); }

    Channel(const Channel&) = delete;
    Channel& operator=(const Channel&) = delete;

    Channel(Channel&& other) noexcept
        : id(std::exchange(other.id, -1)) {}
    Channel& operator=(Channel&&) = delete;
};
```

The move constructor transfers the channel ID and invalidates the old owner. Only the new owner releases it. The channel must have been validly acquired.

#### 2. std::move

std::move casts an expression to an rvalue category that permits move-aware overload selection; it does not itself transfer anything. The chosen constructor or assignment performs the move.

**Interview takeaway:** Move semantics encode transfer of ownership, not just heap optimization. Moved-from objects must remain valid according to their documented state; avoid duplicate resource release.

### What are constexpr and consteval? {M}
`constexpr` allows expressions/functions to participate in compile-time evaluation when requirements are satisfied. `consteval` declares an immediate function whose potentially evaluated calls must produce constant expressions under the language rules.

#### 1. Example

```cpp
constexpr unsigned mask(unsigned bit)
{
    return 1u << bit;
}

constexpr unsigned ENABLE = mask(3);
```

mask can also be called with a runtime value, provided the shift count is valid.

```cpp
consteval unsigned register_offset(unsigned n)
{
    return 4u * n;
}

constexpr unsigned OFFSET = register_offset(5);
```

This uses C++20 immediate functions; a call requiring runtime evaluation is not allowed.

#### 2. Embedded applications

Compile-time register masks, lookup tables, configuration validation and fixed-size buffer calculations. Use static_assert for invalid constant configuration.

**Interview takeaway:** constexpr permits constant evaluation; consteval requires it for immediate calls. Neither implies that arbitrary runtime operations or MMIO reads can be evaluated at compile time.

### Why are exceptions and RTTI often disabled in embedded C++? {M}
Exceptions provide stack unwinding and error propagation; RTTI (Run-Time Type Information) supports runtime type queries such as certain dynamic_cast operations and typeid.

#### 1. Why disable them?

Embedded toolchains may disable exceptions or RTTI to reduce runtime support, binary size, metadata and timing-analysis complexity. The actual costs depend on ABI and toolchain; exceptions can have low overhead on the normal path while throwing/unwinding may be expensive.

#### 2. Alternatives

```cpp
enum class Error { ok, timeout, invalid };

Error read_sensor(int& value);
```

Use explicit status values, expected-like result types, tagged variants or static polymorphism when appropriate. RAII still works without exceptions during normal scope exit.

#### 3. Build considerations

Flags such as -fno-exceptions and -fno-rtti are compiler-specific. Ensure libraries and all translation units follow compatible assumptions; disabling a feature does not automatically make error paths safe.

**Interview takeaway:** Exceptions and RTTI are optional design choices in many embedded projects. Decide based on measured footprint, supported toolchain and timing/error-handling requirements.

### What are templates and what is code bloat? {M}
Templates define code parameterized by types or compile-time values. The compiler instantiates versions needed by the program.

#### 1. Example

```cpp
template<class T, unsigned N>
struct Buffer {
    T data[N]{};
    constexpr unsigned size() const { return N; }
};

Buffer<unsigned char, 64> rx;
Buffer<unsigned short, 32> samples;
```

The two buffer types have different element types and capacities known at compile time.

#### 2. Code bloat

Multiple template instantiations can generate separate machine-code copies for similar operations. Link-time optimization and linker folding may reduce duplicates, but are not guaranteed to eliminate them.

#### 3. Reduce size

Move type-independent work into shared non-template functions, avoid unnecessary combinations of parameters, use explicit instantiation where appropriate, and inspect the linker map and generated code.

**Interview takeaway:** Templates can give strong typing and static dispatch without dynamic allocation. Code size depends on instantiation and optimization, so measure rather than assuming templates are free or always expensive.

### What are smart pointers and should you use them on an MCU? {M}
Smart pointers model ownership and automate resource release. Whether they are appropriate on an MCU depends on the allocation and lifetime policy.

| Type | Ownership |
|---|---|
| unique_ptr | Exclusive ownership |
| shared_ptr | Shared ownership via reference count |
| weak_ptr | Non-owning observation of shared ownership |

#### 1. Custom resource deleter

```cpp
struct ReturnBuffer {
    void operator()(Buffer* p) const {
        if (p) pool_release(p);
    }
};

using BufferHandle = std::unique_ptr<Buffer, ReturnBuffer>;
```

A BufferHandle can own a buffer obtained from a fixed pool and return it automatically without using delete. The pool must outlive its handles.

#### 2. MCU considerations

unique_ptr can be lightweight and does not inherently require heap allocation with a custom deleter. shared_ptr typically requires a control block and reference-count operations; cycles and unpredictable destruction paths require attention.

**Interview takeaway:** Prefer exclusive ownership where possible. Smart pointers solve ownership, not arbitrary concurrency, ISR safety or deterministic allocation.

### What is the difference between new/delete and malloc/free? {E}
`new/delete` are C++ object allocation/lifetime operations; `malloc/free` allocate and release raw storage through C library APIs.

#### 1. Example

```cpp
Widget* p = new Widget(10);
delete p;
```

A new-expression allocates storage and constructs Widget. Delete destroys it and deallocates the storage.

```cpp
void* mem = std::malloc(sizeof(Widget));
std::free(mem);
```

Malloc does not ordinarily perform Widget's constructor, and free does not invoke its destructor.

#### 2. Failure and matching

Ordinary new normally throws std::bad_alloc on failure; nothrow new can return nullptr for allocation failure. Malloc returns null on failure for nonzero requests. Pair new with delete, new[] with delete[], and malloc with free. Never mix allocation families without a documented compatible mechanism.

**Interview takeaway:** C++ object lifetime is separate from raw storage. Embedded projects can use custom allocation policies, but constructors/destructors must still be respected.

### What is placement new and when is it used in embedded code? {M}
Placement new constructs an object at an already supplied memory address without allocating new storage.

#### 1. Example

```cpp
#include <new>
#include <cstddef>

struct Widget {
    int x;
    explicit Widget(int n) : x(n) {}
};

alignas(Widget) unsigned char storage[sizeof(Widget)];

Widget* p = ::new (static_cast<void*>(storage)) Widget(42);
// Use p->x.
p->~Widget();
```

The storage must have sufficient size and alignment, and no conflicting live object. Explicit destruction ends the object's lifetime; the original storage remains.

#### 2. Embedded use

Construct objects in fixed pools, statically reserved memory or custom arenas. Handle constructor failure according to the configured C++ runtime. Reusing storage may require careful lifetime/pointer rules; use the returned pointer and documented mechanisms.

**Interview takeaway:** Placement new is construction, not allocation. Do not call ordinary delete on an object constructed in a raw static buffer.

### What does volatile mean in C++ and what changed in C++20? {H}
C++ volatile, like C volatile, marks accesses whose observable behavior must be preserved according to the implementation. It is useful for platform-defined MMIO, not general thread synchronization.

#### 1. Example

```cpp
auto* reg = reinterpret_cast<volatile uint32_t*>(0x40000000u);
uint32_t value = *reg;
```

This assumes a valid bare-metal register mapping and access width.

#### 2. C++20 changes

C++20 deprecated several volatile-related constructs, including certain compound assignments and increment/decrement operations on volatile-qualified scalar objects, and certain volatile-qualified function parameter/return types. Exact rules and subsequent revisions matter; the volatile qualifier itself remains available.

A clearer MMIO RMW expression is a separate read and write when the hardware permits it. Separating the operations does not make them atomic.

#### 3. Synchronization

Use std::atomic, mutexes or platform primitives for concurrent shared memory. Confirm atomics are suitable for the execution context; device memory is not ordinary C++ atomic storage.

**Interview takeaway:** Volatile preserves required accesses; it is not a memory fence or lock. Follow the target MMIO semantics and language version.

### How do you model a hardware register in type-safe C++? {H}
A type-safe C++ register abstraction can encode register address, width and permitted operations in types, reducing accidental misuse while retaining direct MMIO access.

#### 1. Example

```cpp
#include <cstdint>

template<std::uintptr_t Address>
struct ReadOnlyReg32 {
    static std::uint32_t read() {
        return *reinterpret_cast<volatile const std::uint32_t*>(
            Address);
    }
};

template<std::uintptr_t Address>
struct WriteOnlyReg32 {
    static void write(std::uint32_t value) {
        *reinterpret_cast<volatile std::uint32_t*>(Address) = value;
    }
};
```

A read-only type has no write method; a write-only type has no read method. Addresses must be valid, mapped and aligned for the device.

#### 2. Usage

```cpp
using Status = ReadOnlyReg32<0x40000010u>;
using Clear = WriteOnlyReg32<0x40000014u>;

auto status = Status::read();
Clear::write(1u << 3);
```

The clear register is assumed to accept a direct mask write. Build separate abstractions for W1C and ordinary read/write registers rather than exposing unsafe universal bit setters.

**Interview takeaway:** Types can prevent invalid register operations at compile time. They cannot replace the hardware manual, barriers, endian handling or concurrency design.

### What is the static initialisation order fiasco? {M}
The static initialization order fiasco occurs when a global object in one C++ translation unit depends on another global object whose dynamic initialization has not yet occurred.

#### 1. Example

```cpp
// file1.cpp
extern Device device;
Logger logger(device);

// file2.cpp
Device device(/* hardware configuration */);
```

The initialization order across translation units is not generally a dependency order chosen by the programmer. Logger may observe a device that has not been dynamically initialized.

#### 2. Solutions

Prefer constant initialization where possible (constexpr/constinit as applicable), explicitly initialize dependent resources in a board-init sequence, or use function-local static objects with documented initialization/lifetime behavior.

#### 3. Embedded caveat

Global constructors may run before application hardware initialization. Function-local static guards can require runtime synchronization; verify behavior if they are used from multiple threads or interrupt contexts.

**Interview takeaway:** Avoid hidden hardware dependencies in global constructors. Explicit startup ordering makes firmware initialization and failure handling easier to reason about.

### How do you call C code from C++ and C++ from C (extern "C")? {E}
extern "C" gives a C++ declaration C language linkage, commonly avoiding C++ name mangling and enabling interoperability with C functions.

#### 1. Shared header

```c
#ifndef DRIVER_H
#define DRIVER_H

#ifdef __cplusplus
extern "C" {
#endif

int driver_start(void);

#ifdef __cplusplus
}
#endif
#endif
```

The header can be included by both C and C++ source files.

#### 2. C++ implementation exposed to C

```cpp
#include "driver.h"

int driver_start(void)
{
    return start_cpp_driver();
}
```

The earlier declaration establishes C linkage. The wrapper exposes a C-compatible signature while hiding C++ implementation details.

#### 3. Limits

Do not expose C++ references, exceptions or arbitrary class layouts as a portable C ABI. Use opaque handles and explicit create/destroy functions when sharing object ownership across the boundary.

**Interview takeaway:** extern "C" controls linkage, not automatic type conversion or exception compatibility. Design a C-compatible API and keep C++ details behind it.

### Which standard library features are safe on a microcontroller? {M}
Many C++ standard library features are useful in embedded systems, provided their memory, timing and runtime requirements fit the target.

| Feature | Consideration |
|---|---|
| std::array | Fixed-size storage |
| std::span (C++20) | Non-owning view; no allocation itself |
| std::optional / variant | In-place value representation; inspect size |
| std::unique_ptr | Ownership; custom deleter can avoid heap |
| std::vector / string | May allocate dynamically |
| std::function | May allocate depending on stored callable |
| iostream | Potentially significant runtime/footprint |

#### 1. Example

```cpp
std::array<unsigned char, 128> buffer{};
std::span<unsigned char> view(buffer);
```

The array owns fixed storage and span describes it without owning it. The view must not outlive the array.

#### 2. Selection process

Check availability in the toolchain, hidden allocation, exception/RTTI requirements, synchronization, destructor behavior and worst-case execution. Freestanding implementations may provide only a subset of library facilities.

**Interview takeaway:** Evaluate each library facility's actual behavior and target support. Fixed-capacity containers and non-owning views are often valuable in MCU firmware; neither library use nor avoidance alone guarantees deterministic behavior.
