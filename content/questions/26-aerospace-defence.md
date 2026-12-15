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
