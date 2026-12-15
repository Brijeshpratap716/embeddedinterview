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
