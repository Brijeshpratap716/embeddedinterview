---
slug: c-programming
title: C Programming
icon: 🧩
level: Beginner
order: 1
desc: Keywords, storage classes, scope, the preprocessor, integer rules, undefined behaviour and the questions every C interview starts with.
---
Almost every embedded interview opens with C. These questions cover the language itself: types, storage classes, the preprocessor, integer conversion rules, and the corners where C stops protecting you. Each answer gives the one-line answer first, then the explanation, an example, and the traps interviewers look for.

### What are the storage classes in C? {E}
Storage classes in C define the **scope, lifetime, linkage and storage behavior** of variables and functions.

There are four traditional storage classes in C:

1. `auto`
2. `register`
3. `static`
4. `extern`

Modern C also provides thread-local storage. Additionally, `typedef` and C23's `constexpr` are formally classified as storage-class specifiers.

#### 1. auto Storage Class

`auto` is the default storage class for local variables declared inside a function or block.

```c
#include <stdio.h>

void fun(void)
{
	auto int a = 10;
	int b = 20;	/* auto by default */

	printf("%d %d\n", a, b);
}
```

| Property | Description |
|---|---|
| Scope | Within the declared block |
| Lifetime | Until the block exits |
| Storage | Typically stack or CPU register |
| Default value | Indeterminate if not initialized |
| Linkage | No linkage |

Every time the function is called, a new instance of the local variable is created.

#### 2. register Storage Class

The `register` keyword suggests to the compiler that a variable will be frequently accessed and should be stored in a CPU register, if practical.

```c
#include <stdio.h>

void fun(void)
{
	register int i;

	for (i = 0; i < 5; i++)
		printf("%d\n", i);
}
```

| Property | Description |
|---|---|
| Scope | Within the declared block |
| Lifetime | Until the block exits |
| Storage | CPU register or memory |
| Default value | Indeterminate |
| Linkage | No linkage |

**Important points:**

- The compiler is not obligated to store the variable in a CPU register.
- We cannot use the address-of operator (`&`) on a variable declared with `register`.
- Modern optimizing compilers automatically decide which variables should use CPU registers.

```c
register int x = 10;
int *ptr = &x;	/* Compilation error */
```

#### 3. static Storage Class

The `static` keyword has different meanings depending on where it is used.

##### A. Static local variable

A static local variable retains its value between multiple function calls.

```c
#include <stdio.h>

void fun(void)
{
	int a = 0;
	static int b = 0;

	a++;
	b++;

	printf("a = %d, b = %d\n", a, b);
}

int main(void)
{
	fun();
	fun();
	fun();

	return 0;
}
```

**Output:**

```text
a = 1, b = 1
a = 1, b = 2
a = 1, b = 3
```

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 255" width="100%" role="img" aria-label="Automatic versus static local variable across three function calls">
  <text x="170" y="17" font-size="13" font-weight="bold" text-anchor="middle" fill="currentColor">Automatic vs static local variable</text>
  <text x="85" y="39" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Automatic (a)</text>
  <text x="255" y="39" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Static (b)</text>
  <rect x="5" y="47" width="160" height="63" rx="6" fill="#64748b" fill-opacity=".10" stroke="#94a3b8"/>
  <rect x="175" y="47" width="160" height="63" rx="6" fill="#16a34a" fill-opacity=".08" stroke="#16a34a"/>
  <text x="85" y="62" font-size="10" text-anchor="middle" fill="currentColor">Function call 1</text>
  <text x="255" y="62" font-size="10" text-anchor="middle" fill="currentColor">Function call 1</text>
  <text x="85" y="83" font-size="19" font-weight="bold" text-anchor="middle" fill="currentColor">1</text>
  <text x="255" y="83" font-size="19" font-weight="bold" text-anchor="middle" fill="#16a34a">1</text>
  <text x="85" y="100" font-size="10" text-anchor="middle" fill="currentColor">Created again</text>
  <text x="255" y="100" font-size="10" text-anchor="middle" fill="currentColor">Value retained</text>
  <rect x="5" y="116" width="160" height="63" rx="6" fill="#64748b" fill-opacity=".10" stroke="#94a3b8"/>
  <rect x="175" y="116" width="160" height="63" rx="6" fill="#16a34a" fill-opacity=".08" stroke="#16a34a"/>
  <text x="85" y="131" font-size="10" text-anchor="middle" fill="currentColor">Function call 2</text>
  <text x="255" y="131" font-size="10" text-anchor="middle" fill="currentColor">Function call 2</text>
  <text x="85" y="152" font-size="19" font-weight="bold" text-anchor="middle" fill="currentColor">1</text>
  <text x="255" y="152" font-size="19" font-weight="bold" text-anchor="middle" fill="#16a34a">2</text>
  <text x="85" y="169" font-size="10" text-anchor="middle" fill="currentColor">Created again</text>
  <text x="255" y="169" font-size="10" text-anchor="middle" fill="currentColor">Value retained</text>
  <rect x="5" y="185" width="160" height="63" rx="6" fill="#64748b" fill-opacity=".10" stroke="#94a3b8"/>
  <rect x="175" y="185" width="160" height="63" rx="6" fill="#16a34a" fill-opacity=".08" stroke="#16a34a"/>
  <text x="85" y="200" font-size="10" text-anchor="middle" fill="currentColor">Function call 3</text>
  <text x="255" y="200" font-size="10" text-anchor="middle" fill="currentColor">Function call 3</text>
  <text x="85" y="221" font-size="19" font-weight="bold" text-anchor="middle" fill="currentColor">1</text>
  <text x="255" y="221" font-size="19" font-weight="bold" text-anchor="middle" fill="#16a34a">3</text>
  <text x="85" y="238" font-size="10" text-anchor="middle" fill="currentColor">Created again</text>
  <text x="255" y="238" font-size="10" text-anchor="middle" fill="currentColor">Value retained</text>
</svg>
</div>

| Property | Description |
|---|---|
| Scope | Within the declared block |
| Lifetime | Entire program execution |
| Storage | Typically .data or .bss |
| Default value | Zero |
| Linkage | No linkage |

##### B. Static global variable

A static global variable has internal linkage, meaning it cannot be directly accessed by name from another translation unit (typically another C source file).

**driver.c**

```c
static int device_status = 1;

void update_status(void)
{
	device_status = 0;
}
```

**main.c**

```c
extern int device_status;	/* Cannot access driver.c's static variable */
```

This is commonly used in embedded systems and Linux device drivers to keep internal driver variables private.

##### C. Static function

A static function has internal linkage and cannot be directly called by name from another translation unit.

```c
static void hardware_init(void)
{
	/* Initialize hardware registers */
}

void driver_init(void)
{
	hardware_init();
}
```

This provides encapsulation at the source-file level.

#### 4. extern Storage Class

The `extern` keyword is commonly used to declare a global variable or function that is defined elsewhere.

**file1.c**

```c
int counter = 100;
```

**file2.c**

```c
#include <stdio.h>

extern int counter;

int main(void)
{
	printf("%d\n", counter);

	return 0;
}
```

**Output:**

```text
100
```

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 160" width="100%" role="img" aria-label="The declaration and definition of counter refer to the same memory location">
  <rect x="8" y="8" width="146" height="70" rx="7" fill="#64748b" fill-opacity=".10" stroke="#94a3b8"/>
  <rect x="186" y="8" width="146" height="70" rx="7" fill="#64748b" fill-opacity=".10" stroke="#94a3b8"/>
  <text x="81" y="29" font-size="12" fill="currentColor" text-anchor="middle" font-weight="bold">file1.c</text>
  <text x="259" y="29" font-size="12" fill="currentColor" text-anchor="middle" font-weight="bold">file2.c</text>
  <text x="81" y="48" font-size="10.5" fill="currentColor" text-anchor="middle">int counter = 100;</text>
  <text x="259" y="48" font-size="10.5" fill="currentColor" text-anchor="middle">extern int counter;</text>
  <text x="81" y="65" font-size="10" fill="currentColor" text-anchor="middle">Definition</text>
  <text x="259" y="65" font-size="10" fill="currentColor" text-anchor="middle">Declaration</text>
  <path d="M81 78 V96 H145 V110 M259 78 V96 H195 V110 M140 104 L145 111 L150 104 M190 104 L195 111 L200 104" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <rect x="99" y="112" width="142" height="40" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/>
  <text x="170" y="129" fill="currentColor" font-size="12" text-anchor="middle" font-weight="bold">counter = 100</text>
  <text x="170" y="142" fill="currentColor" font-size="10" text-anchor="middle">Same memory location</text>
</svg>
</div>

| Property | Description |
|---|---|
| Scope | Depends on declaration location |
| Lifetime | Entire program execution for the referenced global object |
| Storage | Typically .data or .bss |
| Default value | Zero for an uninitialized global definition |
| Linkage | Usually external |

An `extern` declaration without an initializer normally does not allocate memory.

```c
extern int x;		/* Declaration */
int x = 10;		/* Definition */
extern int y = 20;	/* Definition at file scope */
```

#### 5. _Thread_local Storage Class (C11)

Thread-local storage provides a separate copy of a variable for each thread.

```c
_Thread_local int counter = 0;

void increment(void)
{
	counter++;
}
```

If three threads execute this function, each thread modifies its own independent counter.

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 155" width="100%" role="img" aria-label="Three threads with independent copies of counter">
  <rect x="7" y="10" width="102" height="105" rx="8" fill="#64748b" fill-opacity=".08" stroke="#94a3b8"/>
  <text x="58" y="31" font-size="12" font-weight="bold" fill="currentColor" text-anchor="middle">Thread 1</text>
  <rect x="17" y="45" width="82" height="50" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/>
  <text x="58" y="63" font-size="11" fill="currentColor" text-anchor="middle">counter</text>
  <text x="58" y="84" font-size="17" font-weight="bold" fill="#0d9488" text-anchor="middle">5</text>
  <rect x="119" y="10" width="102" height="105" rx="8" fill="#64748b" fill-opacity=".08" stroke="#94a3b8"/>
  <text x="170" y="31" font-size="12" font-weight="bold" fill="currentColor" text-anchor="middle">Thread 2</text>
  <rect x="129" y="45" width="82" height="50" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/>
  <text x="170" y="63" font-size="11" fill="currentColor" text-anchor="middle">counter</text>
  <text x="170" y="84" font-size="17" font-weight="bold" fill="#0d9488" text-anchor="middle">2</text>
  <rect x="231" y="10" width="102" height="105" rx="8" fill="#64748b" fill-opacity=".08" stroke="#94a3b8"/>
  <text x="282" y="31" font-size="12" font-weight="bold" fill="currentColor" text-anchor="middle">Thread 3</text>
  <rect x="241" y="45" width="82" height="50" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/>
  <text x="282" y="63" font-size="11" fill="currentColor" text-anchor="middle">counter</text>
  <text x="282" y="84" font-size="17" font-weight="bold" fill="#0d9488" text-anchor="middle">8</text>
  <text x="170" y="139" font-size="11" fill="currentColor" text-anchor="middle">Independent memory for each thread</text>
</svg>
</div>

| Property | Description |
|---|---|
| Scope | Depends on declaration |
| Lifetime | Entire lifetime of the thread |
| Storage | Thread-local storage (TLS) |
| Default value | Zero |
| Linkage | Depends on declaration |

In C23, `thread_local` is directly available as a keyword.

#### 6. typedef

`typedef` is formally classified as a storage-class specifier, but it does not allocate memory or determine storage duration. It creates an alias for an existing data type.

```c
typedef unsigned int uint32;

uint32 counter = 10;
```

This is particularly useful for structures, function pointers and hardware-specific data types.

#### 7. constexpr (C23)

The `constexpr` specifier declares an object whose value is a compile-time constant.

```c
constexpr int BUFFER_SIZE = 128;

char buffer[BUFFER_SIZE];
```

Unlike a normal `const` variable in C, a `constexpr` integer can be used in integer constant expressions.

C23 also extends `auto` to support type inference.

---

#### Comparison of storage classes

| Property | auto | register | static | extern | thread_local |
|---|---|---|---|---|---|
| Lifetime | Block | Block | Program | Usually program | Thread |
| Default value | Indeterminate | Indeterminate | Zero | Zero for definition | Zero |
| Typical memory | Stack | Register/stack | Data/BSS | Data/BSS | TLS |
| Retains value across calls | No | No | Yes | Yes | Yes |
| Address accessible using `&` | Yes | No | Yes | Yes | Yes |
| Linkage | None | None | Internal or none | Usually external | Depends |

