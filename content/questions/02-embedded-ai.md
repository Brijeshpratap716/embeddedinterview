---
slug: embedded-ai
title: Embedded AI
icon: 🤖
level: Beginner to Advanced
order: 2
desc: Embedded AI fundamentals, machine learning, model deployment, optimization, CPU, GPU, DSP, NPU, AI accelerator drivers and practical learning roadmaps.
---
Learn Embedded AI fundamentals, the skills needed for model deployment and optimization, and how embedded hardware and system software support AI inference.

### What is Embedded AI, explain in brief {E}

## What is Embedded AI?

**Embedded AI (Embedded Artificial Intelligence)** refers to integrating AI and Machine Learning models directly into embedded devices, allowing them to perform intelligent operations locally without necessarily depending on cloud computing.

Unlike traditional embedded systems that execute predefined logic, Embedded AI systems can recognize patterns, detect objects, classify data and make decisions using trained AI models.

#### How does Embedded AI work?

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 282" width="100%" style="max-width:460px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Embedded AI processing flow">
<rect x="35" y="5" width="270" height="44" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Sensors / Camera / Microphone</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">Collect input data</text><path d="M170 49 V60 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="35" y="62" width="270" height="44" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="79" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Data Preprocessing</text><text x="170" y="94" text-anchor="middle" font-size="10" fill="currentColor">Filtering, resizing, normalization</text><path d="M170 106 V117 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="35" y="119" width="270" height="44" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="136" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI / ML Inference Engine</text><text x="170" y="151" text-anchor="middle" font-size="10" fill="currentColor">Execute trained model</text><path d="M170 163 V174 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="35" y="176" width="270" height="44" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="193" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Decision Making</text><text x="170" y="208" text-anchor="middle" font-size="10" fill="currentColor">Interpret model output</text><path d="M170 220 V231 m-4 -4 l4 4 l4 -4" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="35" y="233" width="270" height="44" rx="7" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="250" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Output / Action</text><text x="170" y="265" text-anchor="middle" font-size="10" fill="currentColor">Control hardware or generate response</text>
</svg>

Typically, an AI model is trained on a powerful computer or cloud platform, optimized and then deployed on an embedded device for inference.

#### Traditional Embedded Systems vs Embedded AI

| Traditional Embedded Systems | Embedded AI |
|---|---|
| Rule-based programming | Model-based decision-making |
| Predefined logic | Recognizes learned patterns |
| Typically lower computational requirements | Often higher computational requirements |
| Executes programmed instructions | Executes AI model inference |
| Example: Temperature threshold alarm | Example: Predictive equipment failure detection |

#### Hardware used in Embedded AI

- **CPU:** ARM Cortex-M, Cortex-A, RISC-V.
- **GPU:** Parallel processing and AI inference.
- **NPU (Neural Processing Unit):** Dedicated neural network acceleration.
- **DSP:** Signal processing and optimized AI operations.
- **AI Accelerators:** Specialized hardware for machine learning workloads.

#### Popular Embedded AI frameworks

- TensorFlow Lite / LiteRT
- TensorFlow Lite Micro
- ONNX Runtime
- NVIDIA TensorRT
- ARM CMSIS-NN
- Qualcomm AI Engine Direct
- Edge Impulse

#### Real-world applications

- Automotive: Driver monitoring and pedestrian detection.
- Industrial: Predictive maintenance and defect detection.
- Consumer electronics: Face recognition and voice assistants.
- Healthcare: Health monitoring and abnormality detection.
- Robotics: Object recognition and autonomous navigation.
- IoT: Intelligent sensors and anomaly detection.

#### Advantages

- Low latency.
- Reduced cloud dependency.
- Improved data privacy.
- Reduced network bandwidth usage.
- Offline operation.
- Real-time decision-making.

#### Major challenges

- Limited memory and computational resources.
- Power consumption and thermal management.
- AI model optimization and quantization.
- Hardware and software integration.
- Meeting real-time performance requirements.

**In summary:** Embedded AI combines embedded systems, machine learning and hardware acceleration to enable intelligent, efficient and autonomous devices that can process data and make decisions locally.

### Skills needed for Embedded AI {M}

## Skills Needed for Embedded AI

