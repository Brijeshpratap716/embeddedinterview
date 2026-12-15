---
slug: aerospace-defence
title: Aerospace & Defence
icon: ✈️
level: Beginner to Advanced
order: 26
desc: Aerospace and defence embedded software interview questions covering DO-178C, design assurance levels, safety-critical avionics, software verification and certification.
---
Prepare for aerospace and defence embedded software interviews with questions and detailed answers on safety-critical software development, avionics standards, verification and certification.

### What is DO-178C? Explain the different Design Assurance Levels (DAL A to DAL E) and their significance in aerospace software development. {M}

## What is DO-178C?

**DO-178C (Software Considerations in Airborne Systems and Equipment Certification)** is an aerospace software development assurance standard published by RTCA and EUROCAE (as ED-12C).

It provides guidelines for developing, verifying and documenting airborne software to demonstrate that it satisfies its intended requirements with a level of assurance appropriate to its safety criticality.

It is recognized by aviation certification authorities such as the FAA and EASA.

DO-178C covers the following software life cycle processes:

- Software planning
- Requirements analysis
- Software design and development
- Software verification and testing
- Configuration management
- Software quality assurance
- Certification liaison
- Requirements traceability

## Design Assurance Levels (DAL)

DO-178C defines five software levels, commonly referred to as DAL A to DAL E, based on the severity of the potential aircraft-level consequences of a software failure.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 250" width="100%" style="max-width:480px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Software assurance levels from A, catastrophic, to E, no safety effect">
<g font-size="12" fill="currentColor">
<text x="5" y="20" font-weight="600">DAL A — Catastrophic</text><rect x="5" y="27" width="330" height="11" rx="4" fill="#c53939"/><text x="5" y="50" font-size="10">Highest safety criticality</text>
<text x="5" y="70" font-weight="600">DAL B — Hazardous</text><rect x="5" y="77" width="264" height="11" rx="4" fill="#e47c32"/><text x="5" y="100" font-size="10">Severe safety impact</text>
<text x="5" y="120" font-weight="600">DAL C — Major</text><rect x="5" y="127" width="198" height="11" rx="4" fill="#d5ad29"/><text x="5" y="150" font-size="10">Significant safety impact</text>
<text x="5" y="170" font-weight="600">DAL D — Minor</text><rect x="5" y="177" width="132" height="11" rx="4" fill="#75a85a"/><text x="5" y="200" font-size="10">Limited safety impact</text>
<text x="5" y="220" font-weight="600">DAL E — No Safety Effect</text><rect x="5" y="227" width="66" height="11" rx="4" fill="#38976a"/>
</g></svg>

| Level | Failure impact | Potential example | Objectives |
|---|---|---|---:|
| **DAL A** | Catastrophic – loss of aircraft or multiple fatalities | Primary flight control system | 71 |
| **DAL B** | Hazardous – serious injuries or severe reduction in safety margins | Critical cockpit warning system | 69 |
| **DAL C** | Major – significant increase in pilot workload or reduced safety margins | Certain navigation functions | 62 |
| **DAL D** | Minor – slight increase in pilot workload or inconvenience | Non-critical display functions | 26 |
| **DAL E** | No impact on aircraft safety | In-flight entertainment system | 0 |

The examples are illustrative. The actual DAL is determined through the system safety assessment and aircraft architecture.

## Verification requirements for each DAL

| Verification requirement | A | B | C | D | E |
|---|:---:|:---:|:---:|:---:|:---:|
| Requirements-based testing | ✓ | ✓ | ✓ | ✓ | — |
| Statement coverage | ✓ | ✓ | ✓ | — | — |
| Decision coverage | ✓ | ✓ | — | — | — |
| MC/DC coverage | ✓ | — | — | — | — |
| Configuration management | ✓ | ✓ | ✓ | ✓ | — |
| Software quality assurance | ✓ | ✓ | ✓ | ✓ | — |

#### What is MC/DC?

**Modified Condition/Decision Coverage (MC/DC)** is a structural code coverage criterion that demonstrates that each individual condition can independently affect the outcome of a decision.

For example:

```c
if (altitude_low && speed_low)
{
    activate_warning();
}
```

| Test case | altitude_low | speed_low | Decision |
|---|---|---|---|
| 1 | True | True | True |
| 2 | False | True | False |
| 3 | True | False | False |

These three test cases demonstrate that each condition independently affects the decision.

## Requirements traceability in DO-178C