#### Where are these variables stored in memory?

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 370" width="100%" role="img" aria-label="Typical process memory layout showing stack, heap, BSS, data, text and rodata">
  <text x="81" y="16" font-size="11" fill="currentColor" text-anchor="middle">High address</text>
  <rect x="10" y="28" width="143" height="52" rx="4" fill="#3b82f6" fill-opacity=".13" stroke="#3b82f6"/>
  <text x="81.5" y="47" font-size="13" fill="currentColor" font-weight="bold" text-anchor="middle">Stack</text>
  <text x="81.5" y="62" font-size="10" fill="currentColor" text-anchor="middle">Local variables</text>
  <rect x="10" y="159" width="143" height="45" rx="4" fill="#8b5cf6" fill-opacity=".13" stroke="#8b5cf6"/>
  <text x="81.5" y="178" font-size="13" fill="currentColor" font-weight="bold" text-anchor="middle">Heap</text>
  <text x="81.5" y="193" font-size="10" fill="currentColor" text-anchor="middle">Dynamic allocation</text>
  <rect x="10" y="208" width="143" height="45" rx="4" fill="#d97706" fill-opacity=".13" stroke="#d97706"/>
  <text x="81.5" y="227" font-size="13" fill="currentColor" font-weight="bold" text-anchor="middle">.bss</text>
  <text x="81.5" y="242" font-size="10" fill="currentColor" text-anchor="middle">Zero-initialized</text>
  <rect x="10" y="257" width="143" height="45" rx="4" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/>
  <text x="81.5" y="276" font-size="13" fill="currentColor" font-weight="bold" text-anchor="middle">.data</text>
  <text x="81.5" y="291" font-size="10" fill="currentColor" text-anchor="middle">Initialized data</text>
  <rect x="10" y="306" width="143" height="45" rx="4" fill="#64748b" fill-opacity=".13" stroke="#64748b"/>
  <text x="81.5" y="325" font-size="13" fill="currentColor" font-weight="bold" text-anchor="middle">.text / .rodata</text>
  <text x="81.5" y="340" font-size="10" fill="currentColor" text-anchor="middle">Code / read-only data</text>
  <path d="M81 86 V125 M75 118 L81 126 L87 118 M81 153 V135 M75 142 L81 134 L87 142" stroke="currentColor" stroke-width="1.5" fill="none"/>
  <path d="M155 53 H171" stroke="#94a3b8"/>
  <text x="180" y="52" font-size="11.5" font-family="monospace" fill="currentColor">int a = 10;</text>
  <text x="180" y="67" font-size="10" fill="currentColor">Local variable</text>
  <path d="M155 180 H171" stroke="#94a3b8"/>
  <text x="180" y="179" font-size="11.5" font-family="monospace" fill="currentColor">malloc(100);</text>
  <text x="180" y="194" font-size="10" fill="currentColor">Allocated memory</text>
  <path d="M155 229 H171" stroke="#94a3b8"/>
  <text x="180" y="228" font-size="11.5" font-family="monospace" fill="currentColor">static int x;</text>
  <text x="180" y="243" font-size="10" fill="currentColor">Zero-initialized static</text>
  <path d="M155 278 H171" stroke="#94a3b8"/>
  <text x="180" y="277" font-size="11.5" font-family="monospace" fill="currentColor">static int y = 10;</text>
  <text x="180" y="292" font-size="10" fill="currentColor">Initialized static</text>
  <path d="M155 327 H171" stroke="#94a3b8"/>
  <text x="180" y="326" font-size="11.5" font-family="monospace" fill="currentColor">void fun(void);</text>
  <text x="180" y="341" font-size="10" fill="currentColor">Function code</text>
  <text x="81" y="366" font-size="11" fill="currentColor" text-anchor="middle">Low address</text>
</svg>
</div>

*Typical process memory layout. Actual placement depends on the compiler, architecture, optimization and linker script.*

```c
int a;				/* .bss */
int b = 10;			/* .data */

static int c;			/* .bss */
static int d = 20;		/* .data */

void fun(void)
{
	int e = 10;		/* Typically stack */
	register int f = 20;	/* Register or stack */
	static int g;		/* .bss */
	static int h = 30;	/* .data */
	extern int b;		/* Refers to existing b */
}
```

In embedded systems, the startup code typically copies the `.data` section from Flash to RAM and initializes the `.bss` section to zero before calling `main()`.

#### Storage class vs storage duration

These are two different concepts. C defines four storage durations:

| Storage duration | Example | Lifetime |
|---|---|---|
| Automatic | `int x;` inside function | Block execution |
| Static | `static int x;` | Entire program |
| Thread | `_Thread_local int x;` | Thread lifetime |
| Allocated | `malloc(100)` | Allocation until deallocation |

`malloc()` is not a storage class; it provides dynamically allocated memory.

#### Important interview follow-up questions

| Importance | Question | Answer |
|---|---|---|
| ★★★ | Can a static variable be accessed outside its function? | Not directly by name, but it can be accessed through a valid pointer. |
| ★★★ | Can a static function be called from another file? | Not directly by name, but through a function pointer. |
| ★★★ | Why are static variables initialized to zero? | C guarantees zero initialization for uninitialized objects with static storage duration. |
| ★★★ | Are static variables thread-safe? | No, concurrent modifications may require synchronization. |
| ★★★ | What is the difference between static and extern? | At file scope, static provides internal linkage, while extern normally provides external linkage. |
| ★★★ | Does extern allocate memory? | A declaration without an initializer does not define a new object. |
| ★★★ | What happens to static variables during recursion? | All recursive calls share the same static variable. |
| ★★ | Can a register variable be stored in RAM? | Yes, the compiler decides. |
| ★★ | Can static and volatile be used together? | Yes, they serve different purposes. |
| ★★ | Can a static variable be initialized with a runtime function call? | No, standard C requires a suitable constant initializer for static storage duration. |

**Interview takeaway:** `auto` provides temporary local storage, `register` suggests fast access, `static` provides persistent storage or internal linkage, `extern` enables sharing across translation units, and `thread_local` provides independent storage for each thread.

### What does the static keyword do in different contexts? {E}
The `static` keyword in C controls the **lifetime and linkage** of variables and functions. Its behaviour depends on where it is used.

#### 1. Static local variable

A static local variable retains its value between function calls and is initialized only once.

```c
void fun(void)
{
    static int count = 0;
    count++;
    printf("%d ", count);
}

int main(void)
{
    fun();
    fun();
    fun();
    return 0;
}
```

**Output:** `1 2 3`

Without `static`, the output would be `1 1 1`.

#### 2. Static global variable

A static global variable has internal linkage, meaning it cannot be accessed by name from another source file.

```c
// file1.c
static int count = 10;

// file2.c
extern int count;  // Cannot link to file1's count
```

It is useful for hiding module-specific data.

#### 3. Static function

A static function has internal linkage and can only be called by name within the same translation unit.

```c
static void driver_init(void)
{
    printf("Driver initialized");
}
```

It is commonly used in embedded software and Linux device drivers to hide internal helper functions.

#### 4. Memory location

| Declaration | Typical memory location |
|---|---|
| `static int a = 10;` | `.data` |
| `static int a = 0;` | `.bss` |
| `static int a;` | `.bss` |
| Static function | `.text` |

Static variables exist throughout the program's lifetime.

#### 5. Summary

| Context | Purpose |
|---|---|
| Static local variable | Retains value between function calls |
| Static global variable | Restricts linkage to the current translation unit |
| Static function | Restricts linkage to the current translation unit |

**Interview takeaway:** A static local variable changes its storage duration, whereas a static global variable or function restricts its linkage. Static variables are not automatically thread-safe.

### What is the difference between declaration and definition? {E}
A **declaration** introduces the name and type of a variable or function to the compiler, whereas a **definition** provides the actual variable or function body.

#### 1. Variable declaration and definition

```c
extern int count;  // Declaration
int count = 10;    // Definition
```

- **Declaration:** Tells the compiler that `count` exists and is of type `int`.
- **Definition:** Allocates storage for `count` and initializes it to `10`.

#### 2. Function declaration and definition

```c
int add(int, int);  // Declaration

int add(int a, int b)  // Definition
{
    return a + b;
}
```

The declaration tells the compiler about the function's name, return type and parameter types. The definition provides its implementation.

#### 3. Example using multiple source files

**file1.c**

```c
int count = 100;
```

**file2.c**

```c
extern int count;

void fun(void)
{
    printf("%d", count);
}
```

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 145" width="100%" role="img" aria-label="The linker resolves the count reference in file2.c to the definition in file1.c">
  <rect x="5" y="8" width="155" height="56" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/>
  <text x="82.5" y="28" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">file1.c</text>
  <text x="82.5" y="47" font-size="11" font-family="monospace" fill="currentColor" text-anchor="middle">int count = 100;</text>
  <rect x="180" y="8" width="155" height="56" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/>
  <text x="257.5" y="28" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">file2.c</text>
  <text x="257.5" y="47" font-size="11" font-family="monospace" fill="currentColor" text-anchor="middle">extern int count;</text>
  <path d="M82.5 64 V82 H170 M257.5 64 V82 H170 V99" stroke="currentColor" stroke-width="1.3" fill="none"/>
  <path d="M166 94 L170 99 L174 94" stroke="currentColor" fill="none"/>
  <rect x="80" y="100" width="180" height="37" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="currentColor" stroke-opacity=".5"/>
  <text x="170" y="115" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Linker</text>
  <text x="170" y="129" font-size="10" text-anchor="middle" fill="currentColor">Resolves count reference</text>
</svg>
</div>

The linker resolves the reference in `file2.c` to the definition in `file1.c`.

#### 4. Summary

| Declaration | Definition |
|---|---|
| Introduces name and type | Provides the actual object or function body |
| Can appear multiple times | Normally defined once for an externally linked symbol |
| Does not necessarily allocate memory | Defines storage for an object |
| `extern int a;` | `int a = 10;` |
| `int add(int, int);` | `int add(int a, int b) { return a+b; }` |

**Interview takeaway:** Every definition is a declaration, but every declaration is not necessarily a definition.

### What is the use of the extern keyword? {E}
The `extern` keyword in C is used to **declare a variable or function that is defined elsewhere**, typically in another source file.

It allows multiple source files to access the same global variable without creating separate copies.

#### 1. Using extern with variables

**file1.c**

```c
int count = 100;
```

**file2.c**

```c
extern int count;

void fun(void)
{
    printf("%d", count);
}
```

**Output:** `100`

The compiler knows the type of `count` through its declaration, and the linker resolves its reference to the definition in `file1.c`.

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 172" width="100%" role="img" aria-label="Both source files reference the same count variable in shared memory">
  <rect x="8" y="5" width="148" height="65" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/>
  <text x="82" y="22" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">file1.c</text>
  <text x="82" y="40" font-size="11" font-family="monospace" text-anchor="middle" fill="currentColor">int count = 100;</text>
  <text x="82" y="57" font-size="10" text-anchor="middle" fill="currentColor">Definition</text>
  <rect x="184" y="5" width="148" height="65" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/>
  <text x="258" y="22" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">file2.c</text>
  <text x="258" y="40" font-size="11" font-family="monospace" text-anchor="middle" fill="currentColor">extern int count;</text>
  <text x="258" y="57" font-size="10" text-anchor="middle" fill="currentColor">Declaration</text>
  <path d="M82 70 V91 H170 M258 70 V91 H170 V116" stroke="currentColor" fill="none" stroke-width="1.3"/>
  <path d="M165 111 L170 116 L175 111" stroke="currentColor" fill="none"/>
  <rect x="85" y="116" width="170" height="43" rx="6" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/>
  <text x="170" y="133" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Shared memory (.data)</text>
  <text x="170" y="150" font-size="12" font-family="monospace" text-anchor="middle" fill="currentColor">count = 100</text>
</svg>
</div>

Both source files access the same memory location.

#### 2. Using extern with functions

**file1.c**

```c
void driver_init(void)
{
    printf("Driver initialized");
}
```

**file2.c**

```c
extern void driver_init(void);

void fun(void)
{
    driver_init();
}
```

For ordinary function declarations, `extern` is implicit, so explicitly writing it is generally unnecessary.

#### 3. Does extern allocate memory?

```c
extern int a;       // Declaration
int a = 10;         // Definition
extern int b = 20;  // Definition at file scope
```

An `extern` variable declaration without an initializer normally does not allocate memory. However, an `extern` declaration with an initializer at file scope is a definition.

#### 4. Difference between static and extern

| `static` (file scope) | `extern` (normally) |
|---|---|
| Internal linkage | External linkage |
| Symbol restricted to current translation unit | Symbol accessible across translation units |
| Used for hiding module-specific data | Used for sharing variables and functions |

**Interview takeaway:** `extern` allows multiple source files to share the same global variable or function. The compiler checks its declaration, and the linker resolves its reference to the corresponding definition.

### What is the difference between const and #define? {E}
Both `const` and `#define` are used to represent constant values in C, but they work differently.

`const` creates a **type-qualified object**, whereas `#define` performs **textual substitution during preprocessing**.

#### 1. Using const

```c
const int max = 100;

int main(void)
{
    printf("%d", max);
    return 0;
}
```

- Has a specific data type.
- Cannot be modified through its const-qualified name.
- Can have a memory address.
- Follows C scope rules.

#### 2. Using #define

```c
#define MAX 100

int main(void)
{
    printf("%d", MAX);
    return 0;
}
```

Before compilation, the preprocessor replaces `MAX` with `100`.

```c
printf("%d", 100);
```

The macro itself does not create a variable or allocate memory.

#### 3. How the compiler handles them

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 225" width="100%" role="img" aria-label="Comparison of const and define preprocessing and compilation"><text x="82.5" y="16" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">const</text>
<rect x="5" y="28" width="155" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/>
<text x="82.5" y="49" font-size="11" font-family="monospace" text-anchor="middle" fill="currentColor">const int x = 100;</text>
<path d="M82.5 62 v16 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/>
<rect x="5" y="78" width="155" height="30" rx="5" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/>
<text x="82.5" y="97" font-size="11" text-anchor="middle" fill="currentColor">Preprocessor</text>
<path d="M82.5 108 v16 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/>
<rect x="5" y="124" width="155" height="33" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/>
<text x="82.5" y="145" font-size="11" font-family="monospace" text-anchor="middle" fill="currentColor">const int x = 100;</text>
<path d="M82.5 157 v16 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/>
<rect x="5" y="173" width="155" height="44" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/>
<text x="82.5" y="190" font-size="11" text-anchor="middle" fill="currentColor">Compiler</text>
<text x="82.5" y="205" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Typed object</text>
<text x="257.5" y="16" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">#define</text>
<rect x="180" y="28" width="155" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/>
<text x="257.5" y="49" font-size="11" font-family="monospace" text-anchor="middle" fill="currentColor">#define X 100</text>
<path d="M257.5 62 v16 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/>
<rect x="180" y="78" width="155" height="30" rx="5" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/>
<text x="257.5" y="97" font-size="11" text-anchor="middle" fill="currentColor">Preprocessor</text>
<path d="M257.5 108 v16 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/>
<rect x="180" y="124" width="155" height="33" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/>
<text x="257.5" y="145" font-size="11" font-family="monospace" text-anchor="middle" fill="currentColor">X replaced by 100</text>
<path d="M257.5 157 v16 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/>
<rect x="180" y="173" width="155" height="44" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/>
<text x="257.5" y="190" font-size="11" text-anchor="middle" fill="currentColor">Compiler</text>
<text x="257.5" y="205" font-size="11" font-weight="600" text-anchor="middle" fill="currentColor">Literal value</text>
</svg></div>