Embedded AI requires a combination of **Embedded Systems, Machine Learning, Computer Architecture, and AI Model Optimization** skills. The required expertise depends on whether the engineer works on AI application development, model deployment, inference optimization or low-level AI accelerator development.

## 1. Programming Languages

| Language | Usage |
|---|---|
| C | Firmware, device drivers and low-level programming |
| C++ | AI inference engines and performance-critical applications |
| Python | Model training, testing and conversion |
| Assembly | Hardware-specific performance optimization |
| CUDA | GPU-based parallel computing and AI acceleration |

C, C++ and Python are the most important languages for Embedded AI.

## 2. Embedded Systems Fundamentals

- Microcontrollers and microprocessors.
- ARM Cortex-M, Cortex-A and RISC-V architecture.
- Memory-mapped I/O and register programming.
- Interrupts, DMA and timers.
- UART, SPI, I2C and PCIe.
- Sensors and camera interfaces.
- RTOS and Embedded Linux.
- Memory and power management.
- Multithreading and synchronization.

## 3. Machine Learning and Deep Learning Fundamentals

An Embedded AI engineer should understand:

- Supervised and unsupervised learning.
- Artificial Neural Networks (ANN).
- Convolutional Neural Networks (CNN).
- Transformers and attention mechanisms.
- Activation functions.
- Training vs inference.
- Loss functions and backpropagation.
- Feature extraction.
- Classification, regression and object detection.
- Model accuracy and overfitting.

Embedded AI engineers working primarily on deployment do not necessarily need advanced model-training expertise, but understanding how neural networks operate is important.

## 4. Mathematics for AI

- Linear algebra — vectors, matrices and tensors.
- Matrix multiplication.
- Probability and statistics.
- Basic calculus.
- Numerical representation — FP32, FP16, BF16, INT8 and INT4.
- Digital signal processing fundamentals.

Matrix multiplication and tensor operations are particularly important because they form the foundation of many AI workloads.

## 5. AI Frameworks and Inference Engines

| Framework | Purpose |
|---|---|
| PyTorch | AI model development and training |
| TensorFlow | Machine learning and model development |
| LiteRT (TensorFlow Lite) | Lightweight on-device inference |
| TensorFlow Lite Micro | AI inference on microcontrollers |
| ONNX Runtime | Cross-platform model inference |
| NVIDIA TensorRT | Optimized NVIDIA GPU inference |
| ARM CMSIS-NN | Optimized neural networks on Cortex-M |
| Qualcomm AI Engine Direct (QNN) | AI inference on Qualcomm platforms |
| OpenVINO | Optimized AI inference on supported hardware |
| Edge Impulse | Embedded ML development and deployment |

## 6. Computer Architecture and AI Hardware

Understanding how AI workloads execute on hardware is particularly important for system-level engineers.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 232" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Typical Embedded AI software and hardware architecture">
<rect x="77" y="5" width="186" height="36" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/>
<text x="170" y="27" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Application</text>
<path d="M170 41 V56" stroke="currentColor" opacity=".6"/>
<rect x="55" y="56" width="230" height="36" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/>
<text x="170" y="78" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Runtime / Inference Engine</text>
<path d="M170 92 V107" stroke="currentColor" opacity=".6"/>
<rect x="55" y="107" width="230" height="36" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/>
<text x="170" y="129" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Hardware Drivers / HAL</text>
<path d="M170 143 V158 M42 171 V158 H298 V171 M127 158 V171 M213 158 V171" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="3" y="171" width="78" height="47" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="42" y="190" text-anchor="middle" font-size="13" font-weight="bold" fill="currentColor">CPU</text><text x="42" y="205" text-anchor="middle" font-size="10" fill="currentColor">General</text>
<rect x="88" y="171" width="78" height="47" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="127" y="190" text-anchor="middle" font-size="13" font-weight="bold" fill="currentColor">GPU</text><text x="127" y="205" text-anchor="middle" font-size="10" fill="currentColor">Parallel</text>
<rect x="174" y="171" width="78" height="47" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="213" y="190" text-anchor="middle" font-size="13" font-weight="bold" fill="currentColor">NPU</text><text x="213" y="205" text-anchor="middle" font-size="10" fill="currentColor">Neural</text>
<rect x="259" y="171" width="78" height="47" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="298" y="190" text-anchor="middle" font-size="13" font-weight="bold" fill="currentColor">DSP</text><text x="298" y="205" text-anchor="middle" font-size="10" fill="currentColor">Signal</text>
</svg>