For higher-criticality software, traceability must be maintained throughout the development and verification lifecycle.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 310" width="100%" style="max-width:460px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Bidirectional traceability from system requirements through software requirements, code and verification evidence">
<g fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8">
<rect x="25" y="5" width="290" height="35" rx="7"/><rect x="25" y="58" width="290" height="35" rx="7"/><rect x="25" y="111" width="290" height="35" rx="7"/><rect x="25" y="164" width="290" height="35" rx="7"/><rect x="25" y="217" width="290" height="35" rx="7"/><rect x="25" y="270" width="290" height="35" rx="7"/>
</g><g font-size="12" font-weight="600" text-anchor="middle" fill="currentColor"><text x="170" y="27">System Requirements</text><text x="170" y="80">High-Level Requirements (HLR)</text><text x="170" y="133">Low-Level Requirements (LLR)</text><text x="170" y="186">Source Code</text><text x="170" y="239">Test Cases and Procedures</text><text x="170" y="292">Test Results and Coverage Analysis</text></g>
<g stroke="currentColor" opacity=".6" fill="none"><path d="M170 43 V55 m-4 -8 l4 -4 l4 4 M166 51 l4 4 l4 -4"/><path d="M170 96 V108 m-4 -8 l4 -4 l4 4 M166 104 l4 4 l4 -4"/><path d="M170 149 V161 m-4 -8 l4 -4 l4 4 M166 157 l4 4 l4 -4"/><path d="M170 202 V214 m-4 -8 l4 -4 l4 4 M166 210 l4 4 l4 -4"/><path d="M170 255 V267 m-4 -8 l4 -4 l4 4 M166 263 l4 4 l4 -4"/></g></svg>

Bidirectional traceability helps ensure that all applicable requirements are implemented and verified, and that unintended functionality is identified. Test cases trace to applicable requirements, rather than being derived solely from source code.

## Significance in aerospace software development

- **Safety:** Reduces the risk of systematic software errors affecting aircraft operation.
- **Reliability:** Promotes rigorous verification under normal and abnormal conditions.
- **Traceability:** Ensures implementation and testing can be traced back to requirements.
- **Certification:** Provides evidence to support aircraft and airborne equipment approval.
- **Development rigor:** Higher DALs require more verification, documentation and independence.
- **Configuration control:** Ensures software changes are controlled, reviewed and verified.

## DO-178B vs DO-178C

DO-178C supersedes DO-178B and introduces clarifications and supporting documents for modern software development techniques.

| Supplement | Purpose |
|---|---|
| DO-330 | Software tool qualification |
| DO-331 | Model-based development and verification |
| DO-332 | Object-oriented technology |
| DO-333 | Formal methods |

## Interview-ready answer

DO-178C is an aerospace software development assurance standard used to demonstrate the compliance of airborne software with applicable certification requirements. It defines five software levels, DAL A to DAL E, based on the severity of software failure consequences.

DAL A is the most critical, where failure could be catastrophic, while DAL E has no impact on aircraft safety. Higher DALs require more rigorous development, verification, traceability, documentation and independent reviews.

For example, DAL A requires MC/DC coverage, DAL B requires decision coverage, and DAL C requires statement coverage.

The primary purpose of DO-178C is to provide confidence that airborne software performs its intended functions with an assurance level appropriate to aircraft safety.