#### 4. Memory location

```c
const int a = 10;
#define B 20
```

- `a` may be stored in `.rodata`, stack or another memory region, depending on its scope and compiler optimization.
- `B` has no dedicated memory location. Its value is substituted wherever the macro is used.

#### 5. Difference between const and #define

| Feature | `const` | `#define` |
|---|---|---|
| Processed by | Compiler | Preprocessor |
| Data type | Yes | No inherent type |
| Type checking | Yes | After macro expansion |
| Memory allocation | May require storage | No dedicated storage |
| Address | Can be obtained | Macro itself has no address |
| Scope | C scope rules | Until `#undef` or end of translation unit |
| Debugging | Generally easier | Generally harder |
| Use in `#if` | No | Yes |

#### 6. Use in embedded systems

```c
#define UART_BASE 0x40011000U
#define BUFFER_SIZE 256

const int timeout_ms = 100;
```

`#define` is commonly used for hardware addresses, register masks and compile-time configuration, while `const` is useful for typed, read-only configuration objects.

**Interview takeaway:** Prefer `const` for type safety and read-only objects. Use `#define` for preprocessing, conditional compilation and compile-time constants. In C, a `const int` is not generally an integer constant expression.

### What does const int *p, int *const p and const int *const p mean? {M}
The position of the `const` keyword determines whether the **data, pointer, or both** can be modified.

#### 1. `const int *p` — Pointer to constant data

The pointer can point to another variable, but the data cannot be modified through the pointer.

```c
int a = 10, b = 20;
const int *p = &a;

*p = 30;  // Error
p = &b;   // Allowed
```

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 112" width="100%" role="img" aria-label="Modifiable pointer to read-only data">
  <rect x="10" y="20" width="90" height="44" rx="5" fill="#16a34a" fill-opacity=".13" stroke="#16a34a"/>
  <text x="55" y="38" font-size="13" text-anchor="middle" fill="currentColor" font-weight="600">Pointer p</text>
  <text x="55" y="53" font-size="10" text-anchor="middle" fill="currentColor">Modifiable</text>
  <rect x="235" y="8" width="95" height="38" rx="5" fill="#ef4444" fill-opacity=".12" stroke="#ef4444"/>
  <text x="282" y="31" font-size="13" text-anchor="middle" fill="currentColor">a = 10</text>
  <rect x="235" y="65" width="95" height="38" rx="5" fill="#ef4444" fill-opacity=".12" stroke="#ef4444"/>
  <text x="282" y="88" font-size="13" text-anchor="middle" fill="currentColor">b = 20</text>
  <path d="M100 38 L235 27 m-6 -4 6 4-6 4" stroke="#16a34a" fill="none" stroke-width="1.5"/>
  <path d="M100 48 L235 84 m-5 -6 5 6-7 2" stroke="#16a34a" stroke-dasharray="4 3" fill="none" stroke-width="1.5"/>
  <text x="166" y="106" font-size="10" text-anchor="middle" fill="#16a34a">Can change address</text>
</svg>
</div>

**Note:** The original variable `a` can still be modified directly.

#### 2. `int *const p` — Constant pointer

The pointer cannot point to another variable, but the data can be modified through it.

```c
int a = 10, b = 20;
int *const p = &a;

*p = 30;  // Allowed
p = &b;   // Error
```

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 100" width="100%" role="img" aria-label="Constant pointer to modifiable data">
  <rect x="10" y="15" width="105" height="48" rx="5" fill="#ef4444" fill-opacity=".12" stroke="#ef4444"/>
  <text x="62" y="34" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">Pointer p</text>
  <text x="62" y="50" font-size="11" text-anchor="middle" fill="currentColor">Fixed address</text>
  <path d="M115 39 H225 m-6 -5 6 5-6 5" stroke="currentColor" fill="none" stroke-width="1.5"/>
  <rect x="225" y="15" width="105" height="48" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/>
  <text x="277" y="34" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">a = 30</text>
  <text x="277" y="50" font-size="11" text-anchor="middle" fill="currentColor">Modifiable data</text>
  <text x="170" y="85" font-size="11" text-anchor="middle" fill="currentColor">Address fixed, data can change</text>
</svg>
</div>

#### 3. `const int *const p` — Constant pointer to constant data

Neither the pointer nor the data can be modified through the pointer.

```c
int a = 10, b = 20;
const int *const p = &a;

*p = 30;  // Error
p = &b;   // Error
```

<div style="max-width:680px;margin:16px 0">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 100" width="100%" role="img" aria-label="Constant pointer to read-only data">
  <rect x="10" y="15" width="105" height="48" rx="5" fill="#ef4444" fill-opacity=".12" stroke="#ef4444"/>
  <text x="62" y="34" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">Pointer p</text>
  <text x="62" y="50" font-size="11" text-anchor="middle" fill="currentColor">Fixed address</text>
  <path d="M115 39 H225 m-6 -5 6 5-6 5" stroke="currentColor" fill="none" stroke-width="1.5"/>
  <rect x="225" y="15" width="105" height="48" rx="5" fill="#ef4444" fill-opacity=".12" stroke="#ef4444"/>
  <text x="277" y="34" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">a = 10</text>
  <text x="277" y="50" font-size="11" text-anchor="middle" fill="currentColor">Read-only via p</text>
  <text x="170" y="85" font-size="11" text-anchor="middle" fill="currentColor">Neither operation is allowed through p</text>
</svg>
</div>

#### 4. Comparison table

| Declaration | Change data (`*p`)? | Change address (`p`)? |
|---|---|---|
| `int *p` | Yes | Yes |
| `const int *p` | No | Yes |
| `int *const p` | Yes | No |
| `const int *const p` | No | No |

#### 5. Use in embedded systems

A pointer to a read-only hardware status register at a fixed address:

```c
const volatile uint32_t *const status =
    (const volatile uint32_t *)0x40000000U;
```

- First `const`: Software cannot modify the register through this pointer.
- `volatile`: Hardware may change the register value.
- Second `const`: The pointer cannot change its address.

**Interview takeaway:** If `const` appears before `*`, the pointed-to data is read-only through the pointer. If `const` appears after `*`, the pointer itself is constant. If it appears on both sides, both restrictions apply.

### What is the difference between a macro and an inline function? {M}
A **macro** performs textual substitution during preprocessing, whereas an **inline function** is a normal function that the compiler may expand directly at the calling location to reduce function call overhead.

#### 1. Macro

A macro is defined using `#define`.

```c
#define SQUARE(x) ((x) * (x))

int main(void)
{
    int a = SQUARE(5);
    return 0;
}
```

During preprocessing:

```c
int a = ((5) * (5));
```

The preprocessor replaces the macro with its corresponding expression.

#### 2. Inline function

An inline function is defined using the `inline` keyword.

```c
static inline int square(int x)
{
    return x * x;
}

int main(void)
{
    int a = square(5);
    return 0;
}
```

The compiler may replace the function call with its implementation, avoiding function call overhead.

However, **the inline keyword does not guarantee inlining.**

#### 3. How they work internally

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 254" width="100%" role="img" aria-label="Macro expansion by preprocessor compared with compiler function inlining"><text x="82.5" y="16" font-size="13" font-weight="600" fill="currentColor" text-anchor="middle">Macro</text><rect x="5" y="28" width="155" height="31" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="82.5" y="48" font-size="11" text-anchor="middle" fill="currentColor">SQUARE(5)</text><path d="M82.5 59 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="5" y="74" width="155" height="31" rx="5" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/><text x="82.5" y="94" font-size="11" text-anchor="middle" fill="currentColor">Preprocessor</text><path d="M82.5 105 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="5" y="120" width="155" height="31" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="82.5" y="140" font-size="11" text-anchor="middle" fill="currentColor">((5) * (5))</text><path d="M82.5 151 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="5" y="166" width="155" height="31" rx="5" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/><text x="82.5" y="186" font-size="11" text-anchor="middle" fill="currentColor">Compiler</text><path d="M82.5 197 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="5" y="212" width="155" height="31" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="82.5" y="232" font-size="11" text-anchor="middle" fill="currentColor">Machine code</text><text x="257.5" y="16" font-size="13" font-weight="600" fill="currentColor" text-anchor="middle">Inline function</text><rect x="180" y="28" width="155" height="31" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="257.5" y="48" font-size="11" text-anchor="middle" fill="currentColor">square(5)</text><path d="M257.5 59 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="180" y="74" width="155" height="31" rx="5" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/><text x="257.5" y="94" font-size="11" text-anchor="middle" fill="currentColor">Preprocessor</text><path d="M257.5 105 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="180" y="120" width="155" height="31" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="257.5" y="140" font-size="11" text-anchor="middle" fill="currentColor">square(5)</text><path d="M257.5 151 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="180" y="166" width="155" height="31" rx="5" fill="#eab308" fill-opacity=".12" stroke="#ca8a04"/><text x="257.5" y="186" font-size="11" text-anchor="middle" fill="currentColor">Compiler</text><path d="M257.5 197 v15 m-4 -5 4 5 4 -5" stroke="currentColor" fill="none"/><rect x="180" y="212" width="155" height="31" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="257.5" y="232" font-size="11" text-anchor="middle" fill="currentColor">Machine code</text></svg></div>

A macro is expanded by the preprocessor, while function inlining is performed by the compiler.

#### 4. Problems with macros

Consider the following example:

```c
#define SQUARE(x) ((x) * (x))

int i = 5;
int result = SQUARE(i++);
```

After macro expansion:

```c
int result = ((i++) * (i++));
```

This causes **undefined behaviour** because `i` is modified twice without sequencing.

With an inline function:

```c
static inline int square(int x)
{
    return x * x;
}

int i = 5;
int result = square(i++);
```

Result:

```text
result = 25
i = 6
```

The argument is evaluated only once.

#### 5. Comparison table

| Feature | Macro | Inline function |
|---|---|---|
| Keyword | `#define` | `inline` |
| Processed by | Preprocessor | Compiler |
| Type checking | After expansion | Function type checking |
| Argument evaluation | May occur multiple times | Once per argument |
| Function call overhead | None | None if inlined |
| Debugging | More difficult | Easier |
| Code size | May increase | May increase if inlined |
| Function address | Not available for macro itself | Can be obtained |
| Scope | Preprocessor rules | C scope rules |

#### 6. Use in embedded systems

**Macro for register masks:**

```c
#define BIT(n) (1U << (n))

#define UART_ENABLE BIT(3)
```

**Inline function for register operations:**

```c
static inline void set_bit(volatile uint32_t *reg,
                           uint32_t mask)
{
    *reg |= mask;
}
```

Inline functions are commonly used in firmware, HAL libraries and Linux kernel drivers for small, frequently executed operations.

**Note:** This register operation is a read-modify-write and is not necessarily atomic or safe for every hardware register.

**Interview takeaway:** Prefer inline functions for type safety and single argument evaluation. Use macros for compile-time constants, register masks, conditional compilation and operations requiring preprocessor substitution.

### Why should macro arguments and bodies be wrapped in parentheses? {E}
Macro arguments and bodies should be wrapped in parentheses to **avoid unexpected results caused by operator precedence during macro expansion.**

The preprocessor performs textual substitution without understanding the intended mathematical operation.

#### 1. Macro without parentheses

```c
#define SQUARE(x) x*x

int result = SQUARE(2+3);
```

After macro expansion:

```c
int result = 2+3*2+3;
```

Since multiplication has higher precedence than addition:

```text
result = 2 + 6 + 3
result = 11
```

Expected result: `25`

#### 2. Macro with argument parentheses

```c
#define SQUARE(x) (x)*(x)

int result = SQUARE(2+3);
```

After macro expansion:

```c
int result = (2+3)*(2+3);
```

**Output:** `25`

However, another problem remains when the macro is used inside a larger expression.

```c
int result = 100 / SQUARE(5);
```

After expansion:

```c
int result = 100 / (5)*(5);
```

**Output:** `100`, instead of `4`.

This happens because multiplication and division have the same precedence and are evaluated from left to right.

#### 3. Correct macro implementation

Wrap both individual arguments and the entire macro body in parentheses.

```c
#define SQUARE(x) ((x)*(x))

int result = 100 / SQUARE(5);
```

After expansion:

```c
int result = 100 / ((5)*(5));
```

**Output:** `4`

#### 4. Macro expansion comparison

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 220" width="100%" role="img" aria-label="Macro expansion comparison: incorrect result 11 versus correct result 25"><rect x="5" y="5" width="330" height="100" rx="7" fill="#dc2626" fill-opacity=".06" stroke="#dc2626"/>
<text x="170" y="22" font-size="12" font-weight="600" fill="#dc2626" text-anchor="middle">Incorrect macro</text>
<text x="170" y="40" font-size="11" font-family="monospace" fill="currentColor" text-anchor="middle">#define SQUARE(x) x*x</text>
<text x="170" y="56" font-size="10" fill="currentColor" text-anchor="middle">SQUARE(2+3) expands to</text>
<text x="170" y="75" font-size="13" font-family="monospace" fill="currentColor" text-anchor="middle">2 + 3 * 2 + 3</text>
<text x="170" y="94" font-size="12" font-weight="600" fill="#dc2626" text-anchor="middle">11 (Incorrect)</text>
<rect x="5" y="115" width="330" height="100" rx="7" fill="#16a34a" fill-opacity=".06" stroke="#16a34a"/>
<text x="170" y="132" font-size="12" font-weight="600" fill="#16a34a" text-anchor="middle">Correct macro</text>
<text x="170" y="150" font-size="11" font-family="monospace" fill="currentColor" text-anchor="middle">#define SQUARE(x) ((x)*(x))</text>
<text x="170" y="166" font-size="10" fill="currentColor" text-anchor="middle">SQUARE(2+3) expands to</text>
<text x="170" y="185" font-size="13" font-family="monospace" fill="currentColor" text-anchor="middle">((2 + 3) * (2 + 3))</text>
<text x="170" y="204" font-size="12" font-weight="600" fill="#16a34a" text-anchor="middle">25 (Correct)</text>
</svg></div>