*Typical Embedded AI software and hardware architecture*

Important concepts include:

- CPU, GPU, DSP and NPU architecture.
- SIMD, ARM NEON and SVE.
- Cache hierarchy and cache coherency.
- Memory bandwidth and latency.
- Parallel computing.
- Multiply-Accumulate (MAC) operations.
- Tensor processing.
- Hardware accelerators.
- DMA and IOMMU.
- Heterogeneous computing.

## 7. AI Model Optimization

Embedded devices have limited memory, processing power and energy availability. Therefore, AI models often require optimization before deployment.

| Technique | Purpose |
|---|---|
| Quantization | Reduce numerical precision, memory usage and computation |
| Pruning | Remove unnecessary model weights or connections |
| Knowledge Distillation | Train smaller models using larger models |
| Model Compression | Reduce overall model size |
| Operator Fusion | Combine operations to reduce execution overhead |
| Hardware Acceleration | Offload computation to specialized hardware |
| Memory Optimization | Reduce RAM consumption and data movement |
| Graph Optimization | Improve model execution efficiency |

## 8. Embedded Linux and Device Drivers

For low-level Embedded AI and AI accelerator development, the following skills are important:

- Linux kernel architecture.
- Character and platform device drivers.
- PCIe device drivers.
- MMIO and register programming.
- DMA buffer management.
- IOMMU and memory isolation.
- Interrupt handling.
- IOCTL and user-kernel communication.
- Shared memory and DMA-BUF.
- Command queues and synchronization.
- Firmware loading.
- Power and thermal management.

These skills are essential for developing software that enables AI applications to communicate efficiently with specialized hardware.

## 9. AI Model Deployment

An engineer should understand the complete AI deployment pipeline.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 326" width="100%" style="max-width:460px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Complete AI deployment pipeline">
<rect x="20" y="2" width="300" height="42" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="18" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Data Collection and Preprocessing</text><text x="170" y="32" text-anchor="middle" font-size="9.5" fill="currentColor">Images, audio and sensor data</text><path d="M170 44 v10 m-3 -3 l3 3 l3 -3" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="20" y="56" width="300" height="42" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="72" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Model Training</text><text x="170" y="86" text-anchor="middle" font-size="9.5" fill="currentColor">PyTorch / TensorFlow</text><path d="M170 98 v10 m-3 -3 l3 3 l3 -3" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="20" y="110" width="300" height="42" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="126" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Model Conversion</text><text x="170" y="140" text-anchor="middle" font-size="9.5" fill="currentColor">ONNX / TFLite / hardware-specific format</text><path d="M170 152 v10 m-3 -3 l3 3 l3 -3" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="20" y="164" width="300" height="42" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="180" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Model Optimization</text><text x="170" y="194" text-anchor="middle" font-size="9.5" fill="currentColor">Quantization, pruning and graph optimization</text><path d="M170 206 v10 m-3 -3 l3 3 l3 -3" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="20" y="218" width="300" height="42" rx="6" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="234" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Deployment on Embedded Hardware</text><text x="170" y="248" text-anchor="middle" font-size="9.5" fill="currentColor">MCU / CPU / GPU / NPU / DSP</text><path d="M170 260 v10 m-3 -3 l3 3 l3 -3" stroke="currentColor" opacity=".6" fill="none"/>
<rect x="20" y="272" width="300" height="42" rx="6" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="288" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Testing and Performance Validation</text><text x="170" y="302" text-anchor="middle" font-size="9.5" fill="currentColor">Accuracy, latency, memory and power</text>
</svg>

## 10. Performance Optimization and Debugging

- Inference latency and throughput measurement.
- CPU, GPU and NPU profiling.
- Memory bandwidth optimization.
- Zero-copy buffer management.
- Cache optimization.
- Multithreading and parallel processing.
- Power consumption measurement.
- Thermal throttling.
- Real-time performance analysis.
- Model accuracy validation.

Common tools include Linux Perf, GDB, Ftrace, NVIDIA Nsight, Valgrind and hardware-specific AI profilers.

## 11. Hardware Platforms to Learn