**References:** [FAA AC 20-115D](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1032046), [DO-178C software verification coverage](https://hoverinc.aero/certification/structural-coverage-analysis-mcdc/), [DO-178C objective counts](https://www.aero-coder.com/do178c-handbook/topic/annex-a-explorer).

### What is the difference between safety-critical, mission-critical, and non-critical software? How do you design a safety-critical embedded system? {M}

## 1. Safety-critical vs mission-critical vs non-critical software

Embedded software is classified according to the consequences of its failure on human safety, mission objectives and system functionality.

| Parameter | Safety-critical | Mission-critical | Non-critical |
|---|---|---|---|
| Failure impact | Injury, loss of life or serious damage | Failure of mission or essential operation | Inconvenience or loss of functionality |
| Primary objective | Human and system safety | Mission success | Functionality and user experience |
| Reliability requirement | Extremely high | High | Application dependent |
| Verification | Extremely rigorous | Rigorous | Standard testing |
| Fault tolerance | Based on safety requirements | Generally important | Often optional |
| Development cost | Generally very high | High | Relatively low |
| Example | Aircraft flight control | Satellite scientific data acquisition | In-flight entertainment |

#### Safety-critical software

Software whose failure could cause death, serious injury, significant property damage or environmental harm.

**Examples:**
- Aircraft flight control system.
- Automotive ABS and airbag system.
- Medical ventilator.
- Nuclear reactor protection system.

#### Mission-critical software

Software whose failure could prevent the successful completion of a mission or essential operation, without necessarily causing harm to human life.

**Examples:**
- Satellite payload data processing.
- Ground station communication system.
- Space mission telemetry processing.
- Scientific instrument control system.

#### Non-critical software

Software whose failure does not significantly affect safety or essential mission objectives.

**Examples:**
- In-flight entertainment system.
- Non-essential user interface.
- Non-essential data logging application.

**Note:** A system can be both safety-critical and mission-critical. Aircraft flight control is an example. Criticality is determined through system-level risk and safety assessment, not simply by the type of application.

## 2. How do you design a safety-critical embedded system?

Safety-critical embedded systems must be designed to prevent, detect, tolerate and recover from failures without creating unacceptable hazards.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 374" width="100%" style="max-width:460px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Safety-critical embedded system design workflow">
<rect x="15" y="5" width="310" height="48" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="24" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Hazard and Risk Analysis</text><text x="170" y="40" font-size="10" text-anchor="middle" fill="currentColor">FHA, FMEA, FTA</text><path d="M170 53 V65 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="15" y="68" width="310" height="48" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="87" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Safety Requirements</text><text x="170" y="103" font-size="10" text-anchor="middle" fill="currentColor">Determine safety objectives and DAL</text><path d="M170 116 V128 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="15" y="131" width="310" height="48" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="150" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">System Architecture</text><text x="170" y="166" font-size="10" text-anchor="middle" fill="currentColor">Redundancy, isolation and fault tolerance</text><path d="M170 179 V191 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="15" y="194" width="310" height="48" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="213" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Software Development</text><text x="170" y="229" font-size="10" text-anchor="middle" fill="currentColor">Coding standards and deterministic execution</text><path d="M170 242 V254 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="15" y="257" width="310" height="48" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="276" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Verification and Validation</text><text x="170" y="292" font-size="10" text-anchor="middle" fill="currentColor">Testing, coverage and fault injection</text><path d="M170 305 V317 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="15" y="320" width="310" height="48" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="339" font-size="12" font-weight="600" text-anchor="middle" fill="currentColor">Certification and Deployment</text><text x="170" y="355" font-size="10" text-anchor="middle" fill="currentColor">Compliance evidence and traceability</text>
</svg>

#### Step 1: Hazard and risk analysis

Identify potential failure conditions, their consequences and the required mitigations.

| Technique | Purpose |
|---|---|
| FHA | Functional Hazard Assessment |
| FMEA | Failure Mode and Effects Analysis |
| FTA | Fault Tree Analysis |
| FMECA | Failure Mode, Effects and Criticality Analysis |

Based on system safety assessment and architecture, determine the appropriate software assurance level (DAL A to DAL E) for airborne software.

#### Step 2: Hardware and software redundancy

Introduce redundancy where necessary to avoid single points of failure.

A common architecture is **Triple Modular Redundancy (TMR)**, where three processing channels execute the same function and a voter selects the majority result.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 260" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Triple Modular Redundancy: two correct processor outputs of 20 outvote one incorrect output of 35">
<rect x="110" y="8" width="120" height="34" rx="6" fill="#64748b" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="29" font-size="12" fill="currentColor" text-anchor="middle">Input data</text>
<path d="M170 42 V58 H58 V78" fill="none" stroke="currentColor" opacity=".5"/><path d="M54 73 L58 78 L62 73" fill="none" stroke="currentColor"/><rect x="9" y="80" width="98" height="65" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="58" y="99" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">CPU 1</text><text x="58" y="118" font-size="12" fill="currentColor" text-anchor="middle">Output: 20</text><text x="58" y="134" font-size="10" fill="#16a34a" text-anchor="middle">Correct</text><path d="M58 145 V160 H170 V177" fill="none" stroke="currentColor" opacity=".5"/>
<path d="M170 42 V58 H170 V78" fill="none" stroke="currentColor" opacity=".5"/><path d="M166 73 L170 78 L174 73" fill="none" stroke="currentColor"/><rect x="121" y="80" width="98" height="65" rx="6" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><text x="170" y="99" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">CPU 2</text><text x="170" y="118" font-size="12" fill="currentColor" text-anchor="middle">Output: 20</text><text x="170" y="134" font-size="10" fill="#16a34a" text-anchor="middle">Correct</text><path d="M170 145 V160 H170 V177" fill="none" stroke="currentColor" opacity=".5"/>
<path d="M170 42 V58 H282 V78" fill="none" stroke="currentColor" opacity=".5"/><path d="M278 73 L282 78 L286 73" fill="none" stroke="currentColor"/><rect x="233" y="80" width="98" height="65" rx="6" fill="#dc2626" fill-opacity=".10" stroke="#dc2626"/><text x="282" y="99" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">CPU 3</text><text x="282" y="118" font-size="12" fill="currentColor" text-anchor="middle">Output: 35</text><text x="282" y="134" font-size="10" fill="#dc2626" text-anchor="middle">Faulty</text><path d="M282 145 V160 H170 V177" fill="none" stroke="currentColor" opacity=".5"/>
<rect x="95" y="177" width="150" height="34" rx="6" fill="#64748b" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="198" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">Majority voter</text><path d="M170 211 V225" stroke="currentColor"/><rect x="105" y="225" width="130" height="28" rx="6" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="243" font-size="12" fill="currentColor" text-anchor="middle">Final output: 20</text>
</svg>

*Triple Modular Redundancy (TMR)*

Even if one processor produces an incorrect result, the system can continue operating correctly under the assumed single-channel fault model.

Common redundancy techniques include dual redundant processors, lockstep CPUs, redundant sensors, independent power supplies and redundant communication channels.

Redundancy must also address common-cause failures. Three processors executing identical buggy software may all produce the same incorrect result.

#### Step 3: Implement fault detection mechanisms

| Mechanism | Purpose |
|---|---|
| Watchdog timer | Detect software hangs or missed deadlines |
| ECC memory | Detect and correct supported memory errors |
| CRC | Detect data corruption |
| Heartbeat monitoring | Detect unresponsive components |
| Range checking | Detect invalid sensor values |
| Stack monitoring | Detect stack overflow |
| Built-In Test (BIT) | Detect hardware and software faults |
| Timeout mechanism | Detect communication or execution failures |

NASA's safety-critical software design guidance also emphasizes fault detection, redundancy and appropriate recovery mechanisms.

#### Step 4: Design fail-safe and fail-operational mechanisms

| Fail-safe | Fail-operational |
|---|---|
| Transitions the system into a predefined safe state | Continues providing essential functionality despite a failure |
| Example: Industrial machine emergency shutdown | Example: Aircraft flight control using redundant controllers |

A safe state does not necessarily mean shutting down the system. Shutting down an aircraft flight control system during flight could itself be catastrophic.

#### Step 5: Ensure deterministic real-time execution

Safety-critical embedded systems must produce correct results within their specified timing constraints.

Important design considerations:

- Worst-Case Execution Time (WCET) analysis.
- Deterministic task scheduling.
- Bounded interrupt latency.
- Priority inversion prevention.
- Avoid unbounded loops and blocking operations.
- Prefer static memory allocation where appropriate.
- Predictable CPU, memory and communication bandwidth utilization.
- Deadline monitoring.

**A correct result delivered after its deadline can also be considered a system failure.**

#### Step 6: Memory protection and software isolation

Safety-critical software should be protected from failures in non-critical software.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 230" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Safety-critical and non-critical partitions isolated by a partitioning RTOS or hypervisor and MMU or MPU hardware">
<rect x="5" y="5" width="160" height="65" rx="7" fill="#16a34a" fill-opacity=".10" stroke="#16a34a"/><rect x="175" y="5" width="160" height="65" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/>
<g fill="currentColor" text-anchor="middle"><text x="85" y="24" font-size="12" font-weight="600">Safety-critical</text><text x="85" y="41" font-size="11">Flight control</text><text x="85" y="56" font-size="10">DAL A partition</text><text x="255" y="24" font-size="12" font-weight="600">Non-critical</text><text x="255" y="41" font-size="11">Entertainment</text><text x="255" y="56" font-size="10">DAL E partition</text></g>
<g fill="none" stroke="currentColor" opacity=".6"><path d="M85 70 V91 m-4 -4 l4 4 l4 -4"/><path d="M255 70 V91 m-4 -4 l4 4 l4 -4"/><path d="M170 148 V173 m-4 -4 l4 4 l4 -4"/></g>
<rect x="5" y="94" width="330" height="54" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="5" y="176" width="330" height="49" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/>
<g fill="currentColor" text-anchor="middle"><text x="170" y="116" font-size="12" font-weight="600">Partitioning RTOS / Hypervisor</text><text x="170" y="133" font-size="10">Time and space isolation</text><text x="170" y="196" font-size="12" font-weight="600">MMU / MPU / Hardware</text><text x="170" y="213" font-size="10">Memory and resource protection</text></g>
</svg>

Common isolation mechanisms include MMU, MPU, hardware virtualization, memory partitioning, time partitioning and controlled inter-process communication.

**ARINC 653** is commonly used in avionics to support time and space partitioning between applications of different criticality levels.

#### Step 7: Follow safe coding practices

Use coding guidelines such as MISRA C where appropriate.

Important practices include avoiding undefined behavior, uninitialized variables, unsafe pointer operations, buffer overflow, uncontrolled recursion and integer overflow. Validate input parameters, check return values and implement defensive error handling.

Example of defensive programming in C:

```c
#define MIN_TEMP (-50)
#define MAX_TEMP 150

int process_temperature(int temperature)
{
    /* Validate sensor input */
    if (temperature < MIN_TEMP ||
        temperature > MAX_TEMP)
    {
        report_sensor_fault();

        /* Apply the defined fault response */
        enter_safe_state();

        return -1;
    }

    update_control_system(temperature);

    return 0;
}
```

This is a simplified example. In an actual safety-critical system, the limits and fault response must be derived from validated safety requirements.

#### Step 8: Verification and validation

Perform rigorous testing throughout the software development lifecycle.

| Verification technique | Purpose |
|---|---|
| Unit testing | Verify individual software components |
| Integration testing | Verify component interactions |
| System testing | Verify complete system functionality |
| Hardware-in-the-Loop (HIL) | Verify software behavior against simulated system conditions using target hardware |
| Fault injection | Verify behavior during failures |
| Static analysis | Detect potential software defects |
| WCET analysis | Verify timing constraints |
| MC/DC coverage | Verify independent condition effects on decisions |
| Independent verification | Reduce verification bias |

Test abnormal conditions such as sensor failure, memory corruption, power failure, communication timeout, CPU failure and missed deadlines.

#### Step 9: Follow applicable safety standards

| Standard | Domain |
|---|---|
| DO-178C | Airborne software |
| DO-254 | Airborne electronic hardware |
| ARP4754B | Aircraft and system development assurance |
| ARP4761A | Aircraft and system safety assessment |
| ARINC 653 | Avionics software partitioning |
| ISO 26262 | Automotive functional safety |
| IEC 61508 | Industrial functional safety |
| IEC 62304 | Medical device software |
| MISRA C | Safe C programming guidelines |

For airborne software, DO-178C provides development assurance objectives covering development, verification, configuration management and certification-related processes.

## 3. Reliability vs safety

Reliability and safety are related but are not the same.

- **Reliability:** The ability of a system to perform its intended function without failure over a specified period.
- **Safety:** The ability of a system to operate without causing unacceptable harm.

A system can be reliable but unsafe if its requirements or design are incorrect. Similarly, a system can experience a failure but remain safe if its fault-handling mechanisms work correctly.

## 4. Interview-ready answer

Safety-critical software is software whose failure can cause injury, loss of life or serious damage. Mission-critical software is software whose failure can cause mission failure, while non-critical software failure generally causes inconvenience or limited functionality loss.

To design a safety-critical embedded system, I would focus on hazard analysis, safety requirements, hardware and software redundancy, deterministic real-time execution, memory isolation, fault detection, watchdog timers, fail-safe and fail-operational mechanisms.

I would follow safe coding guidelines, perform static analysis, requirements-based testing, fault injection, HIL testing and structural coverage analysis. For aerospace software, I would follow DO-178C objectives according to the assigned DAL.

**The objective is not just to prevent failures but also to ensure that failures do not result in unacceptable hazards.**

### What is ARINC 653? Explain time partitioning, space partitioning, and communication between avionics applications. {M}

## 1. What is ARINC 653?

**ARINC 653 (Avionics Application Software Standard Interface)** is an avionics standard that defines a standardized interface between avionics applications and a partitioning real-time operating system (RTOS).

It is widely used in **Integrated Modular Avionics (IMA)** architectures, where multiple avionics applications execute on shared computing hardware while maintaining isolation from each other.

For example, a single avionics computing platform may run:

- Flight control applications.
- Navigation applications.
- Aircraft health monitoring.
- Communication applications.
- Display management applications.

ARINC 653 provides three major capabilities:

- **Time partitioning:** Isolation of CPU execution time.
- **Space partitioning:** Isolation of memory and resources.
- **Inter-partition communication:** Controlled data exchange between applications.

## 2. ARINC 653 architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 286" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="ARINC 653 architecture with applications, APEX interface, partitioning RTOS and hardware">
<rect x="5" y="5" width="106" height="77" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="58" y="21" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition A</text><text x="58" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Flight control</text><text x="58" y="47" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DAL A</text><text x="58" y="60" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Processes</text><text x="58" y="72" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Application data</text><path d="M58 82 V96 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="117" y="5" width="106" height="77" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="21" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition B</text><text x="170" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Navigation</text><text x="170" y="47" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DAL B</text><text x="170" y="60" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Processes</text><text x="170" y="72" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Application data</text><path d="M170 82 V96 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="229" y="5" width="106" height="77" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="282" y="21" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition C</text><text x="282" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Monitoring</text><text x="282" y="47" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DAL C</text><text x="282" y="60" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Processes</text><text x="282" y="72" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Application data</text><path d="M282 82 V96 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="5" y="98" width="330" height="39" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="114" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">APEX Interface (ARINC 653 API)</text><text x="170" y="128" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Standardized operating system services</text><path d="M170 137 V151 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="5" y="153" width="330" height="67" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="169" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partitioning RTOS</text><text x="85" y="186" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Partition scheduler</text><text x="255" y="186" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Memory protection</text><text x="85" y="205" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Communication</text><text x="255" y="205" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Health monitoring</text><path d="M170 220 V234 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="5" y="236" width="330" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="252" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Hardware</text><text x="170" y="269" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CPU · MMU/MPU · RAM · Timers · I/O</text>
</svg>

The APEX (Application Executive) interface provides standardized services for partition management, process management, time management, communication, synchronization and health monitoring.

The assurance levels shown above are illustrative; actual DAL assignments depend on the system safety assessment.

## 3. Time partitioning

Time partitioning ensures that each partition receives a predefined CPU execution window and cannot consume the execution time allocated to another partition.

ARINC 653 uses a repeating scheduling cycle called a **Major Time Frame (MAF)**. Each partition is allocated one or more fixed-duration execution windows within that frame.

#### Example

Suppose the major time frame is 100 milliseconds.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 160" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Repeating major time frame of 100 ms with partitions A B A C">
<text x="170" y="16" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Major Time Frame = 100 ms</text><path d="M10 32 V25 H330 V32" stroke="currentColor" fill="none" opacity=".6"/><rect x="10" y="43" width="63" height="45" rx="3" fill="#2563eb"/><text x="42" y="61" text-anchor="middle" font-size="11" font-weight="600" fill="white">Partition A</text><text x="42" y="77" text-anchor="middle" font-size="10" font-weight="400" fill="white">20 ms</text><rect x="74" y="43" width="95" height="45" rx="3" fill="#16a34a"/><text x="122" y="61" text-anchor="middle" font-size="11" font-weight="600" fill="white">Partition B</text><text x="122" y="77" text-anchor="middle" font-size="10" font-weight="400" fill="white">30 ms</text><rect x="170" y="43" width="63" height="45" rx="3" fill="#2563eb"/><text x="202" y="61" text-anchor="middle" font-size="11" font-weight="600" fill="white">Partition A</text><text x="202" y="77" text-anchor="middle" font-size="10" font-weight="400" fill="white">20 ms</text><rect x="234" y="43" width="95" height="45" rx="3" fill="#b45309"/><text x="282" y="61" text-anchor="middle" font-size="11" font-weight="600" fill="white">Partition C</text><text x="282" y="77" text-anchor="middle" font-size="10" font-weight="400" fill="white">30 ms</text><path d="M10 90 v6" stroke="currentColor"/><text x="10" y="108" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0</text><path d="M74 90 v6" stroke="currentColor"/><text x="74" y="108" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">20</text><path d="M170 90 v6" stroke="currentColor"/><text x="170" y="108" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">50</text><path d="M234 90 v6" stroke="currentColor"/><text x="234" y="108" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">70</text><path d="M330 90 v6" stroke="currentColor"/><text x="330" y="108" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">100</text><path d="M330 119 V132 H10 V119 M5 124 L10 119 L15 124" stroke="currentColor" fill="none" opacity=".6"/><text x="170" y="147" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Schedule repeats</text>
</svg>

| Partition | Execution windows | CPU allocation |
|---|---|---:|
| A – Flight control | 0–20 ms, 50–70 ms | 40% |
| B – Navigation | 20–50 ms | 30% |
| C – Monitoring | 70–100 ms | 30% |

This is a simplified single-core scheduling example.

#### How does time partitioning work internally?

1. The RTOS configures the partition scheduling table during initialization.
2. The partition scheduler activates Partition A.
3. Processes inside Partition A execute according to their priorities.
4. When its execution window expires, a hardware timer interrupt triggers the partition scheduler.
5. The RTOS saves the execution context of Partition A.
6. The RTOS switches the memory context and restores Partition B's execution context.
7. Partition B starts executing.
8. The schedule repeats after the major time frame completes.

#### What happens if a partition enters an infinite loop?

```c
while (1)
{
    /* Faulty application */
}
```

When the allocated execution window expires, the partition scheduler preempts the faulty partition and activates the next partition.

Therefore, an infinite loop in Partition B cannot consume Partition A's allocated CPU execution window, assuming partitioning is correctly implemented.

#### Two levels of scheduling

| Partition scheduling | Process scheduling |
|---|---|
| Scheduling between partitions | Scheduling between processes within a partition |
| Preconfigured execution windows | Priority-based preemptive scheduling |
| Enforced by partitioning RTOS | Managed within the active partition |
| Provides temporal isolation | Manages application tasks |

## 4. Space partitioning

Space partitioning ensures that each partition has a protected memory environment and cannot directly access or corrupt another partition's private memory.

It is generally implemented using an **MMU (Memory Management Unit)** or **MPU (Memory Protection Unit)**.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 275" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Illustrative protected memory regions for three partitions">
<rect x="8" y="5" width="98" height="35" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="57" y="27" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition A</text><path d="M57 40 V60 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="121" y="5" width="98" height="35" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="27" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition B</text><path d="M170 40 V60 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="234" y="5" width="98" height="35" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="283" y="27" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition C</text><path d="M283 40 V60 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="8" y="60" width="324" height="40" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="77" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">MMU / MPU</text><text x="170" y="91" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Address translation and access permissions</text><rect x="30" y="117" width="280" height="46" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="135" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition A memory</text><text x="170" y="151" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0x10000000 – 0x100FFFFF</text><rect x="30" y="169" width="280" height="46" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="187" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition B memory</text><text x="170" y="203" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0x20000000 – 0x200FFFFF</text><rect x="30" y="221" width="280" height="46" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="239" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partition C memory</text><text x="170" y="255" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0x30000000 – 0x300FFFFF</text>
</svg>

*Illustrative protected memory regions*

Each partition can have its own:

- Code section.
- Data section.
- Stack and heap.
- Page tables or MPU configuration.
- Authorized peripheral access.
- Processes and operating system resources.

#### What happens if Partition A accesses Partition B's memory?

```c
/* Assume this address is not mapped
 * or permitted in Partition A.
 */
volatile uint32_t *ptr =
    (volatile uint32_t *)0x20000000;

*ptr = 100;
```

The following events may occur:

1. CPU executes the memory store instruction.
2. MMU checks address translation and access permissions.
3. Unauthorized access is detected.
4. CPU generates a memory protection exception.
5. RTOS exception handler receives control.
6. Health monitoring handles the error according to the configured recovery policy.

Other partitions remain protected from the unauthorized access.

Space partitioning must also address DMA access, shared peripherals and other shared hardware resources. An IOMMU or equivalent hardware protection can be used to restrict DMA access.

## 5. Communication between avionics applications

Since partitions cannot directly access each other's private memory, ARINC 653 provides controlled communication through **ports and channels**.

There are two primary inter-partition communication mechanisms:

- Sampling ports.
- Queuing ports.

#### A. Sampling ports

Sampling ports are used when the receiving application needs only the latest available message.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 154" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Sampling port retains only the latest value">
<rect x="5" y="5" width="125" height="32" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="67" y="25" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Sensor partition</text><rect x="210" y="5" width="125" height="32" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="272" y="25" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Control partition</text><path d="M67 37 V54 H170 V72 M170 72 V54 H272 V37" stroke="currentColor" opacity=".55" fill="none"/><rect x="58" y="72" width="224" height="49" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="89" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Sampling port</text><text x="92" y="108" font-size="12" fill="currentColor" opacity=".5" text-anchor="middle" text-decoration="line-through">100</text><text x="170" y="108" font-size="12" fill="currentColor" opacity=".5" text-anchor="middle" text-decoration="line-through">105</text><text x="245" y="108" text-anchor="middle" font-size="13" font-weight="600" fill="#16a34a">110</text><text x="170" y="141" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Only the latest value is retained</text>
</svg>

Suppose a sensor partition sends three altitude values:

```text
100 → 105 → 110
```

If the receiving partition reads the sampling port after all three messages are delivered, it receives `110`.

Previous messages are overwritten.

Sampling ports also have a **refresh period**, which helps the receiving application determine whether the received data is sufficiently recent or stale.

**Common applications:** Altitude, temperature, aircraft speed, GPS position and sensor measurements.

**APEX APIs:**

```c
CREATE_SAMPLING_PORT();
WRITE_SAMPLING_MESSAGE();
READ_SAMPLING_MESSAGE();
GET_SAMPLING_PORT_STATUS();
```

#### B. Queuing ports

Queuing ports are used when individual messages need to be preserved and processed in order.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 148" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Queuing port: FIFO message order">
<rect x="5" y="5" width="125" height="32" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="67" y="25" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Sender partition</text><rect x="210" y="5" width="125" height="32" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="272" y="25" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Receiver partition</text><path d="M67 37 V54 H170 V70 M170 70 V54 H272 V37" stroke="currentColor" opacity=".55" fill="none"/><rect x="15" y="70" width="310" height="50" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="23" y="79" width="94" height="32" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="70" y="99" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">MSG 3</text><rect x="123" y="79" width="94" height="32" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="170" y="99" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">MSG 2</text><rect x="223" y="79" width="94" height="32" rx="5" fill="#2563eb" fill-opacity=".12" stroke="#2563eb"/><text x="270" y="99" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">MSG 1</text><text x="170" y="139" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">FIFO: MSG 1 is received first</text>
</svg>

Suppose a sender transmits three messages:

```text
MSG 1 → MSG 2 → MSG 3
```

The receiver processes all three successfully queued messages in FIFO order.

If the queue becomes full, sending may block up to the specified timeout or return an error, depending on the API parameters.

**Common applications:** Commands, event notifications, fault reports and transaction messages.

**APEX APIs:**

```c
CREATE_QUEUING_PORT();
SEND_QUEUING_MESSAGE();
RECEIVE_QUEUING_MESSAGE();
GET_QUEUING_PORT_STATUS();
```

The API names above are illustrative; actual calls require the appropriate arguments.

#### Sampling port vs queuing port

| Parameter | Sampling port | Queuing port |
|---|---|---|
| Message storage | Latest message | Multiple messages |
| Communication model | Latest-value based | FIFO |
| Previous messages | Overwritten | Retained until consumed |
| Reading | Does not consume message | Removes received message |
| Data freshness | Refresh period | Application-dependent |
| Blocking | Read/write operations are non-blocking | Can support blocking with timeout |
| Example | Aircraft speed | Control commands |

## 6. End-to-end inter-partition communication flow

Consider a navigation partition sending aircraft altitude information to a flight control partition.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 366" width="100%" style="max-width:500px;display:block;margin:1em auto;color:inherit" role="img" aria-label="End-to-end inter-partition communication flow">
<rect x="15" y="3" width="310" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="20" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Navigation partition</text><text x="170" y="36" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Calculate altitude</text><path d="M170 48 V61 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="15" y="64" width="310" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="81" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">WRITE_SAMPLING_MESSAGE()</text><text x="170" y="97" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">APEX service call</text><path d="M170 109 V122 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="15" y="125" width="310" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Partitioning RTOS</text><text x="170" y="158" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Validate port and message permissions</text><path d="M170 170 V183 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="15" y="186" width="310" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="203" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Communication channel</text><text x="170" y="219" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Transfer data to destination port</text><path d="M170 231 V244 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="15" y="247" width="310" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="264" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">READ_SAMPLING_MESSAGE()</text><text x="170" y="280" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Flight control reads altitude and validity</text><path d="M170 292 V305 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/>
<rect x="15" y="308" width="310" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="325" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Flight control partition</text><text x="170" y="341" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Validate and process altitude data</text>
</svg>

The RTOS manages the transfer while maintaining partition isolation. Applications do not need unrestricted access to each other's memory.

## 7. Communication within a partition

ARINC 653 also provides communication and synchronization services between processes belonging to the same partition.

| Mechanism | Purpose |
|---|---|
| Buffer | FIFO message exchange |
| Blackboard | Share the latest message |
| Semaphore | Resource synchronization |
| Event | Process notification and synchronization |

Sampling and queuing ports are primarily used for communication **between partitions**, whereas these mechanisms support communication **within a partition**.

## 8. Health monitoring

ARINC 653 provides health monitoring services to detect and respond to errors at process, partition and module levels.

Examples of errors include:

- Memory access violations.
- Deadline misses.
- Stack overflow.
- Arithmetic exceptions.
- Hardware faults.
- Application failures.

Depending on the configured health monitoring policy, recovery actions may include stopping a faulty process, restarting a partition, reporting an error or resetting the module.

This helps prevent a fault in one application from propagating to other avionics applications.

## 9. ARINC 653 vs traditional RTOS vs hypervisor

| Parameter | Traditional RTOS | ARINC 653 RTOS | Hypervisor |
|---|---|---|---|
| Execution entity | Tasks | Partitions containing processes | Virtual machines |
| CPU scheduling | Usually priority-based | Preconfigured partition windows | Hypervisor scheduling policy |
| Memory isolation | Implementation dependent | Required between partitions | Virtual machine memory isolation |
| Communication | IPC, queues, shared memory | APEX ports and channels | Virtual devices, shared memory |
| Primary purpose | Real-time execution | Robust avionics partitioning | Virtualization and isolation |
| Guest OS required | No | No | Typically yes |

ARINC 653 can also be implemented using a suitable hypervisor-based architecture.

## 10. Popular ARINC 653 operating systems

- Wind River VxWorks 653.
- Green Hills INTEGRITY-178.
- SYSGO PikeOS.
- LynxOS-178.
- DDC-I Deos.

## 11. ARINC 653 vs DO-178C

| ARINC 653 | DO-178C |
|---|---|
| Defines standardized avionics software interfaces and partitioning services | Defines software development assurance objectives |
| Focuses on time and space isolation | Focuses on development and verification assurance |
| Defines APEX services | Defines lifecycle processes and certification evidence |
| Architectural and interface standard | Software development assurance standard |

ARINC 653 compliance alone does not establish DO-178C compliance.

## 12. Interview-ready answer

ARINC 653 is an avionics software interface standard used in Integrated Modular Avionics to execute multiple avionics applications on shared hardware while maintaining robust isolation.

**Time partitioning** provides predefined CPU execution windows using a repeating major time frame, ensuring that one partition cannot consume another partition's allocated execution time.

**Space partitioning** uses mechanisms such as MMU or MPU protection to prevent unauthorized access to another partition's memory.

Communication between partitions is achieved through sampling ports, which retain the latest message, and queuing ports, which preserve individual messages in FIFO order.

ARINC 653 also provides standardized APEX APIs, process management, synchronization and health monitoring services.

**The primary objective of ARINC 653 is to enable deterministic execution, application isolation, fault containment and software portability in safety-critical avionics systems.**