#### 5. Use in embedded systems

Macros are frequently used for register masks and bit manipulation.

```c
#define BIT(n) (1U << (n))
#define SET_BIT(reg, n) ((reg) |= BIT(n))
#define CLEAR_BIT(reg, n) ((reg) &= ~BIT(n))
```

Parentheses ensure correct expansion when expressions are passed as arguments. The bit position must be within the valid width of the unsigned operand.

#### 6. Comparison table

| Macro definition | Expression | Result |
|---|---|---|
| `#define SQ(x) x*x` | `SQ(2+3)` | 11 |
| `#define SQ(x) (x)*(x)` | `SQ(2+3)` | 25 |
| `#define SQ(x) (x)*(x)` | `100/SQ(5)` | 100 |
| `#define SQ(x) ((x)*(x))` | `100/SQ(5)` | 4 |

**Note:** Parentheses do not prevent multiple argument evaluation. For example, `SQUARE(i++)` still causes undefined behaviour.

**Interview takeaway:** Always wrap individual macro arguments and the entire expression macro body in parentheses to prevent operator precedence problems. Prefer inline functions when arguments may have side effects.

### Why are multi-line macros wrapped in do { } while(0)? {M}
A multi-statement macro is wrapped in `do { ... } while (0)` to make it behave like **one C statement**, even when used inside an unbraced `if-else`.

#### 1. Problem without a wrapper

```c
#define RESET(a,b) (a)=0; (b)=0

if (error)
    RESET(x,y);
```

After expansion, only `x=0` is conditional; `y=0` executes regardless of the condition.

#### 2. Why braces alone are insufficient

```c
#define RESET(a,b) { (a)=0; (b)=0; }

if (error)
    RESET(x,y);
else
    recover();
```

The semicolon after the closing brace becomes a separate empty statement, so the `else` cannot attach to the `if`.

#### 3. Correct implementation

```c
#define RESET(a,b) do { \
    (a) = 0;           \
    (b) = 0;           \
} while (0)

if (error)
    RESET(x,y);
else
    recover();
```

The body executes once and the caller's semicolon completes the do-while statement. There is no useful loop to execute again; optimizing compilers remove unnecessary loop overhead.

#### 4. Use in firmware

```c
#define LOG_ERROR(msg) do { \
    log_message(msg);       \
    error_count++;          \
} while (0)
```

This is useful for logging, assertions and grouped register operations. It does not make the operations atomic or protect against interrupts.

**Interview takeaway:** Use `do { ... } while (0)` for multi-statement macros. Prefer a typed inline function when preprocessing is unnecessary. The wrapper does not fix repeated argument evaluation, and `break` or `continue` inside it affects the wrapper loop.

### What are # and ## in macros? {M}
The C preprocessor provides two operators for manipulating macro arguments: **`#` (stringification)** and **`##` (token pasting)**.

#### 1. Stringification operator (#)

It converts a macro argument's spelling into a string literal.

```c
#define STR(x) #x

printf("%s", STR(hello));
```

Expansion: `printf("%s", "hello");`

**Output:** `hello`

It does not evaluate the argument. For example, `STR(2+3)` produces the string `"2+3"`, not `"5"`.

#### 2. Token pasting operator (##)

It combines two preprocessing tokens into a single token.

```c
#define JOIN(a,b) a##b

int JOIN(reg,1) = 100;
printf("%d", reg1);
```

Expansion: `int reg1 = 100;`

**Output:** `100`

The combined token must be valid.

#### 3. Expanding a macro before stringification

```c
#define VERSION 3
#define STR_RAW(x) #x
#define STR_EXPAND(x) STR_RAW(x)

STR_RAW(VERSION)     // "VERSION"
STR_EXPAND(VERSION)  // "3"
```

Arguments immediately used with `#` or `##` are not macro-expanded first. An extra macro layer allows expansion before stringification or pasting.

#### 4. Embedded debugging example

```c
#define CHECK(x) do {                 \
    if (!(x)) log_error(#x);          \
} while (0)

CHECK(buffer != NULL);
```

On failure the logger receives the expression's spelling.

| Operator | Operation | Example |
|---|---|---|
| `#` | Stringify | `STR(ready)` becomes `"ready"` |
| `##` | Paste tokens | `JOIN(uart,2)` becomes `uart2` |

**Interview takeaway:** These operators operate on preprocessing tokens, not runtime strings or values.

### What is the difference between #include <file> and #include "file"? {E}
The difference between `#include <file>` and `#include "file"` is **the order in which the C preprocessor searches for the header file.**

#### 1. `#include <file>`

```c
#include <stdio.h>
#include <stdint.h>
```

The preprocessor searches in configured include directories, typically:

- Directories specified using the `-I` compiler option.
- Standard compiler and system include directories, such as `/usr/include`.

It does not normally search the directory containing the current source file first.

**Used for:** Standard library, system and external library headers.

#### 2. `#include "file"`

```c
#include "uart.h"
#include "gpio.h"
```

The preprocessor typically searches in the following order:

1. Directory containing the current source file.
2. Directories specified using `-iquote` (GCC).
3. Directories specified using `-I`.
4. Standard system include directories.

**Used for:** Project-specific and user-defined header files.

#### 3. Embedded C example

```c
#include <stdint.h>
#include "stm32f4xx.h"
#include "uart.h"

int main(void)
{
    uint32_t data = 100;
    UART_Init();
}
```

- `stdint.h` — Standard C library header.
- `stm32f4xx.h` — MCU-specific header.
- `uart.h` — Project-specific driver header.

#### 4. What happens internally?

<div style="max-width:580px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 228" width="100%" role="img" aria-label="Header search during C preprocessing" font-family="system-ui,sans-serif"><rect x="70" y="5" width="200" height="34" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="26" font-size="12" fill="currentColor" text-anchor="middle" font-weight="600">C source file (.c)</text><path d="M170 39 V54 M166 50 L170 55 L174 50" stroke="currentColor" opacity=".5" fill="none"/><rect x="70" y="55" width="200" height="34" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="76" font-size="12" fill="currentColor" text-anchor="middle">Preprocessor</text><path d="M170 89 V101 H82 V112 M170 101 H258 V112" stroke="currentColor" opacity=".5" fill="none"/><rect x="3" y="112" width="158" height="52" rx="6" fill="#16a34a" fill-opacity=".09" stroke="#16a34a"/><text x="82" y="131" font-size="12" fill="currentColor" text-anchor="middle">#include "file"</text><text x="82" y="149" font-size="10" fill="currentColor" text-anchor="middle">Local directory first</text><rect x="179" y="112" width="158" height="52" rx="6" fill="#0284c7" fill-opacity=".09" stroke="#0284c7"/><text x="258" y="131" font-size="12" fill="currentColor" text-anchor="middle">#include &lt;file&gt;</text><text x="258" y="149" font-size="10" fill="currentColor" text-anchor="middle">Include directories</text><path d="M82 164 V179 H258 V164 M170 179 V192" stroke="currentColor" opacity=".5" fill="none"/><rect x="55" y="192" width="230" height="32" rx="6" fill="#64748b" fill-opacity=".13" stroke="#64748b"/><text x="170" y="212" font-size="11" fill="currentColor" text-anchor="middle">Header content included in source</text></svg></div>

The preprocessor effectively replaces the `#include` directive with the processed contents of the header file before compilation.

```bash
gcc -E main.c -o main.i
```

You can inspect `main.i` to see the preprocessed source code.

There is **no runtime overhead or CPU-level difference** between these two directives.

#### 5. Key differences

| Feature | `#include <file>` | `#include "file"` |
|---|---|---|
| Local source directory first | No, typically | Yes, typically |
| System directories | Yes | Yes |
| Custom `-I` directories | Yes | Yes |
| Common usage | Standard libraries | Project headers |
| Processing stage | Preprocessing | Preprocessing |
| Runtime overhead | None | None |

**What the interviewer wants to hear:** Double quotes typically search the directory containing the source file first and then the configured include paths, whereas angle brackets directly search configured include paths. Both are handled by the preprocessor, not at runtime. The exact search order is implementation-defined.

### What are include guards and #pragma once? {E}
Include guards and `#pragma once` prevent a header from being processed multiple times within the **same translation unit**.

#### 1. Why are they needed?

Suppose both `uart.h` and `spi.h` include `common.h`, and `main.c` includes both driver headers.

```text
          main.c
         /      \
      uart.h   spi.h
         \      /
         common.h
```

Without protection, definitions such as a structure type in `common.h` could be processed twice and cause a compilation error.

#### 2. Include guards

```c
#ifndef COMMON_H_INCLUDED
#define COMMON_H_INCLUDED

struct config {
    int speed;
};

#endif
```

On the first inclusion the macro is undefined, so the contents are processed and the guard becomes defined. Later inclusions skip the guarded content.

#### 3. Using #pragma once

```c
#pragma once

struct config {
    int speed;
};
```

This instructs supporting compilers to process the header only once.

#### 4. Comparison

| Include guard | #pragma once |
|---|---|
| Standard C preprocessor directives | Widely supported compiler extension |
| Requires a unique macro name | No guard macro needed |
| Works with conforming C preprocessors | Depends on compiler and file identity handling |

Include guards do not prevent duplicate external object definitions across different source files. Put declarations in headers and ordinary external definitions in one source file.

**Interview takeaway:** Both prevent repeated header processing; include guards are the portable choice.

### What is the difference between typedef and #define for creating type names? {E}
The `typedef` keyword creates a **type alias** understood by the C compiler. A `#define` macro merely replaces preprocessing tokens.

#### 1. Using typedef

```c
typedef unsigned int uint;

uint count = 10;
```

The compiler treats `uint` as an alias for `unsigned int`. It follows C type and scope rules.

#### 2. Using #define

```c
#define UINT unsigned int

UINT count = 10;
```

The preprocessor substitutes `unsigned int` for `UINT` before the compiler analyzes the declaration.

#### 3. Important pointer example

```c
typedef int *IntPtr;

IntPtr a, b;  // Both are int pointers

#define PTR int *

PTR x, y;     // x is int pointer, y is int
```

The last declaration expands to:

```c
int *x, y;
```

The asterisk belongs to the declarator for `x`, not the common base type.

#### 4. Embedded use

```c
typedef struct {
    unsigned int baud;
    unsigned int port;
} uart_config_t;

uart_config_t cfg = {115200, 1};
```

Aliases are useful for structures, callback types and complex declarations.

| Feature | typedef | #define |
|---|---|---|
| Handled by | Compiler | Preprocessor |
| Meaning | Type alias | Token substitution |
| Scope | C scope | Macro visibility |
| Pointer declarations | Preserves aliased pointer type | Depends on expanded syntax |

**Interview takeaway:** Prefer `typedef` for type names. It creates an alias, not a distinct new type in C. Use `#define` for preprocessing and configuration.

### What is undefined behaviour? Give examples. {M}
Undefined behaviour (UB) occurs when a program performs an operation for which the **C standard imposes no requirements**. The program may crash, produce unexpected results or appear to work.

#### 1. Examples

```c
int a[5];
a[5] = 10;    // Out-of-bounds write

int *p = NULL;
*p = 20;      // NULL dereference
```

```c
int n = INT_MAX;
n++;          // Signed integer overflow

int divisor = 0;
int x = 10 / divisor; // Division by zero
```

Other common examples include reading uninitialized automatic integers, accessing freed memory, invalid shift counts and data races on ordinary shared objects.

#### 2. Why optimization matters

```c
int greater(int x)
{
    return x + 1 > x;
}
```

A compiler may optimize this function to return 1 because signed overflow is undefined; it need not support a wrapping result for `INT_MAX`.

#### 3. Safe alternatives

- Validate indices and pointers before accessing memory.
- Check arithmetic bounds and use unsigned types when modular arithmetic is intended.
- Use atomics or locks for concurrent access.
- Use warnings, sanitizers and static analysis on supported platforms.

#### 4. Related terms

| Behaviour | Meaning |
|---|---|
| Undefined | No requirements imposed by the standard |
| Unspecified | One of several permitted behaviours; documentation not required |
| Implementation-defined | Implementation selects and documents a permitted behaviour |

For example, function argument evaluation order is generally unspecified, and plain `char` signedness is implementation-defined.

**Interview takeaway:** Correct behaviour on one board or at `-O0` is not proof of valid C. Fix the underlying UB instead of disabling optimization.

### What is a sequence point? {H}
A sequence point establishes a boundary at which preceding evaluations and side effects have completed before subsequent ones begin. Modern C describes this more generally using **sequenced-before** relationships.

#### 1. Defined sequence

```c
int i = 5;
i++;
i++;

printf("%d", i);
```

**Output:** `7`

Each expression statement completes before the next one.

#### 2. Undefined behaviour

```c
int i = 5;
int x = i++ + i++;
```

The operands of `+` are not sequenced relative to one another. Both modify `i`, causing undefined behaviour in C.

Similarly, `i = i++ + 1;` is undefined.

#### 3. Operators that provide sequencing

```c
if (p != NULL && *p == 10) {
    // Safe dereference if p is valid and non-NULL
}
```