| Hardware platform | Suitable for |
|---|---|
| STM32 | TinyML and microcontroller-based AI |
| ESP32-S3 | Low-cost IoT and Embedded AI |
| Raspberry Pi | Embedded Linux and AI applications |
| NVIDIA Jetson | Computer vision and GPU-accelerated AI |
| Qualcomm Snapdragon | Mobile, robotics and on-device AI |
| NXP i.MX | Industrial and automotive AI |
| TI Jacinto | Automotive and industrial AI |
| Google Coral | Edge TPU inference |
| FPGA platforms | Custom AI hardware acceleration |

## 12. Skills Required Based on Job Role

| Job role | Primary skills |
|---|---|
| Embedded AI Engineer | C/C++, Python, embedded systems, model deployment |
| TinyML Engineer | Microcontrollers, RTOS, CMSIS-NN, quantization |
| Edge AI Engineer | Linux, computer vision, inference engines |
| AI Accelerator Driver Engineer | Linux kernel, PCIe, DMA, IOMMU, interrupts |
| AI Compiler Engineer | LLVM, MLIR, graph optimization, computer architecture |
| AI Performance Engineer | SIMD, CUDA, profiling, memory optimization |
| AI Firmware Engineer | C, RTOS, hardware architecture, firmware |
| ML Engineer | Python, mathematics, model training, deep learning |
| AI System Software Engineer | OS, device drivers, inference runtime, hardware acceleration |

## Recommended Embedded AI Learning Roadmap

1. **Embedded Systems Fundamentals** — C, C++, ARM, RTOS, Linux and computer architecture
2. **Python and Machine Learning** — NumPy, mathematics, neural networks and ML fundamentals
3. **Deep Learning Frameworks** — PyTorch, TensorFlow and model training
4. **Embedded AI Deployment** — ONNX, LiteRT and hardware inference engines
5. **Model Optimization** — Quantization, pruning and memory optimization
6. **Hardware Acceleration** — GPU, NPU, DSP, SIMD and parallel computing
7. **Advanced System Software** — AI accelerator drivers, runtimes, DMA and IOMMU
8. **Hands-on Projects** — Build, deploy, benchmark and optimize real AI applications

## Practical Projects for Embedded AI

| Project | Difficulty |
|---|---|
| Temperature anomaly detection on STM32 | Beginner |
| Keyword recognition on a microcontroller | Beginner |
| Human activity recognition using accelerometer | Beginner |
| Real-time object detection on Raspberry Pi | Intermediate |
| Industrial predictive maintenance system | Intermediate |
| GPU-accelerated object detection on NVIDIA Jetson | Intermediate |
| AI model quantization and benchmarking | Intermediate |
| Linux device driver for an AI accelerator | Advanced |
| AI inference runtime development | Advanced |
| Multi-VM AI accelerator sharing using VFIO and SR-IOV | Advanced |

## Conclusion

The most important skills for Embedded AI are **C/C++, Python, Embedded Linux, Computer Architecture, Machine Learning Fundamentals, Model Deployment, Model Optimization and Hardware Acceleration.**

Not every Embedded AI engineer needs to become a data scientist. Engineers can specialize in model development, firmware, device drivers, AI compilers, inference runtimes or hardware acceleration, depending on their area of interest.

### What are the differences between CPU, GPU, DSP, NPU and TPU for AI workloads? {M}

CPU, GPU, DSP, NPU and TPU are different types of processors designed for different computational workloads. While all can execute certain AI operations, they differ in architecture, parallel processing capability, power efficiency and performance.

## 1. CPU (Central Processing Unit)