The left operand of `&&` is evaluated first. The right operand is evaluated only if needed. The same short-circuit principle applies to `||`. The comma operator and the first operand of `?:` also establish sequencing.

#### 4. Function arguments

```c
printf("%d %d", i++, i++);
```

This has undefined behaviour in C. A comma separating function arguments is not the comma operator, and argument evaluation order is generally unspecified.

Use separate statements instead:

```c
int a = i++;
int b = i++;
printf("%d %d", a, b);
```

**Interview takeaway:** Avoid unsequenced modifications to the same scalar, or an unsequenced modification and read of its value. Operator precedence determines expression grouping, not evaluation order.

### What is the size of an int, and what are fixed-width types? {E}
The size of `int` is **implementation-defined**. C guarantees a minimum range of -32767 to 32767, but does not require `int` to be 32 bits.

#### 1. Check the actual size

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    printf("%zu bytes\n", sizeof(int));
    printf("%zu bits\n", sizeof(int) * CHAR_BIT);
}
```

Typical ARM Linux output is 4 bytes and 32 bits. Some microcontrollers use a 16-bit `int`.

#### 2. Fixed-width integers

The `<stdint.h>` header defines exact-width types where the implementation supports them.

| Signed type | Unsigned type | Width |
|---|---|---|
| `int8_t` | `uint8_t` | 8 bits |
| `int16_t` | `uint16_t` | 16 bits |
| `int32_t` | `uint32_t` | 32 bits |
| `int64_t` | `uint64_t` | 64 bits |

#### 3. Why embedded software uses them

```c
#include <stdint.h>

uint8_t command = 0xA5;
uint16_t sensor_value = 1024;
uint32_t reg_mask = 0x80000000u;
```

These types express the intended register, protocol or data width independently of the size of `int`. Use explicit byte-order conversion for serialized data.

#### 4. Other useful types

`size_t` represents object sizes, `uintptr_t` (if provided) can hold converted object pointer values, and `uint_fast32_t` provides an unsigned type of at least 32 bits selected for speed.

**Interview takeaway:** Never assume `sizeof(int)` is 4 or that a C byte is always 8 bits. Use fixed-width types for hardware and protocol fields when available, and `<inttypes.h>` format macros when printing them.

### Is char signed or unsigned, and why does it matter? {M}
C has three distinct character types: `char`, `signed char` and `unsigned char`. Whether plain `char` behaves as signed or unsigned is **implementation-defined**.

#### 1. Range on typical 8-bit-byte systems

| Type | Range |
|---|---|
| `signed char` | -128 to 127 |
| `unsigned char` | 0 to 255 |
| `char` | Depends on compiler and target |

#### 2. Example

```c
#include <stdio.h>

unsigned char a = 0xFF;
char b = (char)a;

printf("%u\n", (unsigned int)a);
printf("%d\n", (int)b);
```

The first line prints 255. The second commonly prints -1 when plain char is signed, or 255 when it is unsigned. The conversion to a signed type when the value is not representable is implementation-dependent in traditional C.

#### 3. Why it matters in embedded systems

A binary protocol may contain the byte 0xFF. Using signed char can turn this byte into a negative value after integer promotion, affecting comparisons, indexing and bit shifts.

```c
unsigned char rx = 0xFF;

if (rx == 0xFF)
    handle_command();
```

Use unsigned char for object representations or `uint8_t` for exactly eight bits where available.

#### 4. Check the target

```c
#include <limits.h>

#if CHAR_MIN < 0
    // Plain char is signed.
#else
    // Plain char is unsigned.
#endif
```

**Interview takeaway:** Use plain char for text and explicitly signed or unsigned types when numeric interpretation matters. Cast to unsigned char before passing a potentially negative char to character classification functions such as `isalpha()`.

### What is integer promotion? {M}
Integer promotion converts integer types with sufficiently low rank, such as `char` and `short`, to `int` if it can represent all their values, otherwise to `unsigned int`. This happens before many arithmetic and bitwise operations.

#### 1. Arithmetic example

```c
uint8_t a = 200;
uint8_t b = 100;

int result = a + b;       // 300
uint8_t small = a + b;    // 44
```

On a typical 32-bit-int target:

1. Both operands are promoted to int.
2. Addition produces 300.
3. Assignment to uint8_t converts 300 modulo 256, giving 44.

The addition itself does not occur in an eight-bit type.

#### 2. Bitwise complement example

```c
uint8_t mask = 0x0F;

int x = ~mask;
uint8_t y = (uint8_t)~mask;
```

On a typical 32-bit two's-complement target, `x` has the bit pattern 0xFFFFFFF0, while `y` is 0xF0.

The complement acts on the promoted type, not just the original eight bits.

#### 3. Embedded example: constructing a register value

```c
uint8_t byte = 0xAB;
uint32_t reg = (uint32_t)byte << 24;
```

Casting before shifting ensures unsigned 32-bit arithmetic. On a common 32-bit-int system, shifting the promoted signed value directly by 24 would overflow the representable signed range.

**Interview takeaway:** Small integer operands may be promoted before arithmetic. Watch the type of intermediate expressions, especially when manipulating registers, shifts and masks.

### What happens when you compare signed and unsigned integers? {M}
C applies the **usual arithmetic conversions** to operands of comparisons. Depending on type rank and representable range, a signed value can be converted to an unsigned value.

#### 1. Unexpected result

```c
int a = -1;
unsigned int b = 1;

if (a < b)
    printf("True");
else
    printf("False");
```

**Output:** `False`

Because both have the same rank, a is converted to unsigned int. Conversion of -1 gives UINT_MAX.

On a typical 32-bit target:

| Operand | Before conversion | After conversion |
|---|---:|---:|
| a | -1 | 4294967295 |
| b | 1 | 1 |

The converted comparison is false.

#### 2. Why this matters in embedded code

```c
int index = -1;
size_t len = 16;

if (index < len) {
    // Do not rely on mixed-type comparison alone.
}
```

The correct check must first reject a negative index.

```c
if (index >= 0 && (size_t)index < len) {
    // Access buffer[index] if buffer is valid.
}
```

#### 3. Does unsigned always win?

No. If a higher-ranked signed type can represent all values of the unsigned operand, the unsigned operand is converted to the signed type. Otherwise, the rules may select an unsigned common type.

**Interview takeaway:** Do not mix signed error values and unsigned lengths without checking their ranges. Enable compiler warnings such as `-Wsign-compare`.

### What is the difference between ++i and i++? {E}
Both operators increment a variable by one. The difference is the **value produced by the expression**.

#### 1. Pre-increment (++i)

```c
int i = 5;
int a = ++i;
```

The expression produces the incremented value.

**Result:** `i = 6, a = 6`

#### 2. Post-increment (i++)

```c
int i = 5;
int a = i++;
```

The expression produces the original value, while i is also incremented.

**Result:** `i = 6, a = 5`

| Expression | Value assigned to a | Final i (initially 5) |
|---|---:|---:|
| `a = ++i;` | 6 | 6 |
| `a = i++;` | 5 | 6 |

#### 3. Embedded example

```c
uint8_t buffer[4] = {10,20,30,40};
unsigned int index = 0;

uint8_t value = buffer[index++];
```

The code reads buffer[0], which contains 10, and then index becomes 1 by the end of the statement.

#### 4. Is one faster?

When the expression result is unused, `++i;` and `i++;` perform the same update for an ordinary C integer. Optimizing compilers normally generate equivalent code.

**Interview takeaway:** Prefix produces the new value, postfix produces the old value. Avoid expressions such as `i++ + ++i`, which contain unsequenced modifications and cause undefined behaviour.

### What is the difference between a structure and a union? {E}
A **structure** stores each member in a separate region of memory, while a **union** overlays its members in the same storage.

#### 1. Structure

```c
struct Data {
    int a;
    char b;
};

struct Data d = {100, 'X'};
```

Both members hold their own values simultaneously. On a typical ABI with four-byte int alignment, sizeof(struct Data) is 8 bytes.

#### 2. Union

```c
union Data {
    int a;
    char b;
};

union Data u;
u.a = 100;
u.b = 'X';
```

Writing b changes part of the storage also occupied by a. Do not expect a to retain its original independent value. Typical size is 4 bytes.

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 340 183" role="img" aria-label="Typical structure uses separate member storage, union members overlap" font-family="system-ui,sans-serif"><text x="8" y="18" font-size="11" fill="currentColor">Structure: 8 bytes (P = padding)</text><rect x="8" y="24" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="21.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="35" y="24" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="48.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="62" y="24" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="75.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="89" y="24" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="102.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="116" y="24" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="129.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="143" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="156.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="170" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="183.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="197" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="210.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><text x="8" y="75" font-size="11" fill="currentColor">Union viewed as int member</text><rect x="8" y="81" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="21.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="35" y="81" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="48.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="62" y="81" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="75.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="89" y="81" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="102.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">a</text><text x="8" y="132" font-size="11" fill="currentColor">Same union storage viewed as char member</text><rect x="8" y="138" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="21.5" y="155" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="35" y="138" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="48.5" y="155" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="62" y="138" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="75.5" y="155" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="89" y="138" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="102.5" y="155" font-size="12" text-anchor="middle" fill="currentColor">P</text></svg></div>

For the union's char view, P denotes bytes outside the char member, not necessarily ordinary structure padding.

#### 3. Embedded use case: tagged data

```c
enum Kind { TEMPERATURE, RAW };
struct Message {
    enum Kind kind;
    union {
        float temp;
        uint32_t raw;
    } value;
};
```

The tag identifies which union member contains the meaningful value. This is useful when messages carry one of several payload types.

| Feature | Structure | Union |
|---|---|---|
| Member storage | Separate | Shared |
| Size | All members plus padding | Largest member plus required padding |
| Independent values | All members | Not simultaneous independent storage |

**Interview takeaway:** Use structures for related fields and unions when alternative representations share storage. Union type-punning has representation-dependent results; use explicit conversions for portable protocol handling.

### What is structure padding and how do you avoid it? {M}
Structure padding is unused storage inserted by the compiler to satisfy **member alignment and overall structure alignment**.

#### 1. Example

```c
struct A {
    char a;
    int b;
    char c;
};
```

Assuming four-byte int size and alignment:

| Member | Offset |
|---|---:|
| a | 0 |
| b | 4 |
| c | 8 |

The structure typically occupies 12 bytes, not 6.

#### 2. Reduce padding by rearranging members

```c
struct B {
    int b;
    char a;
    char c;
};
```

Now the int starts at offset zero, the chars occupy offsets four and five, and two tail padding bytes remain.

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 340 126" role="img" aria-label="Reordering structure members reduces padding from six bytes to two bytes on the assumed ABI" font-family="system-ui,sans-serif"><text x="8" y="18" font-size="11" fill="currentColor">Before: 12 bytes</text><rect x="8" y="24" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="21.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="35" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="48.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="62" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="75.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="89" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="102.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="116" y="24" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="129.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="143" y="24" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="156.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="170" y="24" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="183.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="197" y="24" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="210.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="224" y="24" width="27" height="25" fill="#a855f7" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="237.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">c</text><rect x="251" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="264.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="278" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="291.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="305" y="24" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="318.5" y="41" font-size="12" text-anchor="middle" fill="currentColor">P</text><text x="8" y="75" font-size="11" fill="currentColor">After: 8 bytes</text><rect x="8" y="81" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="21.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="35" y="81" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="48.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="62" y="81" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="75.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="89" y="81" width="27" height="25" fill="#3b82f6" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="102.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">b</text><rect x="116" y="81" width="27" height="25" fill="#16a34a" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="129.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">a</text><rect x="143" y="81" width="27" height="25" fill="#a855f7" fill-opacity=".6" stroke="currentColor" stroke-width=".5"/><text x="156.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">c</text><rect x="170" y="81" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="183.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">P</text><rect x="197" y="81" width="27" height="25" fill="#94a3b8" fill-opacity=".2" stroke="currentColor" stroke-width=".5"/><text x="210.5" y="98" font-size="12" text-anchor="middle" fill="currentColor">P</text></svg></div>

#### 3. Packed structures

GCC and Clang support a packing attribute:

```c
struct __attribute__((packed)) Packet {
    uint8_t type;
    uint32_t length;
};
```

On an eight-bit-byte target this commonly occupies five bytes. However, the 32-bit member may be unaligned, causing slower accesses or hardware faults depending on the platform and access instruction.

#### 4. Verify layout

```c
#include <stddef.h>

printf("%zu", sizeof(struct A));
printf("%zu", offsetof(struct A, b));
```

`offsetof()` returns the byte offset of a non-bit-field member. Use `_Static_assert` for required ABI layouts.

**Interview takeaway:** Rearrange members to reduce padding where ABI compatibility permits. Avoid packing by default; use explicit serialization for protocols and never assume that the C structure layout matches a hardware or wire format.

### What are bit-fields and what are their drawbacks? {M}
Bit-fields allow structure members to occupy a specified number of bits rather than an entire integer member.

#### 1. Example

```c
struct Status {
    unsigned int ready : 1;
    unsigned int mode  : 3;
    unsigned int error : 1;
};