A CPU is a general-purpose processor designed to execute a wide variety of instructions and handle complex control logic.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 156" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Simplified multicore CPU architecture">
<rect x="10" y="6" width="320" height="140" rx="8" fill="#94a3b8" fill-opacity=".04" stroke="#94a3b8"/><rect x="23" y="19" width="66" height="76" rx="4" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="56" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Core 0</text><rect x="29" y="43" width="54" height="20" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="56" y="57" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Control</text><rect x="29" y="69" width="54" height="18" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="56" y="82" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">ALU / SIMD</text><rect x="99" y="19" width="66" height="76" rx="4" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="132" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Core 1</text><rect x="105" y="43" width="54" height="20" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="132" y="57" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Control</text><rect x="105" y="69" width="54" height="18" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="132" y="82" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">ALU / SIMD</text><rect x="175" y="19" width="66" height="76" rx="4" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="208" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Core 2</text><rect x="181" y="43" width="54" height="20" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="208" y="57" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Control</text><rect x="181" y="69" width="54" height="18" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="208" y="82" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">ALU / SIMD</text><rect x="251" y="19" width="66" height="76" rx="4" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="284" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Core 3</text><rect x="257" y="43" width="54" height="20" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="284" y="57" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Control</text><rect x="257" y="69" width="54" height="18" rx="3" fill="#3b82f6" fill-opacity=".19" stroke="#3b82f6"/><text x="284" y="82" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">ALU / SIMD</text><rect x="23" y="106" width="294" height="27" rx="4" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="123" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Shared Cache / Memory Interface</text>
</svg>

*Simplified multicore CPU architecture*

**Characteristics:**

- Relatively few powerful processing cores.
- Supports complex instructions and branching.
- Large caches and sophisticated control logic.
- Supports SIMD instructions such as ARM NEON, SVE and x86 AVX.
- Suitable for sequential and general-purpose workloads.

**Role in AI:**

- Data preprocessing and postprocessing.
- AI application and runtime management.
- Small neural network inference.
- Executing unsupported AI operators.
- Scheduling and controlling hardware accelerators.

**Examples:** ARM Cortex-A, Intel Core, AMD Ryzen and RISC-V processors.

## 2. GPU (Graphics Processing Unit)

A GPU is designed to execute a large number of operations in parallel. Originally developed for graphics processing, GPUs are widely used for AI training and inference.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 179" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Simplified GPU architecture with many parallel compute units">
<rect x="10" y="5" width="320" height="166" rx="8" fill="#94a3b8" fill-opacity=".04" stroke="#94a3b8"/><rect x="20" y="15" width="146" height="55" rx="4" fill="#16a34a" fill-opacity=".04" stroke="#16a34a"/><rect x="27" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="44" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="61" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="78" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="95" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="112" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="129" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="146" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="27" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="44" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="61" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="78" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="95" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="112" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="129" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="146" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="27" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="44" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="61" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="78" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="95" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="112" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="129" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="146" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="174" y="15" width="146" height="55" rx="4" fill="#16a34a" fill-opacity=".04" stroke="#16a34a"/><rect x="181" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="198" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="215" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="232" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="249" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="266" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="283" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="300" y="22" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="181" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="198" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="215" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="232" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="249" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="266" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="283" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="300" y="36" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="181" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="198" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="215" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="232" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="249" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="266" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="283" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="300" y="50" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="20" y="77" width="146" height="55" rx="4" fill="#16a34a" fill-opacity=".04" stroke="#16a34a"/><rect x="27" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="44" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="61" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="78" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="95" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="112" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="129" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="146" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="27" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="44" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="61" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="78" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="95" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="112" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="129" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="146" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="27" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="44" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="61" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="78" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="95" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="112" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="129" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="146" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="174" y="77" width="146" height="55" rx="4" fill="#16a34a" fill-opacity=".04" stroke="#16a34a"/><rect x="181" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="198" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="215" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="232" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="249" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="266" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="283" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="300" y="84" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="181" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="198" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="215" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="232" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="249" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="266" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="283" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="300" y="98" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="181" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="198" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="215" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="232" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="249" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="266" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="283" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="300" y="112" width="12" height="10" rx="2" fill="#16a34a" fill-opacity=".65" stroke="#16a34a"/><rect x="20" y="141" width="300" height="22" rx="4" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="155" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Memory Interface / Shared Resources</text>
</svg>

*Simplified GPU architecture with many parallel compute units*

**Characteristics:**

- Hundreds or thousands of parallel processing units.
- High computational throughput.
- High memory bandwidth.
- Efficient matrix and vector operations.
- Modern GPUs may include dedicated tensor-processing hardware.

**Role in AI:**

- Deep learning model training.
- Large Language Model (LLM) inference.
- Image processing and object detection.
- Matrix multiplication.
- Convolutional neural networks.

**Examples:** NVIDIA GPUs, AMD Radeon, Qualcomm Adreno and ARM Mali.

## 3. DSP (Digital Signal Processor)