struct Status s = {1, 5, 0};
```

The ready and error fields store one bit each; mode stores three bits (0–7).

#### 2. Conceptual representation

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 88" width="100%" role="img" aria-label="One illustrative five-bit field layout, not guaranteed by C">
<rect x="10" y="23" width="110" height="34" fill="#94a3b8" fill-opacity=".15" stroke="#94a3b8"/><text x="65" y="44" text-anchor="middle" font-size="11" fill="currentColor">Unused / other</text>
<rect x="120" y="23" width="42" height="34" fill="#a855f7" fill-opacity=".2" stroke="#a855f7"/><text x="141" y="44" text-anchor="middle" font-size="10" fill="currentColor">error</text>
<rect x="162" y="23" width="126" height="34" fill="#3b82f6" fill-opacity=".2" stroke="#3b82f6"/><text x="225" y="44" text-anchor="middle" font-size="12" fill="currentColor">mode (3 bits)</text>
<rect x="288" y="23" width="42" height="34" fill="#16a34a" fill-opacity=".2" stroke="#16a34a"/><text x="309" y="44" text-anchor="middle" font-size="10" fill="currentColor">ready</text>
<text x="170" y="74" text-anchor="middle" font-size="10" fill="currentColor">Illustrative arrangement only; actual layout is implementation-defined.</text>
</svg></div>

#### 3. Drawbacks

- Allocation order, padding and storage-unit layout depend on the implementation.
- The address of an individual bit-field cannot be taken.
- Updating one field may require a read-modify-write of a larger storage unit.
- Volatile bit-fields do not automatically guarantee the access width or atomicity needed by hardware.

#### 4. Safer alternative for hardware registers

```c
#define READY_MASK (1u << 0)
#define MODE_MASK  (7u << 1)

uint32_t value = (5u << 1) | READY_MASK;
```

Use masks and shifts that match the hardware specification. Read-modify-write must still respect register semantics.

**Interview takeaway:** Bit-fields are useful for compact compiler-managed flags, but masks and shifts usually provide more explicit and portable control of hardware register and protocol layouts.

### What is an enum and how big is it? {E}
An enumeration (`enum`) defines a set of named integer constants and an enumerated type. It improves readability by replacing numeric values with meaningful names.

#### 1. Default values

```c
enum State {
    IDLE,
    RUNNING,
    ERROR
};

enum State state = IDLE;
```

By default IDLE is 0, RUNNING is 1 and ERROR is 2.

#### 2. Explicit values

```c
enum Error {
    OK = 0,
    TIMEOUT = 10,
    BUS_ERROR
};
```

BUS_ERROR automatically becomes 11.

#### 3. Size of enum

```c
printf("%zu", sizeof(enum State));
```

The size depends on the implementation, supported values, ABI and compiler options such as GCC's `-fshort-enums`. Four bytes is common, but not guaranteed. C23 also supports enums with explicitly specified underlying types.

#### 4. Use in embedded state machines

```c
enum State state = IDLE;

switch (state) {
case IDLE:
    start_device();
    state = RUNNING;
    break;
case RUNNING:
    process_data();
    break;
case ERROR:
default:
    recover_device();
    break;
}
```

Use named states to make control flow easier to understand. C does not automatically guarantee an enum object contains only the listed enumerator values.

**Interview takeaway:** An enum is useful for states, errors and configuration choices. Do not assume its memory size is four bytes or directly serialize its representation into a fixed-width protocol.

### What is the difference between malloc, calloc, realloc and free? {E}
These four functions from `<stdlib.h>` manage dynamically allocated memory.

#### 1. malloc()

Allocates the requested number of bytes. The initial contents are indeterminate.

```c
int *p = malloc(5 * sizeof *p);
if (p == NULL)
    return;
p[0] = 10;
```

#### 2. calloc()

Allocates space for an array and initializes all allocated bytes to zero.

```c
int *p = calloc(5, sizeof *p);
```

Check for failure before access. For integers, the resulting values are zero; all-bits-zero need not represent a null pointer or floating-point zero on every implementation.

#### 3. realloc()

Changes the size of an existing allocation. It may move the allocation to a different address.

```c
int *tmp = realloc(p, 10 * sizeof *p);

if (tmp != NULL)
    p = tmp;
```

For a nonzero requested size, failure leaves the old allocation valid. Existing contents are preserved up to the smaller of the two sizes. Additional bytes are not initialized.

#### 4. free()

Releases previously allocated memory.

```c
free(p);
p = NULL;
```

Do not dereference a freed pointer or free the same allocation twice.

| Function | Purpose | Initialization |
|---|---|---|
| malloc | Allocate bytes | Indeterminate |
| calloc | Allocate array | Zeroed bytes |
| realloc | Resize allocation | Preserves old portion |
| free | Release allocation | Not applicable |

#### 5. Embedded considerations

Dynamic allocation can fail, fragment the heap and introduce unpredictable latency. Fixed-size memory pools or static allocation may be preferable for hard real-time firmware.

**Interview takeaway:** Check allocation failures, guard size calculations against overflow, use a temporary pointer for realloc, and avoid zero-size realloc for portable behaviour.

### What is the difference between strcpy, strncpy and memcpy? {M}
All three copy data, but they differ in how they determine the length and whether they treat the input as a string.

#### 1. strcpy()

Copies a null-terminated string, including its terminating zero.

```c
char dst[8];
strcpy(dst, "hello");
```

Six bytes are copied. The destination must have enough space.

#### 2. strncpy()

Copies up to n characters and pads the destination with zero bytes if the source string is shorter than n.

```c
char dst[4];
strncpy(dst, "hello", sizeof dst);
```

The buffer contains h, e, l, l and has no null terminator. Do not use it as a C string until it is terminated safely.

```c
char dst[8];
strncpy(dst, src, sizeof dst - 1);
dst[sizeof dst - 1] = '\0';
```

This deliberately truncates long input.

#### 3. memcpy()

Copies exactly n bytes, including any zero bytes inside binary data.

```c
uint8_t src[] = {1, 0, 3};
uint8_t dst[3];

memcpy(dst, src, sizeof src);
```

All three bytes are copied.

| Function | Copy length | Termination |
|---|---|---|
| strcpy | Through first NUL | Copies NUL |
| strncpy | Exactly n destination bytes | Not guaranteed |
| memcpy | Exactly n bytes | No string semantics |

#### 4. What about overlapping memory?

Use memmove instead of memcpy when source and destination overlap.

```c
char s[] = "ABCDE";
memmove(s + 1, s, 4);  // "AABCD"
```

**Interview takeaway:** Use string APIs for properly bounded strings, memcpy for non-overlapping binary data, and memmove for overlapping byte ranges. None of these functions knows the destination capacity automatically.

### What is the difference between an array and a pointer? {M}
An **array** is an object containing consecutive elements of the same type. A **pointer** is a separate object containing a pointer value that can refer to an element.

#### 1. Declaration

```c
int a[5] = {10,20,30,40,50};
int *p = a;
```

Here the array expression a is converted to a pointer to its first element.

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 117" width="100%" role="img" aria-label="Pointer p refers to first element of an array of five integers">
<rect x="8" y="38" width="78" height="34" rx="5" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/>
<text x="47" y="59" font-size="11" text-anchor="middle" fill="currentColor">p = &amp;a[0]</text>
<path d="M86 55 H132 M126 50 L132 55 L126 60" fill="none" stroke="currentColor"/>
<rect x="136" y="38" width="39" height="34" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="155.5" y="59" text-anchor="middle" font-size="12" fill="currentColor">10</text><text x="155.5" y="85" text-anchor="middle" font-size="9" fill="currentColor">a[0]</text><rect x="175" y="38" width="39" height="34" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="194.5" y="59" text-anchor="middle" font-size="12" fill="currentColor">20</text><text x="194.5" y="85" text-anchor="middle" font-size="9" fill="currentColor">a[1]</text><rect x="214" y="38" width="39" height="34" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="233.5" y="59" text-anchor="middle" font-size="12" fill="currentColor">30</text><text x="233.5" y="85" text-anchor="middle" font-size="9" fill="currentColor">a[2]</text><rect x="253" y="38" width="39" height="34" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="272.5" y="59" text-anchor="middle" font-size="12" fill="currentColor">40</text><text x="272.5" y="85" text-anchor="middle" font-size="9" fill="currentColor">a[3]</text><rect x="292" y="38" width="39" height="34" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="311.5" y="59" text-anchor="middle" font-size="12" fill="currentColor">50</text><text x="311.5" y="85" text-anchor="middle" font-size="9" fill="currentColor">a[4]</text>
<text x="47" y="100" text-anchor="middle" font-size="10" fill="currentColor">8 bytes</text><text x="233" y="100" text-anchor="middle" font-size="10" fill="currentColor">20 bytes total</text></svg></div>

Example assumes a typical 64-bit system and four-byte int.

#### 2. sizeof difference

```c
sizeof(a);  // 20 bytes on this system
sizeof(p);  // 8 bytes on this system
```

The array size includes all elements. The pointer size is independent of the array length.

#### 3. Reassignment

```c
p = &a[2];   // Allowed
// a = p;    // Invalid
```

A pointer variable can change its target. An array cannot be assigned as a whole using ordinary assignment.

#### 4. Passing an array to a function

```c
void print(int a[], size_t n)
{
    for (size_t i = 0; i < n; i++)
        printf("%d ", a[i]);
}
```

The array parameter is adjusted to int *. Pass the length separately; sizeof(a) inside this function gives the pointer size.

**Interview takeaway:** An array is not a pointer, although an array expression usually decays to a pointer to its first element. sizeof and unary address-of are important exceptions.

### What is a function pointer and where is it used? {M}
A **function pointer** stores a reference to a function with a compatible signature. It allows a function to be selected and called indirectly at runtime.

#### 1. Declaration and call

```c
int add(int a, int b)
{
    return a + b;
}

int (*operation)(int, int) = add;
int result = operation(10, 20);
```

**Result:** 30

The parentheses around *operation are essential. Without them, the declaration would describe a function returning a pointer instead.

#### 2. Callback example

```c
typedef void (*callback_t)(int);

void notify(callback_t cb, int value)
{
    if (cb != NULL)
        cb(value);
}

void on_receive(int data)
{
    printf("%d", data);
}

// notify(on_receive, 42);
```

The caller supplies the function to execute when an event occurs.

#### 3. Use in Linux device drivers

```c
static const struct file_operations my_fops = {
    .owner = THIS_MODULE,
    .read  = my_read,
    .write = my_write,
};
```

The VFS invokes the registered driver callbacks for file operations. Here my_read and my_write must have the signatures required by the kernel interface.

<div style="max-width:580px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 180" width="100%" role="img" aria-label="Linux VFS dispatches a read through a driver function pointer" font-family="system-ui,sans-serif"><rect x="25" y="5" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Userspace</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">read(fd, buffer, length)</text><path d="M170 48 v17 m-4-5 4 5 4-5" fill="none" stroke="currentColor"/><rect x="25" y="65" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Linux VFS</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">Select registered file operations</text><path d="M170 108 v17 m-4-5 4 5 4-5" fill="none" stroke="currentColor"/><rect x="25" y="125" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Driver callback</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">my_read(...) handles the request</text></svg></div>

#### 4. Other uses

Function pointers are common in HAL callbacks, state-machine dispatch tables and interrupt vector implementations.

**Interview takeaway:** Function pointers implement callbacks and runtime dispatch without hardcoding the callee. Calling through an incompatible function pointer type is undefined behaviour.

### What is the difference between call by value and call by reference? {E}
C supports **pass by value only**. A function can modify a caller's object by receiving a copy of its pointer, which is commonly described as call by reference.

#### 1. Passing a value

```c
void change(int x)
{
    x = 100;
}

int a = 10;
change(a);
```

After the call, a remains 10 because x is a separate copy.

#### 2. Passing an address

```c
void change(int *p)
{
    *p = 100;
}

int a = 10;
change(&a);
```

After the call, a becomes 100 because p points to a.

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 170" width="100%" role="img" aria-label="Passing a copy versus modifying the original object through a copied pointer">
<text x="10" y="16" font-size="12" font-weight="600" fill="currentColor">Pass by value</text><rect x="10" y="26" width="108" height="32" rx="4" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="64" y="46" text-anchor="middle" font-size="12" fill="currentColor">a = 10</text><path d="M118 42 H222 m-5-4 5 4-5 4" stroke="currentColor" fill="none"/><text x="170" y="35" text-anchor="middle" font-size="10" fill="currentColor">copy</text><rect x="222" y="26" width="108" height="32" rx="4" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="276" y="46" text-anchor="middle" font-size="12" fill="currentColor">x = 100</text>
<text x="10" y="91" font-size="12" font-weight="600" fill="currentColor">Pass a pointer value</text><rect x="10" y="101" width="108" height="32" rx="4" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="64" y="121" text-anchor="middle" font-size="12" fill="currentColor">a = 100</text><rect x="222" y="101" width="108" height="32" rx="4" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="276" y="121" text-anchor="middle" font-size="12" fill="currentColor">p = &amp;a</text><path d="M222 117 H118 m5-4 -5 4 5 4" fill="none" stroke="currentColor"/><text x="170" y="110" text-anchor="middle" font-size="10" fill="currentColor">writes via *p</text>
<text x="170" y="153" text-anchor="middle" font-size="10" fill="currentColor">The pointer is copied, but the pointed-to object is shared.</text></svg></div>

#### 3. Modifying the caller's pointer

```c
void assign(int **p, int *target)
{
    *p = target;
}

int a = 10;
int *ptr = NULL;
assign(&ptr, &a);
```

Now ptr points to a. A double pointer is needed here because the object to modify is itself a pointer.

**Interview takeaway:** All C arguments are passed by value. Passing a pointer permits indirect modification of the caller's object; use const-qualified pointees when modification is not intended.

### What is recursion and why is it avoided in embedded code? {E}
Recursion occurs when a function calls itself directly or indirectly. A recursive algorithm must have a terminating base case and make progress toward it.

#### 1. Example

```c
unsigned int fact(unsigned int n)
{
    if (n <= 1)
        return 1;
    return n * fact(n - 1);
}
```

For fact(4), the result is 24.

```text
fact(4)
  4 * fact(3)
      3 * fact(2)
          2 * fact(1)
              returns 1
          returns 2
      returns 6
  returns 24
```

#### 2. Stack usage

Each active function call may require its own stack frame containing saved registers, local variables and return information. Deep recursion can exhaust a small microcontroller or RTOS task stack.

#### 3. Iterative alternative

```c
unsigned int fact(unsigned int n)
{
    unsigned int result = 1;

    while (n > 1)
        result *= n--;

    return result;
}
```

The iterative version avoids growing the call depth. Both versions need an input bound to avoid unwanted arithmetic overflow.

#### 4. Why embedded projects often restrict recursion

Limited stack memory, worst-case execution-time analysis, and safety requirements make unbounded recursion particularly undesirable. Some compilers optimize certain tail-recursive functions, but the C language does not guarantee this optimization.

**Interview takeaway:** Recursion is not inherently incorrect in firmware, but its maximum depth and timing must be bounded. Prefer iteration when it simplifies resource analysis.

### What are the stages of compilation in C? {E}
A typical C toolchain converts source files into an executable or firmware image in four stages: **preprocessing, compilation, assembly and linking**.

<div style="max-width:580px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="100%" role="img" aria-label="C compilation stages from source to ELF executable" font-family="system-ui,sans-serif"><rect x="25" y="5" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Source code (.c)</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">C statements and preprocessor directives</text><path d="M170 48 v17 m-4-5 4 5 4-5" fill="none" stroke="currentColor"/><rect x="25" y="65" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Preprocessor (.i)</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">Expands macros and includes headers</text><path d="M170 108 v17 m-4-5 4 5 4-5" fill="none" stroke="currentColor"/><rect x="25" y="125" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Compiler (.s)</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">Checks C and generates assembly</text><path d="M170 168 v17 m-4-5 4 5 4-5" fill="none" stroke="currentColor"/><rect x="25" y="185" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Assembler (.o)</text><text x="170" y="217" text-anchor="middle" font-size="10" fill="currentColor">Produces machine code and relocation information</text><path d="M170 228 v17 m-4-5 4 5 4-5" fill="none" stroke="currentColor"/><rect x="25" y="245" width="290" height="43" rx="6" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="262" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Linker (.elf)</text><text x="170" y="277" text-anchor="middle" font-size="10" fill="currentColor">Resolves symbols and places sections</text></svg></div>

#### 1. Preprocessing

```sh
gcc -E main.c -o main.i
```

Processes #include, #define and conditional directives.

#### 2. Compilation

```sh
gcc -S main.i -o main.s
```

Parses and checks C code, optimizes it and generates target assembly.

#### 3. Assembly

```sh
gcc -c main.s -o main.o
```

Converts assembly to an object file containing machine instructions, sections, symbols and relocation records.

#### 4. Linking

```sh
gcc main.o -o main
```

Combines object files and libraries, resolves external references and produces an executable.

#### 5. Embedded firmware example

For an appropriate ARM bare-metal target, a typical build uses arm-none-eabi-gcc, a linker script, startup objects and target-specific flags. An ELF image can subsequently be converted into a raw binary:

```sh
arm-none-eabi-objcopy -O binary firmware.elf firmware.bin
```

The linker script determines addresses for sections such as .text, .data and .bss. Startup code prepares RAM before calling main.

**Interview takeaway:** The preprocessor expands source, compiler generates assembly, assembler generates objects and linker resolves symbols. Actual toolchains may combine stages or use link-time optimization.

### What is the difference between a .bss and a .data section? {E}
Both sections typically store writable objects with static storage duration. The **.data** section contains initialized values, while **.bss** represents objects that must start at zero.

#### 1. Example

```c
int global_count = 10; // Usually .data
int global_flag;       // Usually .bss
static int state = 0;  // Usually .bss
```

These objects exist throughout program execution. Automatic local variables normally use registers or stack instead.

#### 2. How startup works on a microcontroller

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 154" width="100%" role="img" aria-label="Startup copies initial data from flash to RAM and zeroes BSS">
<text x="68" y="18" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">Flash</text><text x="268" y="18" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">RAM</text>
<rect x="10" y="30" width="116" height="42" rx="5" fill="#3b82f6" fill-opacity=".15" stroke="#3b82f6"/><text x="68" y="55" font-size="11" fill="currentColor" text-anchor="middle">Initial count = 10</text>
<rect x="206" y="30" width="124" height="42" rx="5" fill="#16a34a" fill-opacity=".15" stroke="#16a34a"/><text x="268" y="55" font-size="11" fill="currentColor" text-anchor="middle">.data: count = 10</text>
<path d="M126 51 H206 m-6 -5 l6 5 -6 5" stroke="currentColor" fill="none"/><text x="166" y="43" font-size="10" fill="currentColor" text-anchor="middle">Copy</text>
<rect x="10" y="92" width="116" height="42" rx="5" stroke="currentColor" stroke-opacity=".4" fill="none"/><text x="68" y="117" font-size="11" fill="currentColor" text-anchor="middle">Startup code</text>
<rect x="206" y="92" width="124" height="42" rx="5" fill="#eab308" fill-opacity=".15" stroke="#ca8a04"/><text x="268" y="117" font-size="11" fill="currentColor" text-anchor="middle">.bss: flag = 0</text>
<path d="M126 113 H206 m-6 -5 l6 5 -6 5" stroke="currentColor" fill="none"/><text x="166" y="105" font-size="10" fill="currentColor" text-anchor="middle">Clear</text>
</svg></div>

1. Startup code copies the initial .data image from flash into RAM.
2. It clears the .bss region in RAM.
3. It calls the C runtime and main according to the platform startup sequence.

On Linux, the executable loader establishes mappings and zero-initialized storage instead.

#### 3. Difference

| Feature | .data | .bss |
|---|---|---|
| Initial values | Typically nonzero | Zero |
| Runtime storage | RAM | RAM |
| Initial image | Stores initial bytes | Normally needs only size information |
| MCU startup | Copy from load address | Clear to zero |

#### 4. Inspect the executable

```sh
size firmware.elf
readelf -S firmware.elf
```

These commands help inspect section sizes and placement.

**Interview takeaway:** .bss saves initial image space because it does not normally store every zero byte. Both sections consume RAM at runtime; exact placement depends on the linker script and toolchain.

### What is a dangling pointer, a wild pointer and a NULL pointer? {E}
These terms describe three different pointer states. Dereferencing any of them is invalid unless the pointer has been set to refer to a valid object.

#### 1. Wild pointer

An uninitialized automatic pointer is commonly called a wild pointer.

```c
int *p;
// *p = 10;   // Undefined behaviour
```

Initialize it before use:

```c
int a = 10;
int *p = &a;
```

#### 2. Dangling pointer

A dangling pointer refers to storage whose object's lifetime has ended.

```c
int *p = malloc(sizeof *p);
if (p != NULL) {
    *p = 10;
    free(p);
    // *p = 20;  // Use-after-free
    p = NULL;
}
```

Returning the address of an automatic local variable also creates a lifetime problem.

#### 3. NULL pointer

A null pointer intentionally refers to no object or function.

```c
int *p = NULL;

if (p != NULL)
    printf("%d", *p);
```

Checking for NULL is useful, but it does not establish that a non-null pointer is valid.

<div style="max-width:680px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 185" width="100%" role="img" aria-label="Wild pointer is uninitialized; dangling pointer refers to expired storage; null pointer refers to no object">
<text x="10" y="18" font-size="11" font-weight="600" fill="currentColor">Wild pointer</text><rect x="10" y="25" width="100" height="30" rx="4" fill="#dc2626" fill-opacity=".1" stroke="#dc2626"/><text x="60" y="44" text-anchor="middle" font-size="12" fill="currentColor">p = ?</text><path d="M110 40 H218 m-5-4 5 4-5 4" stroke="#dc2626" stroke-dasharray="4 3" fill="none"/><rect x="218" y="25" width="112" height="30" rx="4" fill="#dc2626" fill-opacity=".1" stroke="#dc2626"/><text x="274" y="44" text-anchor="middle" font-size="11" fill="currentColor">Unknown target</text><text x="10" y="76" font-size="11" font-weight="600" fill="currentColor">Dangling pointer</text><rect x="10" y="83" width="100" height="30" rx="4" fill="#dc2626" fill-opacity=".1" stroke="#dc2626"/><text x="60" y="102" text-anchor="middle" font-size="12" fill="currentColor">p</text><path d="M110 98 H218 m-5-4 5 4-5 4" stroke="#dc2626" stroke-dasharray="4 3" fill="none"/><rect x="218" y="83" width="112" height="30" rx="4" fill="#dc2626" fill-opacity=".1" stroke="#dc2626"/><text x="274" y="102" text-anchor="middle" font-size="11" fill="currentColor">Expired object</text><text x="10" y="134" font-size="11" font-weight="600" fill="currentColor">NULL pointer</text><rect x="10" y="141" width="100" height="30" rx="4" fill="#64748b" fill-opacity=".1" stroke="#64748b"/><text x="60" y="160" text-anchor="middle" font-size="12" fill="currentColor">p = NULL</text><path d="M110 156 H218 m-5-4 5 4-5 4" stroke="#64748b" stroke-dasharray="4 3" fill="none"/><rect x="218" y="141" width="112" height="30" rx="4" fill="#64748b" fill-opacity=".1" stroke="#64748b"/><text x="274" y="160" text-anchor="middle" font-size="11" fill="currentColor">No object</text>
</svg></div>

| Pointer | Meaning |
|---|---|
| Wild | Uninitialized pointer |
| Dangling | Object lifetime has ended |
| NULL | Intentionally points to no object |

**Interview takeaway:** Initialize pointers, respect object lifetime and manage allocation ownership. Setting one pointer to NULL after free does not repair other aliases to the freed object.

### What is the volatile keyword? {E}
The `volatile` qualifier tells the compiler that accesses through a volatile-qualified lvalue have observable significance. It must perform the required accesses according to the implementation's volatile semantics rather than assuming that the value cannot change externally.

#### 1. Memory-mapped register example

```c
#include <stdint.h>

#define STATUS (*(volatile uint32_t *)0x40000000U)
#define READY  (1U << 0)

while ((STATUS & READY) == 0) {
    // Wait for hardware.
}
```

Assuming this is a valid status-register address and access width for the target, every evaluation of STATUS requires a volatile read. Hardware can change the value independently of the running code.

Without volatile, the compiler may reuse an earlier read or transform the polling loop in a way that does not observe external changes.

#### 2. Interrupt-shared flag

```c
static volatile unsigned int done;

void Timer_IRQHandler(void)
{
    // Acknowledge the timer according to its specification.
    done = 1;
}

void wait_for_timer(void)
{
    while (done == 0) {
    }
}
```

This is a simple bare-metal example for a target supporting indivisible accesses to this flag and the required interrupt semantics. More complex sharing needs synchronization. Real polling code should usually have a timeout.

#### 3. What volatile does not guarantee

| Property | Guaranteed by volatile? |
|---|---|
| Required volatile accesses | Yes, under implementation rules |
| Atomic read-modify-write | No |
| Thread synchronization | No |
| CPU memory barriers | No |
| DMA cache coherency | No |

For example, `volatile int count; count++;` is not guaranteed atomic.

#### 4. Linux drivers

Use kernel MMIO accessors such as readl and writel for mapped registers, and use kernel synchronization APIs for shared memory instead of relying on volatile.

**Interview takeaway:** Volatile is primarily about compiler-visible accesses, not concurrency. Use the correct platform MMIO, atomic, barrier or DMA API for the actual requirement.

### Can a variable be both const and volatile? What is the difference between them? {M}
Yes. The `const` and `volatile` qualifiers serve different purposes and can be combined.

- **const:** Prevents modification through the qualified lvalue.
- **volatile:** Preserves required accesses when an object can be affected by external events.

#### 1. Read-only hardware register

```c
#include <stdint.h>

const volatile uint32_t *status =
    (const volatile uint32_t *)0x40000000U;

uint32_t value = *status;  // Allowed
// *status = 10;           // Invalid
```

Assuming the address is valid on the target, hardware can update the register, but the application cannot write through status. Every evaluation of *status requires the appropriate volatile access.

<div style="max-width:600px;margin:16px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 150" width="100%" role="img" aria-label="Hardware updates a status register, software can read but not write through a const volatile pointer">
<rect x="5" y="8" width="105" height="33" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="57.5" y="29" font-size="11" text-anchor="middle" fill="currentColor">Hardware</text>
<rect x="220" y="8" width="115" height="33" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="277.5" y="29" font-size="11" text-anchor="middle" fill="currentColor">Status register</text>
<path d="M110 24 H220 m-5-4 5 4-5 4" stroke="#16a34a" fill="none"/><text x="165" y="17" font-size="10" text-anchor="middle" fill="currentColor">Updates</text>
<rect x="5" y="104" width="105" height="33" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="57.5" y="125" font-size="11" text-anchor="middle" fill="currentColor">Software / CPU</text>
<path d="M277 41 V68 H57 V104 m-4-5 4 5 4-5" stroke="#16a34a" fill="none"/><text x="167" y="62" font-size="10" text-anchor="middle" fill="currentColor">Read allowed</text>
<path d="M110 120 H277 V85" stroke="#dc2626" stroke-dasharray="4 3" fill="none"/><path d="M270 78 l14 14 m0-14 l-14 14" stroke="#dc2626" stroke-width="2"/><text x="188" y="114" font-size="10" text-anchor="middle" fill="#dc2626">Write forbidden via pointer</text>
</svg></div>

#### 2. Fixed register address

```c
const volatile uint32_t *const status =
    (const volatile uint32_t *)0x40000000U;