A DSP is a specialized processor designed to perform mathematical operations on digital signals efficiently, often under real-time and low-power constraints.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 160" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Simplified DSP architecture">
<rect x="12" y="7" width="316" height="146" rx="8" fill="#94a3b8" fill-opacity=".04" stroke="#94a3b8"/><rect x="25" y="19" width="135" height="30" rx="4" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="92.5" y="38" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Data Memory</text><rect x="180" y="19" width="135" height="30" rx="4" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="247.5" y="38" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Instruction Memory</text><rect x="25" y="65" width="135" height="40" rx="4" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="92.5" y="89" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">MAC Units</text><rect x="180" y="65" width="135" height="40" rx="4" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="247.5" y="89" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Vector / SIMD Units</text><rect x="25" y="119" width="290" height="24" rx="4" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="135" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">DMA / Memory Interface</text><path d="M92 49 V65 M247 49 V65 M92 105 V119 M247 105 V119" stroke="currentColor" fill="none" opacity=".5"/>
</svg>

*Simplified DSP architecture*

**Characteristics:**

- Optimized Multiply-Accumulate (MAC) operations.
- Efficient fixed-point and floating-point computation.
- Low power consumption.
- Supports vector processing and pipelining.
- Suitable for continuous signal processing.

**Role in AI:**

- Voice recognition.
- Noise cancellation.
- Audio classification.
- Sensor data processing.
- Keyword detection.
- Low-power neural network inference.

**Examples:** Qualcomm Hexagon DSP, TI C6000 DSP and Cadence Tensilica DSP.

## 4. NPU (Neural Processing Unit)

An NPU is a specialized hardware accelerator designed specifically for executing neural network operations efficiently.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 204" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Simplified NPU architecture with dedicated tensor compute units">
<rect x="10" y="5" width="320" height="193" rx="8" fill="#94a3b8" fill-opacity=".04" stroke="#94a3b8"/><rect x="24" y="16" width="292" height="26" rx="4" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="33" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Command Scheduler</text><rect x="24" y="54" width="292" height="91" rx="5" fill="#8b5cf6" fill-opacity=".04" stroke="#8b5cf6"/><rect x="37" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="64" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="91" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="118" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="145" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="172" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="199" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="226" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="253" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="280" y="64" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="37" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="64" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="91" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="118" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="145" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="172" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="199" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="226" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="253" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="280" y="79" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="37" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="64" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="91" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="118" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="145" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="172" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="199" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="226" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="253" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="280" y="94" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="37" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="64" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="91" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="118" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="145" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="172" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="199" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="226" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="253" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><rect x="280" y="109" width="20" height="11" rx="2" fill="#8b5cf6" fill-opacity=".7" stroke="#8b5cf6"/><text x="170" y="138" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Matrix / Tensor Compute Array</text><rect x="24" y="157" width="140" height="29" rx="4" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><rect x="176" y="157" width="140" height="29" rx="4" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="94" y="175" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">On-chip SRAM</text><text x="246" y="175" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">DMA Engine</text>
</svg>

*Simplified NPU architecture with dedicated tensor compute units*

**Characteristics:**

- Dedicated neural network processing hardware.
- Optimized matrix multiplication and convolution.
- Supports low-precision computation such as INT8, INT4 and FP16, depending on hardware.
- High performance per watt.
- Reduces CPU and GPU workload.
- Often includes local memory to minimize external memory accesses.

**Role in AI:**

- On-device AI inference.
- Face recognition.
- Camera enhancement.
- Real-time object detection.
- Generative AI.
- Automotive and robotics applications.

**Examples:** Apple Neural Engine, Qualcomm Hexagon NPU, Intel NPU and ARM Ethos.

## 5. TPU (Tensor Processing Unit)

A TPU is a specialized AI accelerator developed by Google, primarily optimized for tensor and matrix operations used in machine learning.

TPUs are a specific family of AI accelerators rather than an entirely separate general processor category from NPUs.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 214" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Simplified systolic array used for matrix multiplication in TPU architectures">
<defs><marker id="tpu-ai-arrow" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0 L5 2.5 L0 5 Z" fill="#0d9488"/></marker></defs><text x="182" y="13" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Weight Inputs</text><text x="13" y="103" font-size="10" text-anchor="middle" transform="rotate(-90 13 103)" fill="currentColor">Activation Inputs</text><rect x="65" y="40" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="86" y="55" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M107 52 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M86 64 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="127" y="40" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="148" y="55" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M169 52 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M148 64 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="189" y="40" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="210" y="55" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M231 52 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M210 64 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="251" y="40" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="272" y="55" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M272 64 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="65" y="74" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="86" y="89" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M107 86 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M86 98 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="127" y="74" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="148" y="89" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M169 86 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M148 98 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="189" y="74" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="210" y="89" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M231 86 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M210 98 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="251" y="74" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="272" y="89" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M272 98 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="65" y="108" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="86" y="123" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M107 120 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M86 132 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="127" y="108" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="148" y="123" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M169 120 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M148 132 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="189" y="108" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="210" y="123" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M231 120 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M210 132 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="251" y="108" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="272" y="123" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M272 132 v8" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="65" y="142" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="86" y="157" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M107 154 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="127" y="142" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="148" y="157" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M169 154 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="189" y="142" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="210" y="157" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M231 154 h18" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><rect x="251" y="142" width="42" height="24" rx="4" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="272" y="157" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC</text><path d="M86 20 V37 M40 52 H62 M86 166 V183" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M148 20 V37 M40 86 H62 M148 166 V183" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M210 20 V37 M40 120 H62 M210 166 V183" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><path d="M272 20 V37 M40 154 H62 M272 166 V183" stroke="#0d9488" fill="none" marker-end="url(#tpu-ai-arrow)"/><text x="179" y="201" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Accumulated Results</text>
</svg>

*Simplified systolic array used for matrix multiplication in TPU architectures*

**Characteristics:**

- Dedicated tensor computation hardware.
- Uses matrix multiplication units and systolic arrays.
- High computational throughput.
- Efficient data reuse between processing elements.
- Supports specialized numerical formats depending on the TPU generation.

**Role in AI:**

- Large-scale deep learning training.
- Transformer and LLM workloads.
- Neural network inference.
- Edge AI inference through Google Edge TPU.

**Examples:** Google Cloud TPU and Google Coral Edge TPU.

## 6. CPU vs GPU vs DSP vs NPU vs TPU

| Feature | CPU | GPU | DSP | NPU | TPU |
|---|---|---|---|---|---|
| Full form | Central Processing Unit | Graphics Processing Unit | Digital Signal Processor | Neural Processing Unit | Tensor Processing Unit |
| Primary purpose | General computing | Parallel computing | Signal processing | Neural networks | Tensor computation |
| Architecture | General-purpose cores | Parallel compute units | MAC and vector units | Neural compute engines | Matrix compute arrays |
| Parallelism | Moderate | Very high | Moderate to high | Very high | Very high |
| Flexibility | Very high | High | Moderate | Limited to supported operations | Specialized |
| AI training | Supported | Excellent | Uncommon | Hardware-dependent | Excellent on Cloud TPU |
| AI inference | Supported | Excellent | Good for supported workloads | Excellent | Excellent |
| AI power efficiency | Generally lower | Hardware-dependent | High | Generally very high | Generally high |
| Real-time signal processing | Supported | Workload-dependent | Excellent | Workload-dependent | Not primary purpose |
| Embedded applications | Very common | Common | Very common | Very common | Edge TPU-specific |

Actual performance and power efficiency depend on the hardware architecture, model, numerical precision, memory bandwidth and software support.

## 7. How do these processors work together in an Embedded AI system?

Modern SoCs often integrate multiple processing units to execute workloads efficiently. This is known as **heterogeneous computing**.