```

The additional const after the asterisk prevents changing the pointer itself.

#### 3. Comparison

| Declaration | Software write through lvalue | Required volatile reads |
|---|---|---|
| int x | Allowed | No |
| const int x | Not allowed | No |
| volatile int x | Allowed | Yes |
| const volatile int x | Not allowed | Yes |

**Interview takeaway:** Const means read-only through a particular qualified access, not necessarily that the underlying value can never change. Const volatile is commonly used for read-only MMIO status registers.

### What does the restrict keyword mean? {H}
The C99 `restrict` qualifier expresses an **aliasing contract** for pointer-based accesses. It allows the compiler to optimize memory operations when accesses to modified objects follow the required restricted pointer association.

#### 1. Why aliasing matters

```c
void update(int *a, int *b)
{
    *a = 10;
    *b = 20;
    printf("%d", *a);
}
```

If a and b point to the same int, the output is 20. Otherwise, it is 10. The compiler must account for this possible overlap.

#### 2. Using restrict

```c
void update(int *restrict a, int *restrict b)
{
    *a = 10;
    *b = 20;
    printf("%d", *a);
}
```

For this function, the accessed objects must be distinct. With valid calls, the compiler can avoid reloading *a because the write through b cannot change it.

```c
int x, y;
update(&x, &y);  // Valid
// update(&x, &x); // Undefined behaviour
```

#### 3. Practical buffer example

```c
void add_buffers(int *restrict out,
                 const int *a,
                 const int *b,
                 size_t n)
{
    for (size_t i = 0; i < n; i++)
        out[i] = a[i] + b[i];
}
```

The output region must not overlap either input region accessed by the function. The two read-only inputs may overlap each other. Assuming valid buffers and representable sums, the compiler may vectorize or reorder operations more easily.

#### 4. Comparison with other qualifiers

| Qualifier | Main purpose |
|---|---|
| const | Restricts modification through an lvalue |
| volatile | Preserves required observable accesses |
| restrict | Promises restricted aliasing for relevant accesses |

**Interview takeaway:** Restrict is a promise, not a runtime check. Violating its contract causes undefined behaviour. It does not mean every pointer in a program must have a different address; the rules concern accesses to objects, particularly objects modified during the relevant block execution.

### What is the difference between exit() and return from main? {E}
In hosted C, returning from the initial invocation of main is equivalent to calling `exit()` with the returned status. Both perform normal program termination.

#### 1. Returning from main

```c
int main(void)
{
    return 0;
}
```

Returning zero reports successful termination to the host environment.

#### 2. Calling exit()

```c
#include <stdlib.h>

void check(int valid)
{
    if (!valid)
        exit(EXIT_FAILURE);
}

int main(void)
{
    check(0);
    return EXIT_SUCCESS;
}
```

Exit terminates the program immediately from check; execution does not return to main.

#### 3. Cleanup during normal termination

```c
#include <stdio.h>
#include <stdlib.h>

void cleanup(void)
{
    puts("Cleaning up");
}

int main(void)
{
    atexit(cleanup);
    return 0;
}
```

The registered cleanup function runs during normal termination. The C library also flushes and closes streams as specified. Calling exit(0) instead of returning would produce the same normal cleanup.

#### 4. Comparison

| Feature | return from main | exit() |
|---|---|---|
| Normal termination | Yes | Yes |
| atexit handlers | Called | Called |
| Standard I/O cleanup | Yes | Yes |
| Can terminate from a helper function | No | Yes |

An ordinary return from a helper function only transfers control back to its caller. Functions such as abort and _Exit have different termination and cleanup semantics.

**Interview takeaway:** Use return from main for ordinary completion and exit when termination is needed from another function. On bare-metal firmware, the effect of returning from main or calling exit is implementation-specific; there may be no operating system to return to.

### How do variadic functions work? {M}
A variadic function accepts a variable number of arguments. In C it uses an ellipsis (`...`) in its declaration and the macros defined in `<stdarg.h>` to access additional arguments.

#### 1. Example

```c
#include <stdio.h>
#include <stdarg.h>

int sum(int n, ...)
{
    va_list args;
    va_start(args, n);

    int total = 0;

    for (int i = 0; i < n; i++)
        total += va_arg(args, int);

    va_end(args);
    return total;
}

int main(void)
{
    printf("%d", sum(3, 10, 20, 30));
    return 0;
}
```

**Output:** 60

The caller provides n as the argument count. This example assumes the arguments really are int values and the sum is representable.

#### 2. How the macros work

| Macro or type | Purpose |
|---|---|
| va_list | Holds argument traversal state |
| va_start | Initializes traversal (traditional form uses the last named parameter) |
| va_arg | Retrieves the next argument using its promoted type |
| va_copy | Creates an independent traversal state |
| va_end | Cleans up the initialized state |

Call va_end for each state initialized by va_start or va_copy.

#### 3. Default argument promotions

A float passed through the ellipsis is promoted to double. Narrow integer arguments undergo integer promotion. Therefore, retrieve a float argument with va_arg(args, double), not va_arg(args, float).

The callee does not automatically know the number or types of the additional arguments. It needs a convention such as a count, format string or sentinel.

#### 4. Embedded logging example

```c
void log_msg(const char *fmt, ...)
{
    va_list args;
    va_start(args, fmt);
    vprintf(fmt, args);
    va_end(args);
}
```

Example call: `log_msg("UART error: %d", error_code);`

On embedded systems, the logging backend may write to UART or a trace buffer instead of standard output.

**Interview takeaway:** Variadic arguments follow the target ABI, so they are not necessarily all stored on the stack. Use stdarg.h rather than manually walking memory. Reading a nonexistent argument or using an incompatible va_arg type can cause undefined behaviour.

### What is conditional compilation, and how is it used in embedded projects? {E}
Conditional compilation allows the preprocessor to include or exclude source code based on compile-time conditions. It is commonly used to support different boards, processors, debug configurations and firmware features.

#### 1. Common directives

| Directive | Purpose |
|---|---|
| #if | Tests a preprocessor integer expression |
| #ifdef | Tests whether a macro is defined |
| #ifndef | Tests whether a macro is not defined |
| #elif | Tests another condition |
| #else | Selects the alternative |
| #endif | Ends the conditional block |

#### 2. Board-specific configuration

```c
#if defined(BOARD_A)
    #define LED_PIN 3
#elif defined(BOARD_B)
    #define LED_PIN 7
#else
    #error "Unsupported board"
#endif
```

Select the board through the build command:

```sh
arm-none-eabi-gcc -DBOARD_A -c gpio.c -o gpio.o
```

Only the selected configuration is passed to the compiler.

#### 3. Enable or disable debug logging

```c
#ifdef DEBUG
    #define LOG(...) printf(__VA_ARGS__)
#else
    #define LOG(...) ((void)0)
#endif

LOG("State: %d\n", state);
```

When DEBUG is not defined, the logging call is removed during preprocessing. Avoid passing arguments whose side effects are required by the program.

#### 4. Conditional compilation vs runtime if

| Conditional compilation | Runtime if |
|---|---|
| Selects tokens before compilation | Selects behaviour during execution |
| Can exclude unavailable target headers and functions | Both branches normally need valid C |
| No runtime condition for excluded source | Condition may require runtime evaluation |

A defined macro with value zero still satisfies #ifdef. Use #if FEATURE when you intend to test its numeric value.

**Interview takeaway:** Conditional compilation is essential for portable BSPs and firmware variants. Test each supported build configuration; code excluded in one build may contain errors that only appear in another.

### What is _Static_assert and why is it useful? {M}
`_Static_assert` is a C11 language feature that verifies an integer constant expression at compile time. If the expression is false, the compiler must issue a diagnostic.

#### 1. Syntax

```c
_Static_assert(condition, "error message");
```

Example:

```c
#include <limits.h>

_Static_assert(CHAR_BIT == 8, "Expected 8-bit bytes");
_Static_assert(sizeof(int) == 4, "Expected 4-byte int");
```

These checks detect unsupported platform assumptions at build time.

#### 2. Embedded hardware register layout

```c
#include <stdint.h>
#include <stddef.h>

struct Registers {
    volatile uint32_t control;
    volatile uint32_t status;
    volatile uint32_t data;
};

_Static_assert(offsetof(struct Registers, status) == 4,
               "Unexpected STATUS offset");
_Static_assert(offsetof(struct Registers, data) == 8,
               "Unexpected DATA offset");
```

The expected offsets must come from the actual hardware manual. The assertions catch unexpected compiler layout differences.

#### 3. Configuration checks

```c
#define BUFFER_SIZE 256U

_Static_assert(BUFFER_SIZE != 0 &&
               (BUFFER_SIZE & (BUFFER_SIZE - 1)) == 0,
               "Buffer size must be a power of two");
```

Useful for ring buffers that use a power-of-two mask for index wrapping.

#### 4. Difference between static assertion and runtime assert

| _Static_assert | assert() |
|---|---|
| Checked at compile time | Checked during execution when enabled |
| Requires constant expression | Can check runtime values |
| No runtime check or overhead | May terminate on failure |
| Not disabled by NDEBUG | Can be disabled by NDEBUG |

C11 provides static_assert through assert.h as a macro; C23 adds static_assert as a keyword.

**Interview takeaway:** Use static assertions to catch incorrect sizes, offsets, alignment and build-time configurations before firmware runs. They complement rather than replace runtime validation.


### Where are different C variables stored? {E}
On a typical bare-metal STM32, code executes from Flash and writable variables live in RAM or CPU registers. The key distinction in this example is that `p` and the memory it points to have separate lifetimes.

```c
#include <stdlib.h>

int a = 10;
int b;
static int c = 20;
const int d = 30;

int main(void)
{
    int e = 40;
    static int f;

    int *p = malloc(100);

    return 0;
}
```

#### 1. Memory allocation

| Variable | Section or location | Memory | Reason |
|---|---|---|---|
| `a` | `.data` | RAM | Initialized global variable |
| `b` | `.bss` | RAM | Global variable with no explicit initializer |
| `c` | `.data` | RAM | Initialized file-scope static variable |
| `d` | `.rodata` | Flash | Read-only global variable |
| `e` | Stack or register | RAM or CPU | Automatic local variable |
| `f` | `.bss` | RAM | Static local variable initialized to zero |
| `p` | Stack or register | RAM or CPU | Local pointer variable |
| `malloc(100)` allocation | Heap | RAM | 100 bytes if allocation succeeds |
| `main()` instructions | `.text` | Flash | Executable instructions |

#### 2. Memory layout

<div style="max-width:680px;margin:1em auto">
<svg viewBox="0 0 600 332" role="img" aria-label="Startup copies the initial values of a and c from Flash into RAM and clears b and f in RAM. The heap and stack grow towards each other in this example." xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="19" text-anchor="middle">
<rect x="20" y="14" width="248" height="44" rx="6" fill="#183552"/><text x="144" y="43" fill="white">Flash</text>
<rect x="332" y="14" width="248" height="44" rx="6" fill="#183552"/><text x="456" y="43" fill="white">RAM</text>
<rect x="20" y="66" width="248" height="44" rx="6" fill="#dceaff"/><text x="144" y="95" fill="#16334a">.text · main()</text>
<rect x="332" y="66" width="248" height="44" rx="6" fill="#cef4e9"/><text x="456" y="95" fill="#16334a">Stack ↓ · e, p if in RAM</text>
<rect x="20" y="118" width="248" height="44" rx="6" fill="#dceaff"/><text x="144" y="147" fill="#16334a">.rodata · d = 30</text>
<rect x="332" y="118" width="248" height="44" rx="6" fill="#eef1f5"/><text x="456" y="147" fill="#16334a">Free space</text>
<rect x="332" y="170" width="248" height="44" rx="6" fill="#cef4e9"/><text x="456" y="199" fill="#16334a">Heap ↑ · 100 bytes</text>
<rect x="20" y="222" width="248" height="44" rx="6" fill="#dceaff"/><text x="144" y="251" fill="#16334a">.data image · 10, 20</text>
<rect x="332" y="222" width="248" height="44" rx="6" fill="#cef4e9"/><text x="456" y="251" fill="#16334a">.data · a = 10, c = 20</text>
<rect x="332" y="274" width="248" height="44" rx="6" fill="#cef4e9"/><text x="456" y="303" fill="#16334a">.bss · b = 0, f = 0</text>
<path d="M272 244H324M314 235L324 244L314 253" fill="none" stroke="#368aca" stroke-width="4"/>
</svg>
</div>

The arrow shows the startup copy. Flash holds the initial values of `a` and `c`, while the running program reads and writes their RAM copies.

#### 3. What happens during startup?

Before calling `main()`, the reset handler typically performs two operations. These examples use word-aligned sections and linker symbols declared as `uint32_t` objects.

**Copy .data from Flash to RAM**

```c
uint32_t *src = &_sidata;
uint32_t *dst = &_sdata;

while (dst < &_edata)
{
    *dst++ = *src++;
}
```

This initializes `a = 10` and `c = 20`. The linker script defines `_sidata` as the Flash source and `_sdata` and `_edata` as the RAM boundaries.

**Clear .bss to zero**

```c
dst = &_sbss;

while (dst < &_ebss)
{
    *dst++ = 0;
}
```

This initializes `b = 0` and `f = 0`. The linker provides the boundaries `_sbss` and `_ebss`, so the firmware does not need to store a copy of all those zeros in Flash.

#### 4. Important interview questions

**Why is f stored in .bss even though it is a local variable?**

Block scope controls where the name `f` is visible. The `static` keyword gives it static storage duration, so it exists throughout program execution and retains its value across calls. Its implicit zero initialization makes it a typical candidate for `.bss`.

**Where is the pointer p stored?**

```c
int *p = malloc(100);
```

The pointer itself typically lives on the stack or in a CPU register. On success it holds the address of 100 bytes on the heap. On failure it holds `NULL`. Leaving the block ends the lifetime of the local pointer. In running firmware, use `free(p)` when you finish with the allocation.

**Where is an explicitly zero-initialized variable stored?**

```c
/* File scope */
int x = 0;
static int y = 0;
```

Both typically go into `.bss` to save Flash space.

**Does const always mean Flash?**

No. Placement depends on the compiler, linker script and target architecture. For example, a local `const` variable can live in a register.

**Interview takeaway:** The C standard does not mandate specific sections. The compiler may eliminate unused variables and even the unused `malloc()` call. Check the linker map for section placement and the disassembly for register and stack use.