Consider a camera-based object detection system.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 382" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Camera-based object detection pipeline">
<rect x="20" y="5" width="300" height="48" rx="6" fill="#64748b" fill-opacity=".08" stroke="#64748b"/><text x="170" y="23" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Camera Sensor</text><text x="170" y="39" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Capture image</text><path d="M170 53 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="68" width="300" height="48" rx="6" fill="#d97706" fill-opacity=".08" stroke="#d97706"/><text x="170" y="86" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">ISP / DSP</text><text x="170" y="102" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Image preprocessing and noise reduction</text><path d="M170 116 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="131" width="300" height="48" rx="6" fill="#3b82f6" fill-opacity=".08" stroke="#3b82f6"/><text x="170" y="149" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU</text><text x="170" y="165" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Application control and inference scheduling</text><path d="M170 179 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="194" width="300" height="48" rx="6" fill="#8b5cf6" fill-opacity=".08" stroke="#8b5cf6"/><text x="170" y="212" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NPU / GPU / TPU</text><text x="170" y="228" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Neural network inference</text><path d="M170 242 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="257" width="300" height="48" rx="6" fill="#3b82f6" fill-opacity=".08" stroke="#3b82f6"/><text x="170" y="275" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU</text><text x="170" y="291" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Postprocessing and decision-making</text><path d="M170 305 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="320" width="300" height="48" rx="6" fill="#64748b" fill-opacity=".08" stroke="#64748b"/><text x="170" y="338" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Display / Actuator</text><text x="170" y="354" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Show result or perform action</text>
</svg>

The CPU manages the overall application, the ISP or DSP handles suitable preprocessing operations, and the NPU or GPU executes computationally intensive neural network operations.

This approach improves performance and power efficiency by assigning each workload to the most suitable processing unit.

## 8. Why are GPUs, NPUs and TPUs faster for AI workloads?

Most neural networks involve a large number of mathematical operations, particularly:

- Matrix multiplication.
- Convolution.
- Vector multiplication.
- Multiply-Accumulate (MAC).
- Tensor operations.

A typical MAC operation is:

<div style="text-align:center;margin:1em 0">
<math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>Y</mi><mo>=</mo><mi>Y</mi><mo>+</mo><mo>(</mo><mi>A</mi><mo>×</mo><mi>B</mi><mo>)</mo></math>
</div>

For matrix multiplication:

<div style="text-align:center;margin:1em 0">
<math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>C</mi><mrow><mi>i</mi><mi>j</mi></mrow></msub><mo>=</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>0</mn></mrow><mrow><mi>N</mi><mo>−</mo><mn>1</mn></mrow></munderover><msub><mi>A</mi><mrow><mi>i</mi><mi>k</mi></mrow></msub><msub><mi>B</mi><mrow><mi>k</mi><mi>j</mi></mrow></msub></math>
</div>

A CPU can execute these operations using scalar and SIMD instructions. GPUs, NPUs and TPUs can execute large numbers of these operations simultaneously using parallel computation units.

NPUs and TPUs can additionally improve efficiency through dedicated matrix computation hardware, optimized data movement, on-chip memory and reduced-precision arithmetic.

## 9. Which processor should be used for different AI workloads?

| AI workload | Suitable processor |
|---|---|
| General application control | CPU |
| Small AI model inference | CPU / DSP |
| Deep learning model training | GPU / Cloud TPU |
| Real-time audio processing | DSP |
| Keyword and wake-word detection | DSP / NPU |
| Smartphone face recognition | NPU |
| Real-time object detection | GPU / NPU |
| Battery-powered AI devices | NPU / DSP |
| Large Language Model training | GPU / Cloud TPU |
| On-device generative AI | GPU / NPU |
| Industrial sensor anomaly detection | CPU / DSP / NPU |
| Autonomous driving | CPU + GPU + DSP + NPU |

## 10. Important AI hardware performance metrics

| Metric | Description |
|---|---|
| FLOPS | Floating-point operations per second |
| TOPS | Trillion operations per second |
| MAC/s | Multiply-Accumulate operations per second |
| TOPS/W | Computational performance per watt |
| Latency | Time required to complete one inference |
| Throughput | Number of inferences processed per second |
| Memory bandwidth | Rate of data transfer between memory and processor |
| Operator support | Types of neural network operations supported by hardware |

**Higher TOPS does not necessarily mean better AI performance.** Actual performance also depends on memory bandwidth, hardware utilization, model architecture, numerical precision, runtime efficiency and supported operators.

## Conclusion

- **CPU:** General-purpose computing, control and flexible execution.
- **GPU:** Highly parallel computing for AI training and inference.
- **DSP:** Efficient real-time signal processing and low-power AI.
- **NPU:** Dedicated neural network acceleration with high energy efficiency.
- **TPU:** Google's specialized accelerator for tensor and matrix computations.

Modern Embedded AI systems use heterogeneous computing to combine these processors and achieve the best balance between **performance, latency, power consumption and flexibility.**
