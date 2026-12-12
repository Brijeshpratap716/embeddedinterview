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

### How to Make simple Embedded AI project for Learning basics, Tell all in Steps. {M}

## How to make a simple Embedded AI project for learning basics — Step-by-Step Guide

One of the best ways to learn Embedded AI is to build a **Motion Detection System using ESP32, MPU6050 and Machine Learning**.

In this project, an embedded device will learn to classify its motion into two categories:

- **Stationary:** Device is not moving.
- **Moving:** Device is being moved or shaken.

Instead of manually programming a motion threshold, we will train a machine learning model using actual sensor data and deploy the trained model on an ESP32.

This project does not require cloud computing, a GPU, an NPU or an internet connection during inference.

## 1. What will you learn from this project?

| Concept | Practical implementation |
|---|---|
| Embedded programming | ESP32 firmware development |
| Sensor interfacing | MPU6050 accelerometer and gyroscope |
| Communication protocol | I2C |
| Data collection | Collect sensor data through UART |
| Data preprocessing | Extract useful features |
| Machine learning | Train a classification model |
| Model evaluation | Measure prediction accuracy |
| Model conversion | Convert trained model into C parameters |
| Model deployment | Execute inference on ESP32 |
| Debugging | Validate hardware and AI predictions |

## 2. Hardware required

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 160" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Illustrations of ESP32 development board, MPU6050 sensor and jumper wires"><rect x="28" y="10" width="78" height="110" rx="7" fill="#334155" fill-opacity="1" stroke="#334155"/><rect x="39" y="20" width="56" height="37" rx="3" fill="#cbd5e1" fill-opacity="1" stroke="#cbd5e1"/><text x="67" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">ESP32</text><rect x="53" y="99" width="28" height="20" rx="2" fill="#cbd5e1" fill-opacity="1" stroke="#cbd5e1"/><circle cx="32" cy="24" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="24" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="31" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="31" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="38" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="38" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="45" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="45" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="52" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="52" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="59" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="59" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="66" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="66" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="73" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="73" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="80" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="80" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="87" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="87" r="1.6" fill="#e2e8f0"/><circle cx="32" cy="94" r="1.6" fill="#e2e8f0"/><circle cx="102" cy="94" r="1.6" fill="#e2e8f0"/><rect x="138" y="38" width="74" height="63" rx="5" fill="#164e89" fill-opacity="1" stroke="#164e89"/><rect x="162" y="60" width="27" height="27" rx="2" fill="#111827" fill-opacity="1" stroke="#111827"/><circle cx="145" cy="46" r="2" fill="#cbd5e1"/><circle cx="153.5" cy="46" r="2" fill="#cbd5e1"/><circle cx="162" cy="46" r="2" fill="#cbd5e1"/><circle cx="170.5" cy="46" r="2" fill="#cbd5e1"/><circle cx="179" cy="46" r="2" fill="#cbd5e1"/><circle cx="187.5" cy="46" r="2" fill="#cbd5e1"/><circle cx="196" cy="46" r="2" fill="#cbd5e1"/><circle cx="204.5" cy="46" r="2" fill="#cbd5e1"/><path d="M240 36 C225 95 314 105 305 37" stroke="#ef4444" fill="none" stroke-width="3"/><rect x="237" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><rect x="302" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><path d="M248 36 C233 95 320 105 311 37" stroke="#16a34a" fill="none" stroke-width="3"/><rect x="245" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><rect x="308" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><path d="M256 36 C241 95 326 105 317 37" stroke="#d97706" fill="none" stroke-width="3"/><rect x="253" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><rect x="314" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><path d="M264 36 C249 95 332 105 323 37" stroke="#3b82f6" fill="none" stroke-width="3"/><rect x="261" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><rect x="320" y="28" width="6" height="13" rx="1" fill="#334155" fill-opacity="1" stroke="#334155"/><text x="67" y="140" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">ESP32</text><text x="175" y="140" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">MPU6050</text><text x="280" y="140" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Jumper wires</text></svg>

**ESP32 Development Board**

Microcontroller responsible for sensor communication and AI inference.

**MPU6050 Sensor**

Provides three-axis acceleration and angular velocity data.

**Jumper wires**

Required for connecting the sensor to ESP32.

A USB data cable and a computer are also required.

## 3. Complete project architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 470" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Complete model training and inference architecture"><rect x="5" y="5" width="340" height="215" rx="8" fill="#3b82f6" fill-opacity=".04" stroke="#3b82f6"/><text x="175" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">MODEL TRAINING — COMPUTER</text><rect x="35" y="37" width="280" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="54" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Collect Sensor Data</text><text x="175" y="69" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">ESP32 + MPU6050</text><path d="M175 80 v16 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><rect x="35" y="96" width="280" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="113" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Prepare Dataset</text><text x="175" y="128" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Extract features and assign labels</text><path d="M175 139 v16 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><rect x="35" y="155" width="280" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="172" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Train and Test AI Model</text><text x="175" y="187" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Python + Scikit-learn</text><path d="M175 198 V237 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><rect x="65" y="239" width="220" height="30" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="175" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="currentColor">Export Model → model.h</text><path d="M175 269 V290" stroke="currentColor" fill="none" /><rect x="5" y="285" width="340" height="180" rx="8" fill="#0d9488" fill-opacity=".04" stroke="#0d9488"/><text x="175" y="304" text-anchor="middle" font-size="11" font-weight="700" fill="#0d9488">MODEL INFERENCE — ESP32</text><rect x="35" y="315" width="280" height="29" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="333" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Read live sensor data</text><path d="M175 344 v8" stroke="currentColor" fill="none" /><rect x="35" y="352" width="280" height="29" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="370" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Extract features</text><path d="M175 381 v8" stroke="currentColor" fill="none" /><rect x="35" y="389" width="280" height="29" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="407" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Execute trained AI model</text><path d="M175 418 v8" stroke="currentColor" fill="none" /><path d="M175 426 H100 V436 M175 426 H250 V436" stroke="currentColor" fill="none" /><rect x="35" y="436" width="130" height="23" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><rect x="185" y="436" width="130" height="23" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="100" y="451" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">STATIONARY</text><text x="250" y="451" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">MOVING</text></svg>

There are two major phases:

**Training:** The computer learns patterns from previously collected sensor data.

**Inference:** The ESP32 uses the trained model to classify new sensor data in real time.

---

## Step 1: Connect MPU6050 to ESP32

The MPU6050 communicates with the ESP32 using the I2C protocol.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 220" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="ESP32 to MPU6050 I2C wiring"><rect x="10" y="15" width="100" height="190" rx="7" fill="#334155" fill-opacity="1" stroke="#334155"/><rect x="27" y="30" width="66" height="45" rx="3" fill="#cbd5e1" fill-opacity="1" stroke="#cbd5e1"/><text x="60" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">ESP32</text><text x="60" y="62" text-anchor="middle" font-size="9" font-weight="400" fill="#1e293b">DevKit</text><rect x="40" y="185" width="40" height="23" rx="3" fill="#cbd5e1" fill-opacity="1" stroke="#cbd5e1"/><rect x="240" y="15" width="100" height="190" rx="7" fill="#164e89" fill-opacity="1" stroke="#164e89"/><text x="290" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="white">MPU6050</text><rect x="272" y="150" width="38" height="38" rx="3" fill="#111827" fill-opacity="1" stroke="#111827"/><text x="99" y="95" text-anchor="end" font-size="10" fill="white">3V3</text><circle cx="110" cy="91" r="3.5" fill="#e2e8f0"/><path d="M114 91 H236" stroke="#ef4444" fill="none" stroke-width="2.5"/><circle cx="240" cy="91" r="3.5" fill="#e2e8f0"/><text x="250" y="95" font-size="10" fill="white">VCC</text><text x="99" y="121" text-anchor="end" font-size="10" fill="white">GND</text><circle cx="110" cy="117" r="3.5" fill="#e2e8f0"/><path d="M114 117 H236" stroke="#9ca3af" fill="none" stroke-width="2.5"/><circle cx="240" cy="117" r="3.5" fill="#e2e8f0"/><text x="250" y="121" font-size="10" fill="white">GND</text><text x="99" y="147" text-anchor="end" font-size="10" fill="white">GPIO21</text><circle cx="110" cy="143" r="3.5" fill="#e2e8f0"/><path d="M114 143 H236" stroke="#16a34a" fill="none" stroke-width="2.5"/><circle cx="240" cy="143" r="3.5" fill="#e2e8f0"/><text x="250" y="147" font-size="10" fill="white">SDA</text><text x="99" y="173" text-anchor="end" font-size="10" fill="white">GPIO22</text><circle cx="110" cy="169" r="3.5" fill="#e2e8f0"/><path d="M114 169 H236" stroke="#d97706" fill="none" stroke-width="2.5"/><circle cx="240" cy="169" r="3.5" fill="#e2e8f0"/><text x="250" y="173" font-size="10" fill="white">SCL</text></svg>

| MPU6050 Pin | ESP32 Pin | Purpose |
|---|---|---|
| VCC | 3.3V | Power supply |
| GND | GND | Ground |
| SDA | GPIO 21 | I2C data |
| SCL | GPIO 22 | I2C clock |

GPIO21 and GPIO22 are the default I2C pins on the generic classic ESP32. Other ESP32 variants may use different pins. Use a 3.3V-compatible MPU6050 breakout board. [ESP32 I2C documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/i2c.html)

## Step 2: Install the required software

#### Install Arduino IDE

Download [Arduino IDE](https://www.arduino.cc/en/software).

Install the ESP32 board package using Boards Manager and select the appropriate ESP32 development board.

Using the Arduino Library Manager, install:

- Adafruit MPU6050
- Adafruit Unified Sensor
- Adafruit BusIO

These libraries provide APIs for communicating with the MPU6050 sensor. [Adafruit MPU6050 library](https://github.com/adafruit/Adafruit_MPU6050)

#### Install Python libraries

Install Python from [python.org](https://www.python.org/downloads/).

Run the following command:

```bash
pip install numpy pandas scikit-learn pyserial
```

| Library | Purpose |
|---|---|
| NumPy | Mathematical operations |
| Pandas | Dataset handling |
| Scikit-learn | Machine learning model training |
| PySerial | Read ESP32 serial data |

## Step 3: Understand the sensor data

MPU6050 contains a three-axis accelerometer and a three-axis gyroscope.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 170" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Three-axis motion sensor"><path d="M35 105 L100 70 L157 101 L91 137 Z" fill="#2563eb" fill-opacity=".13" stroke="#2563eb"/><path d="M35 105 V120 L91 152 V137 M91 152 L157 116 V101" fill="#2563eb" fill-opacity=".08" stroke="#2563eb"/><path d="M70 104 L100 88 L126 103 L96 120 Z" fill="#334155" stroke="#64748b"/><circle cx="96" cy="104" r="3" fill="currentColor"/><path d="M96 104 L161 139 m-10 -2 l10 2 -5 -9" stroke="#ef4444" fill="none" stroke-width="2"/><path d="M96 104 L26 143 m9 -1 l-9 1 5 -9" stroke="#16a34a" fill="none" stroke-width="2"/><path d="M96 104 V18 m-5 8 l5 -8 l5 8" stroke="#3b82f6" fill="none" stroke-width="2"/><text x="166" y="148" text-anchor="middle" font-size="13" font-weight="400" fill="#ef4444">X</text><text x="13" y="151" text-anchor="middle" font-size="13" font-weight="400" fill="#16a34a">Y</text><text x="102" y="19" text-anchor="middle" font-size="13" font-weight="400" fill="#3b82f6">Z</text></svg>

**Accelerometer:** Measures acceleration along X, Y and Z axes.

**Gyroscope:** Measures angular velocity around X, Y and Z axes.

Example sensor readings when stationary:

| Parameter | Example value |
|---|---:|
| Acceleration X | 0.12 m/s² |
| Acceleration Y | 0.08 m/s² |
| Acceleration Z | 9.81 m/s² |
| Gyroscope X | 0.01 rad/s |
| Gyroscope Y | 0.02 rad/s |
| Gyroscope Z | 0.01 rad/s |

Even when the sensor is stationary, the accelerometer measures gravity.

The Adafruit MPU6050 library provides acceleration in m/s² and angular velocity in radians per second. [Adafruit Unified Sensor](https://github.com/adafruit/Adafruit_Sensor)

## Step 4: Feature extraction

Instead of directly feeding hundreds of raw sensor readings into the AI model, we will calculate two useful features from a window of 25 sensor samples.

#### Feature 1: Standard deviation of acceleration magnitude

First, calculate the acceleration magnitude:

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>A</mi><mo>=</mo><msqrt><msup><msub><mi>a</mi><mi>x</mi></msub><mn>2</mn></msup><mo>+</mo><msup><msub><mi>a</mi><mi>y</mi></msub><mn>2</mn></msup><mo>+</mo><msup><msub><mi>a</mi><mi>z</mi></msub><mn>2</mn></msup></msqrt></math></p>

Then calculate its standard deviation across the sample window:

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>σ</mi><mi>A</mi></msub><mo>=</mo><msqrt><mfrac><mrow><mn>1</mn></mrow><mrow><mi>N</mi></mrow></mfrac><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>N</mi></munderover><msup><mrow><mo>(</mo><msub><mi>A</mi><mi>i</mi></msub><mo>−</mo><mover><mi>A</mi><mo>¯</mo></mover><mo>)</mo></mrow><mn>2</mn></msup></msqrt></math></p>

When the device is stationary, this value is generally small. When the device is shaken, this value usually increases.

#### Feature 2: Average gyroscope magnitude

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>G</mi><mo>=</mo><msqrt><msup><msub><mi>g</mi><mi>x</mi></msub><mn>2</mn></msup><mo>+</mo><msup><msub><mi>g</mi><mi>y</mi></msub><mn>2</mn></msup><mo>+</mo><msup><msub><mi>g</mi><mi>z</mi></msub><mn>2</mn></msup></msqrt></math></p>

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>G</mi><mi>avg</mi></msub><mo>=</mo><mfrac><mrow><mn>1</mn></mrow><mrow><mi>N</mi></mrow></mfrac><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>N</mi></munderover><msub><mi>G</mi><mi>i</mi></msub></math></p>

This feature helps detect rotational movement.

**Example acceleration magnitude over time**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 205" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Illustrative acceleration magnitude over time"><text x="31" y="14" font-size="11" fill="#3b82f6" font-weight="600">Stationary</text><path d="M30 25 V88 H330" stroke="currentColor" fill="none" opacity=".3"/><path d="M30 58 H330" stroke="#94a3b8" fill="none" stroke-dasharray="4 3" opacity=".6"/><polyline points="30,57.62 45.7,57.93 61.4,57.465 77.1,57.62 92.8,57.31 108.5,57.775 124.19999999999999,57.62 139.89999999999998,57.93 155.6,57.465 171.29999999999998,57.62 187,57.465 202.7,57.775 218.39999999999998,57.31 234.1,57.62 249.79999999999998,57.93 265.5,57.465 281.2,57.62 296.9,57.775 312.59999999999997,57.465 328.3,57.62" stroke="#3b82f6" stroke-width="1.8" fill="none"/><text x="31" y="112" font-size="11" fill="#0d9488" font-weight="600">Moving / Shaking</text><path d="M30 123 V186 H330" stroke="currentColor" fill="none" opacity=".3"/><path d="M30 156 H330" stroke="#94a3b8" fill="none" stroke-dasharray="4 3" opacity=".6"/><polyline points="30,158.1 45.7,148.8 61.4,161.2 77.1,139.5 92.8,167.4 108.5,151.9 124.19999999999999,133.3 139.89999999999998,164.3 155.6,145.7 171.29999999999998,158.1 187,170.5 202.7,142.6 218.39999999999998,161.2 234.1,136.4 249.79999999999998,164.3 265.5,151.9 281.2,139.5 296.9,167.4 312.59999999999997,148.8 328.3,155" stroke="#0d9488" stroke-width="1.8" fill="none"/><text x="180" y="201" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Time →</text></svg>

*Illustrative sensor readings. Moving conditions generally exhibit greater variation.*

These two features become the inputs to our machine learning model.

## Step 5: Write ESP32 firmware for data collection

Create an Arduino project named `EmbeddedAI`.

Create a file named `EmbeddedAI.ino`.

```cpp
#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>
#include <math.h>

// 1 = Collect training data
// 0 = Execute AI inference
#define COLLECT_DATA 1

#if !COLLECT_DATA
#include "model.h"
#endif

#define NUM_SAMPLES 25

Adafruit_MPU6050 mpu;

void setup()
{
    Serial.begin(115200);

    // Initialize I2C
    Wire.begin(21, 22);

    // Initialize MPU6050
    if (!mpu.begin()) {
        Serial.println("MPU6050 not found");

        while (1)
            delay(1000);
    }

    mpu.setAccelerometerRange(MPU6050_RANGE_8_G);
    mpu.setGyroRange(MPU6050_RANGE_500_DEG);
    mpu.setFilterBandwidth(MPU6050_BAND_10_HZ);
}

bool extract_features(float *accel_std,
                      float *gyro_mean)
{
    float sum = 0;
    float sum_sq = 0;
    float gyro_sum = 0;

    for (int i = 0; i < NUM_SAMPLES; i++) {
        sensors_event_t a, g, temp;

        // Read accelerometer and gyroscope
        if (!mpu.getEvent(&a, &g, &temp))
            return false;

        // Acceleration magnitude
        float acc = sqrtf(
            a.acceleration.x * a.acceleration.x +
            a.acceleration.y * a.acceleration.y +
            a.acceleration.z * a.acceleration.z
        );

        // Gyroscope magnitude
        float gyro = sqrtf(
            g.gyro.x * g.gyro.x +
            g.gyro.y * g.gyro.y +
            g.gyro.z * g.gyro.z
        );

        sum += acc;
        sum_sq += acc * acc;
        gyro_sum += gyro;

        delay(40);
    }

    // Calculate acceleration standard deviation
    float mean = sum / NUM_SAMPLES;

    float variance =
        (sum_sq / NUM_SAMPLES) - (mean * mean);

    *accel_std = sqrtf(fmaxf(variance, 0.0f));

    // Calculate average gyroscope magnitude
    *gyro_mean = gyro_sum / NUM_SAMPLES;

    return true;
}

void loop()
{
    float accel_std;
    float gyro_mean;

    if (!extract_features(&accel_std, &gyro_mean)) {
        delay(100);
        return;
    }

#if COLLECT_DATA

    // Send features to computer through UART
    Serial.print(accel_std, 6);
    Serial.print(",");
    Serial.println(gyro_mean, 6);

#else

    // Execute trained model
    float score = MODEL_W1 * accel_std +
                  MODEL_W2 * gyro_mean +
                  MODEL_BIAS;

    if (score > 0)
        Serial.println("MOVING");
    else
        Serial.println("STATIONARY");

#endif
}
```

The ESP32 collects approximately 25 samples per second and generates one feature window roughly every second.

**Time complexity:** O(N), where N is the number of sensor samples.

**Auxiliary space complexity:** O(1), because we maintain running sums instead of storing every sample.

Upload the firmware and open Serial Monitor at 115200 baud.

Example output:

```text
0.021400,0.013200
0.034200,0.018600
0.018100,0.009400
0.823100,1.215400
2.451200,2.812300
```

Each row contains:

```text
acceleration_standard_deviation,gyroscope_mean
```

## Step 6: Collect training and testing datasets

Machine learning models require labeled data.

For this project:

| Label | Meaning |
|---|---|
| 0 | Stationary |
| 1 | Moving |

Create a Python file named `collect_data.py`.

```python
import serial
import csv
import sys
import time
import math
from pathlib import Path

# Arguments: port, filename, label, sample count
port = sys.argv[1]
filename = sys.argv[2]
label = int(sys.argv[3])
count = int(sys.argv[4])

new_file = (
    not Path(filename).exists()
    or Path(filename).stat().st_size == 0
)

with serial.Serial(port, 115200, timeout=3) as ser:

    # Allow ESP32 to initialize
    time.sleep(3)

    ser.reset_input_buffer()

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        if new_file:
            writer.writerow([
                "accel_std",
                "gyro_mean",
                "label"
            ])

        collected = 0

        while collected < count:
            line = ser.readline().decode(
                errors="ignore"
            ).strip()

            try:
                a, g = map(float, line.split(","))

                if not all(map(math.isfinite, [a, g])):
                    continue

                writer.writerow([a, g, label])

                collected += 1

                print(f"{collected}/{count}: {a}, {g}")

            except ValueError:
                continue

print("Data collection completed")
```

Close the Arduino Serial Monitor before executing the Python script.

#### Collect stationary data

Keep the sensor stationary and run:

```bash
python collect_data.py COM3 train.csv 0 100
```

#### Collect moving data

Move or shake the sensor gently and run:

```bash
python collect_data.py COM3 train.csv 1 100
```

#### Collect separate testing data

Repeat the experiment in a separate session:

```bash
python collect_data.py COM3 test.csv 0 30
```

```bash
python collect_data.py COM3 test.csv 1 30
```

Replace `COM3` with the actual serial port. On Linux, it may be `/dev/ttyUSB0` or `/dev/ttyACM0`.

The dataset will look similar to this:

| accel_std | gyro_mean | label |
|---:|---:|---:|
| 0.0214 | 0.0132 | 0 |
| 0.0342 | 0.0186 | 0 |
| 0.0181 | 0.0094 | 0 |
| 0.8231 | 1.2154 | 1 |
| 2.4512 | 2.8123 | 1 |
| 1.6532 | 1.7345 | 1 |

These values are illustrative. The actual values will come from the sensor.

Collect data in different orientations, with different movements and at different speeds to improve model generalization.

## Step 7: Understand the machine learning model

For this beginner project, we will use **Logistic Regression**, a supervised machine learning algorithm used for classification.

It is selected because it is lightweight and can be implemented easily on a microcontroller without an external AI inference framework.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 195" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Two inputs, linear classifier, prediction"><rect x="5" y="29" width="110" height="42" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="60" y="46" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Acceleration</text><text x="60" y="59" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Std. Deviation</text><rect x="5" y="110" width="110" height="42" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="60" y="127" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Gyroscope</text><text x="60" y="140" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Mean</text><path d="M115 50 L150 85 M115 131 L150 95" stroke="currentColor" fill="none" /><text x="128" y="62" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">W₁</text><text x="128" y="125" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">W₂</text><circle cx="183" cy="90" r="33" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="183" y="87" text-anchor="middle" font-size="14" font-weight="700" fill="currentColor">Σ + b</text><text x="183" y="102" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Score</text><path d="M216 90 H238 V50 H249 M238 90 V131 H249" stroke="currentColor" fill="none" /><rect x="249" y="29" width="87" height="42" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="292" y="46" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Stationary</text><text x="292" y="59" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0</text><rect x="249" y="110" width="87" height="42" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="292" y="127" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Moving</text><text x="292" y="140" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">1</text><text x="170" y="183" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Two inputs → Linear classifier → Prediction</text></svg>

The model calculates a weighted sum:

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>z</mi><mo>=</mo><msub><mi>W</mi><mi>1</mi></msub><msub><mi>X</mi><mi>1</mi></msub><mo>+</mo><msub><mi>W</mi><mi>2</mi></msub><msub><mi>X</mi><mi>2</mi></msub><mo>+</mo><mi>B</mi></math></p>

Where:

- X₁ = Acceleration standard deviation.
- X₂ = Average gyroscope magnitude.
- W₁, W₂ = Weights learned during training.
- B = Bias learned during training.

Logistic regression uses the sigmoid function to calculate probability:

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>P</mi><mo>=</mo><mfrac><mrow><mn>1</mn></mrow><mrow><mn>1</mn><mo>+</mo><msup><mi>e</mi><mrow><mo>−</mo><mi>z</mi></mrow></msup></mrow></mfrac></math></p>

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 220" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Sigmoid function"><path d="M40 180 H325" stroke="currentColor" fill="none" opacity=".12"/><text x="32" y="184" font-size="10" text-anchor="end" fill="currentColor">0</text><path d="M40 141.25 H325" stroke="currentColor" fill="none" opacity=".12"/><text x="32" y="145.25" font-size="10" text-anchor="end" fill="currentColor">0.25</text><path d="M40 102.5 H325" stroke="currentColor" fill="none" opacity=".12"/><text x="32" y="106.5" font-size="10" text-anchor="end" fill="currentColor">0.5</text><path d="M40 63.75 H325" stroke="currentColor" fill="none" opacity=".12"/><text x="32" y="67.75" font-size="10" text-anchor="end" fill="currentColor">0.75</text><path d="M40 25 H325" stroke="currentColor" fill="none" opacity=".12"/><text x="32" y="29" font-size="10" text-anchor="end" fill="currentColor">1</text><rect x="40" y="25" width="142.5" height="155" rx="0" fill="#3b82f6" fill-opacity=".04" stroke="#3b82f6"/><rect x="182.5" y="25" width="142.5" height="155" rx="0" fill="#0d9488" fill-opacity=".05" stroke="#0d9488"/><path d="M40 20 V180 H325" stroke="currentColor" fill="none" /><path d="M40 102.5 H325 M182.5 25 V180" stroke="#94a3b8" fill="none" stroke-dasharray="4 4"/><polyline points="40,179.6167434107216 42.85,179.56801558604846 45.7,179.51311194085145 48.55,179.4512550157533 51.4,179.38157090190592 54.25,179.30307766005413 57.1,179.21467245331274 59.95,179.1151172795614 62.8,179.0030231876276 65.65,178.87683286264613 68.5,178.73480147126023 71.35,178.57497566807035 74.2,178.39517068268077 77.05000000000001,178.19294543400088 79.9,177.96557565774907 82.75,177.71002508754268 85.6,177.42291480327836 88.45,177.10049095707504 91.30000000000001,176.7385912118274 94.15,176.3326103859035 97,175.8774659955858 99.85,175.3675646304364 102.7,174.79677039137022 105.55,174.1583769711661 108.4,173.44508536448475 111.25,172.64898965747716 114.10000000000001,171.76157385830012 116.95,170.77372327364228 119.8,169.67575448586095 122.65,168.45746849926564 125.5,167.10823204344203 128.35000000000002,165.61709226684067 131.2,163.97293002397132 134.05,162.16465653293977 136.9,160.1814572205424 139.75,158.0130849404244 142.60000000000002,155.6502023227548 145.45,153.08476971205423 148.3,150.31047097297255 151.15,147.3231645109492 154,144.12134144234773 156.85000000000002,140.70656741733762 159.7,137.08387979428042 162.55,133.26210848039352 165.4,129.2540876455029 168.25,125.07672746499831 171.1,120.75092058923362 173.95000000000002,116.30126727909311 176.8,111.75561563641492 179.65,107.14442802350862 182.5,102.5 185.35,97.85557197649138 188.20000000000002,93.24438436358508 191.05,88.69873272090693 193.9,84.24907941076643 196.75,79.92327253500171 199.6,75.74591235449714 202.45000000000002,71.73789151960649 205.3,67.91612020571957 208.15,64.29343258266238 211,60.87865855765227 213.85,57.67683548905083 216.70000000000002,54.689529027027476 219.55,51.915230287945775 222.4,49.34979767724519 225.25,46.98691505957561 228.1,44.8185427794576 230.95000000000002,42.83534346706023 233.8,41.027069976028685 236.65,39.38290773315936 239.5,37.89176795655797 242.35,36.542531500734356 245.20000000000002,35.32424551413905 248.05,34.22627672635775 250.9,33.238426141699875 253.75,32.35101034252284 256.6,31.554914635515246 259.45000000000005,30.841623028833908 262.3,30.203229608629783 265.15,29.63243536956361 268,29.122534004414206 270.85,28.667389614096493 273.70000000000005,28.261408788172588 276.55,27.89950904292496 279.4,27.57708519672164 282.25,27.289974912457325 285.1,27.03442434225093 287.95000000000005,26.807054565999124 290.8,26.60482931731923 293.65,26.42502433192965 296.5,26.265198528739774 299.35,26.123167137353875 302.2,25.996976812372395 305.05,25.88488272043864 307.90000000000003,25.785327546687256 310.75,25.69692233994587 313.6,25.618429098094083 316.45,25.548744984246724 319.3,25.486888059148555 322.15000000000003,25.43198441395154 325,25.383256589278375" stroke="#0d9488" stroke-width="2.8" fill="none"/><text x="40" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">-6</text><text x="87.5" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">-4</text><text x="135" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">-2</text><text x="182.5" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0</text><text x="230" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">2</text><text x="277.5" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">4</text><text x="325" y="195" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">6</text><text x="12" y="102" transform="rotate(-90 12 102)" text-anchor="middle" font-size="10" fill="currentColor">Probability</text><text x="182" y="213" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Weighted sum (z)</text><text x="104" y="49" text-anchor="middle" font-size="10" font-weight="400" fill="#3b82f6">Stationary</text><text x="252" y="153" text-anchor="middle" font-size="10" font-weight="400" fill="#0d9488">Moving</text></svg>

If the probability is greater than 0.5, classify the device as moving. Otherwise, classify it as stationary.

For binary classification, we can directly compare the weighted sum with zero instead of calculating the sigmoid function. This reduces computation on the ESP32.

## Step 8: Train the AI model using Python

Create a file named `train_model.py`.

```python
import numpy as np
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

# Load training and testing datasets
train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

features = ["accel_std", "gyro_mean"]

# Separate input features and output labels
X_train = train[features].to_numpy()
y_train = train["label"].to_numpy()

X_test = test[features].to_numpy()
y_test = test["label"].to_numpy()

# Normalize input features
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Create machine learning model
model = LogisticRegression(max_iter=1000)

# Train the model
model.fit(X_train_scaled, y_train)

# Test the trained model
predictions = model.predict(X_test_scaled)

print("Accuracy:",
      accuracy_score(y_test, predictions))

print("Classification Report:")
print(classification_report(
    y_test, predictions, zero_division=0
))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("Weights:", model.coef_)
print("Bias:", model.intercept_)

# Combine normalization and model parameters
# to simplify inference on ESP32
weights = model.coef_[0] / scaler.scale_

bias = model.intercept_[0] - np.dot(
    weights, scaler.mean_
)

# Export model parameters into a C header
with open("model.h", "w") as file:
    file.write("#pragma once\n")

    file.write(
        f"#define MODEL_W1 ({weights[0]:.9e}f)\n"
    )

    file.write(
        f"#define MODEL_W2 ({weights[1]:.9e}f)\n"
    )

    file.write(
        f"#define MODEL_BIAS ({bias:.9e}f)\n"
    )

print("Model exported to model.h")
```

Scikit-learn provides the [Logistic Regression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) implementation and [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html) for feature normalization.

Execute the Python program:

```bash
python train_model.py
```

Example output:

```text
Accuracy: 0.95

Confusion Matrix:
[[29  1]
 [ 2 28]]

Model exported to model.h
```

This is an illustrative result, not a measured result from physical hardware.

The model has now learned the relationship between sensor features and motion labels.

## Step 9: Evaluate model accuracy

Suppose the model was tested using 60 samples.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 105" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Example model accuracy: 95 percent, 57 out of 60 correct predictions"><circle cx="274" cy="52" r="40" stroke="#94a3b8" stroke-opacity=".2" stroke-width="10" fill="none"/><circle cx="274" cy="52" r="40" stroke="#0d9488" stroke-width="10" fill="none" stroke-dasharray="238.76 251.33" transform="rotate(-90 274 52)" stroke-linecap="round"/><text x="274" y="57" text-anchor="middle" font-size="19" font-weight="700" fill="currentColor">95%</text><text x="112" y="30" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">Example model accuracy</text><text x="112" y="57" text-anchor="middle" font-size="26" font-weight="700" fill="#0d9488">95%</text><text x="112" y="78" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">57 out of 60 correct predictions</text></svg>

**Confusion matrix**

| Actual ↓ / Predicted → | Stationary | Moving |
|---|---:|---:|
| Stationary | 29 (Correct) | 1 (Incorrect) |
| Moving | 2 (Incorrect) | 28 (Correct) |

*Illustrative model evaluation using an independent testing dataset.*

Accuracy is calculated as:

<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>Accuracy</mi><mo>=</mo><mfrac><mrow><mtext>Correct Predictions</mtext></mrow><mrow><mtext>Total Predictions</mtext></mrow></mfrac><mo>×</mo><mn>100</mn></math></p>
<p style="text-align:center;font-size:1.1em"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>Accuracy</mi><mo>=</mo><mfrac><mrow><mn>57</mn></mrow><mrow><mn>60</mn></mrow></mfrac><mo>×</mo><mn>100</mn><mo>=</mo><mn>95</mn><mo>%</mo></math></p>

If accuracy is low, collect more diverse sensor data, improve feature extraction or train a different model.

## Step 10: Deploy the AI model on ESP32

The Python training program automatically generates a file named `model.h`.

It will contain parameters similar to:

```c
#pragma once

#define MODEL_W1   (4.25f)
#define MODEL_W2   (2.73f)
#define MODEL_BIAS (-1.82f)
```

These are example weights. Always use the actual generated `model.h` file.

Copy this file into the same directory as `EmbeddedAI.ino`.

Change the following line in the Arduino firmware:

```c
#define COLLECT_DATA 1
```

To:

```c
#define COLLECT_DATA 0
```

Recompile and upload the firmware.

The ESP32 now executes the trained machine learning model locally.

The core inference code is simply:

```c
float score = MODEL_W1 * accel_std +
              MODEL_W2 * gyro_mean +
              MODEL_BIAS;

if (score > 0)
    Serial.println("MOVING");
else
    Serial.println("STATIONARY");
```

**Time complexity:** O(1) for model inference.

**Space complexity:** O(1) for model inference.

The model contains only two weights and one bias, representing 12 bytes of parameters if stored as three 32-bit floating-point values. The complete firmware requires additional memory for sensor drivers, libraries, feature extraction and execution.

## Step 11: Test real-time AI inference

Open the Arduino Serial Monitor.

**Serial Monitor — 115200 baud**

*Illustrative output*

```text
00:00:01 STATIONARY
00:00:02 STATIONARY
00:00:03 STATIONARY
00:00:04 MOVING
00:00:05 MOVING
00:00:06 MOVING
00:00:07 STATIONARY
00:00:08 STATIONARY
```

Keep the sensor stationary and observe the output. Then move or rotate the sensor and observe how the prediction changes.

The computer is now only displaying the results. All AI inference is happening on the ESP32.

## Step 12: Understand how inference works

The following interactive example demonstrates how a simple trained model makes decisions.

<section data-motion-ai-simulator style="border:1px solid #94a3b8;border-radius:12px;padding:1em;margin:1em 0">
<h4>Embedded AI inference simulator</h4>
<p>Uses illustrative model weights. Adjust the sensor features to see how the prediction changes.</p>
<p><label>Acceleration standard deviation: <strong data-motion-acc-value>0.05 m/s²</strong><input data-motion-acc type="range" min="0" max="3" step="0.05" value="0.05" style="display:block;width:100%"></label></p>
<p><label>Average gyroscope magnitude: <strong data-motion-gyro-value>0.05 rad/s</strong><input data-motion-gyro type="range" min="0" max="3" step="0.05" value="0.05" style="display:block;width:100%"></label></p>
<p>Model score: <strong data-motion-score>-1.471</strong> &nbsp; Estimated moving probability: <strong data-motion-prob>18.7%</strong></p>
<progress data-motion-bar max="100" value="18.7" style="width:100%"></progress>
<p>Learned decision boundary and current input</p>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 230" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Learned decision boundary and current input"><rect x="45" y="12" width="275" height="180" rx="0" fill="#0d9488" fill-opacity=".09" stroke="#0d9488"/><polygon points="45,192 84.25490196078431,192 45,152" fill="#3b82f6" fill-opacity=".2"/><path d="M45 12 V192 M45 192 H320" stroke="currentColor" fill="none" opacity=".13"/><text x="45" y="207" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0</text><text x="36" y="196" font-size="10" text-anchor="end" fill="currentColor">0</text><path d="M136.66666666666669 12 V192 M45 132 H320" stroke="currentColor" fill="none" opacity=".13"/><text x="136.66666666666669" y="207" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">1</text><text x="36" y="136" font-size="10" text-anchor="end" fill="currentColor">1</text><path d="M228.33333333333334 12 V192 M45 72 H320" stroke="currentColor" fill="none" opacity=".13"/><text x="228.33333333333334" y="207" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">2</text><text x="36" y="76" font-size="10" text-anchor="end" fill="currentColor">2</text><path d="M320 12 V192 M45 12 H320" stroke="currentColor" fill="none" opacity=".13"/><text x="320" y="207" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">3</text><text x="36" y="16" font-size="10" text-anchor="end" fill="currentColor">3</text><path d="M45 12 V192 H320" stroke="currentColor" fill="none" /><path d="M45 152 L84.25490196078431 192" stroke="#d97706" fill="none" stroke-width="2"/><circle data-motion-dot cx="49.583333333333336" cy="189" r="6" fill="#3b82f6" stroke="currentColor" stroke-width="1.5"/><text x="219" y="70" text-anchor="middle" font-size="12" font-weight="400" fill="#0d9488">MOVING</text><text x="180" y="224" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Acceleration standard deviation</text><text x="12" y="102" font-size="10" text-anchor="middle" transform="rotate(-90 12 102)" fill="currentColor">Gyroscope mean</text></svg>
<p>Prediction: <strong data-motion-prediction aria-live="polite">STATIONARY</strong></p>
<button type="button" data-motion-stationary>Simulate stationary</button>
<button type="button" data-motion-moving>Simulate movement</button>
</section>
<script src="/static/embedded-ai-motion.js?v=1" defer></script>

This is the same fundamental process that occurs inside the ESP32 during inference.

## Step 13: Understand training vs inference

| Feature | Training | Inference |
|---|---|---|
| Purpose | Learn patterns | Make predictions |
| Executed on | Computer | ESP32 |
| Input | Labeled sensor dataset | Live sensor data |
| Output | Weights and bias | Predicted class |
| Computational requirement | Relatively high | Very low |
| Model parameters | Updated during training | Fixed during inference |
| Software | Python, Scikit-learn | Embedded C/C++ |
| Frequency | Whenever retraining is needed | Approximately every second |

## Step 14: Complete project directory structure

```text
EmbeddedAI/
│
├── EmbeddedAI.ino
│
├── model.h
│
├── collect_data.py
│
├── train_model.py
│
├── train.csv
│
└── test.csv
```

| File | Purpose |
|---|---|
| EmbeddedAI.ino | ESP32 firmware |
| model.h | Trained AI model parameters |
| collect_data.py | Sensor data collection |
| train_model.py | Model training and conversion |
| train.csv | Training dataset |
| test.csv | Independent testing dataset |

## Step 15: Common problems and debugging

| Problem | Possible solution |
|---|---|
| MPU6050 not detected | Check power, I2C wiring and device address |
| Serial port not opening | Close Serial Monitor and verify COM port |
| Python not receiving data | Verify baud rate and firmware collection mode |
| Model always predicts moving | Check feature values, labels and exported weights |
| Low model accuracy | Collect more diverse training data |
| Incorrect predictions after deployment | Ensure training and inference use identical feature extraction |
| Slow inference | Reduce sample window size or optimize calculations |
| Sensor readings saturating | Select an appropriate accelerometer and gyroscope range |
| High test accuracy but poor real-world results | Collect independent testing data under different conditions |

## Step 16: How to upgrade this project

Once the basic project is working, gradually move towards more advanced Embedded AI concepts.

| Level | Project improvement | Concepts learned |
|---|---|---|
| 1 | Stationary vs moving detection | Basic machine learning |
| 2 | Walking, running and shaking detection | Multiclass classification |
| 3 | Human activity recognition | Feature engineering |
| 4 | Replace Logistic Regression with a neural network | Deep learning |
| 5 | Deploy using TensorFlow Lite Micro | TinyML inference runtime |
| 6 | Implement INT8 quantization | Model optimization |
| 7 | Integrate FreeRTOS tasks | Real-time AI applications |
| 8 | Use STM32 with CMSIS-NN | Optimized ARM inference |
| 9 | Deploy computer vision on Raspberry Pi | Embedded Linux AI |
| 10 | Deploy AI on GPU or NPU | Hardware acceleration |

## Recommended Embedded AI project learning path

1. **Motion detection using ESP32** — Sensor interfacing, data collection and basic ML
2. **Human activity recognition** — Multiclass classification and feature extraction
3. **Keyword recognition using TinyML** — Audio processing and neural networks
4. **Object detection using Raspberry Pi** — Computer vision, Linux and inference engines
5. **AI model quantization and benchmarking** — INT8, FP16, latency and memory optimization
6. **AI inference on NVIDIA Jetson** — GPU acceleration, CUDA and TensorRT
7. **AI accelerator device driver development** — Linux drivers, MMIO, DMA, IOMMU and interrupts

## Conclusion

This simple project demonstrates the complete Embedded AI development lifecycle:

```text
Sensor Data
     ↓
Data Collection
     ↓
Feature Extraction
     ↓
Machine Learning Training
     ↓
Model Evaluation
     ↓
Model Conversion
     ↓
Embedded Deployment
     ↓
Real-Time AI Inference
```

The most important concept is that **AI training can happen on a powerful computer, while inference can happen on a resource-constrained microcontroller.**

A basic machine learning model is sufficient to understand this process. After mastering these fundamentals, engineers can move towards neural networks, TinyML, TensorFlow Lite Micro, model quantization, GPU/NPU acceleration and AI system software development.

The implementation above uses documented sensor and machine learning APIs, but it has not been physically tested on an ESP32 in this demonstration.

### How do you deploy a trained AI model on an embedded device? Explain TensorFlow Lite Micro, ONNX Runtime and TensorRT. {M}

Deploying a trained AI model on an embedded device involves converting, optimizing and integrating the model into embedded software so that the device can perform **AI inference locally using its CPU, GPU, DSP or NPU**.

AI models are typically trained on powerful computers using frameworks such as PyTorch or TensorFlow. The trained model is then optimized according to the embedded device's memory, computational capability, power consumption and latency requirements.

## 1. Complete AI model deployment architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 478" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Complete AI model deployment architecture"><rect x="5" y="5" width="330" height="216" rx="8" fill="#3b82f6" fill-opacity=".04" stroke="#3b82f6"/><text x="170" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#3b82f6">HOST COMPUTER — MODEL DEVELOPMENT</text><rect x="30" y="36" width="280" height="44" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="52" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Train AI Model</text><text x="170" y="66" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">TensorFlow / PyTorch</text><path d="M170 80 v16 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="96" width="280" height="44" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="112" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Convert Model</text><text x="170" y="126" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">TFLite / ONNX</text><path d="M170 140 v16 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="156" width="280" height="44" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="172" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Optimize Model</text><text x="170" y="186" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Quantization, pruning, operator fusion</text><path d="M170 201 V239 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><rect x="67" y="240" width="206" height="28" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="258" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Transfer optimized model</text><path d="M170 268 V291" stroke="currentColor" fill="none" /><rect x="5" y="286" width="330" height="186" rx="8" fill="#0d9488" fill-opacity=".04" stroke="#0d9488"/><text x="170" y="304" text-anchor="middle" font-size="11" font-weight="700" fill="#0d9488">TARGET DEVICE — AI INFERENCE</text><rect x="25" y="315" width="290" height="33" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="328" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Embedded Application</text><text x="170" y="341" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">C / C++ / Python</text><path d="M170 348 v9" stroke="currentColor" fill="none" /><rect x="25" y="357" width="290" height="33" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="370" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Inference Runtime</text><text x="170" y="383" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">TFLite Micro / ONNX Runtime / TensorRT</text><path d="M170 390 v9" stroke="currentColor" fill="none" /><rect x="25" y="399" width="290" height="33" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="412" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Hardware Abstraction / Drivers</text><text x="170" y="425" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Memory, scheduling and acceleration</text><path d="M170 432 v9" stroke="currentColor" fill="none" /><path d="M170 441 H47 V444 M129 441 V444 M211 441 V444 M293 441 V444" stroke="currentColor" fill="none" /><rect x="10" y="444" width="74" height="22" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="47" y="459" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">CPU</text><rect x="92" y="444" width="74" height="22" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="129" y="459" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">GPU</text><rect x="174" y="444" width="74" height="22" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="211" y="459" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">DSP</text><rect x="256" y="444" width="74" height="22" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="293" y="459" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">NPU</text></svg>

The inference runtime acts as a bridge between the trained AI model, the embedded application and the supported processing hardware.

## 2. Step-by-step process of deploying an AI model

| Step | Operation | Description |
|---:|---|---|
| 1 | Model training | Train the model using TensorFlow or PyTorch |
| 2 | Model evaluation | Validate accuracy using independent testing data |
| 3 | Model conversion | Convert into TFLite, ONNX or another supported format |
| 4 | Model optimization | Apply quantization, compression or graph optimization |
| 5 | Runtime selection | Select an inference runtime compatible with target hardware |
| 6 | Cross-compilation | Build the runtime and application for the target architecture, if required |
| 7 | Model integration | Load the model into the embedded application |
| 8 | Memory allocation | Allocate input, output and intermediate tensor buffers |
| 9 | Preprocessing | Convert sensor, image or audio data into model inputs |
| 10 | Inference | Execute the model on the selected processor |
| 11 | Postprocessing | Interpret model output and perform an action |
| 12 | Performance validation | Measure accuracy, latency, memory usage and power consumption |

## 3. TensorFlow Lite Micro (TFLM)

**TensorFlow Lite Micro** is a lightweight machine learning inference framework designed specifically for microcontrollers and resource-constrained embedded devices.

Unlike full TensorFlow, TFLM does not require a full operating system and is designed to operate with limited RAM, flash memory and computational resources. [TFLite Micro documentation](https://github.com/tensorflow/tflite-micro)

#### Supported hardware

- ARM Cortex-M processors.
- STM32 microcontrollers.
- ESP32 microcontrollers.
- Nordic nRF52 series.
- Supported RISC-V microcontrollers.
- Arduino-compatible boards.

#### TensorFlow Lite Micro architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 330" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="TensorFlow Lite Micro architecture"><rect x="60" y="5" width="220" height="34" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="26" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Embedded Application (C++)</text><path d="M170 39 V55" stroke="currentColor" fill="none" /><rect x="60" y="55" width="220" height="34" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="76" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">TFLite Micro Interpreter</text><path d="M170 89 V105 M58 105 H282 M58 105 V116 M170 105 V116 M282 105 V116" stroke="currentColor" fill="none" /><rect x="5" y="116" width="106" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="58" y="133" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Model Loader</text><text x="58" y="147" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">FlatBuffer</text><rect x="117" y="116" width="106" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="133" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Op Resolver</text><text x="170" y="147" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">AI operators</text><rect x="229" y="116" width="106" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="282" y="133" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Memory Planner</text><text x="282" y="147" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Tensor arena</text><path d="M58 159 V171 H282 V159 M170 159 V185" stroke="currentColor" fill="none" /><rect x="20" y="185" width="300" height="38" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="208" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Neural Network Operators</text><path d="M170 223 V237" stroke="currentColor" fill="none" /><rect x="20" y="237" width="300" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="252" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Reference / Optimized Kernels</text><text x="170" y="265" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CMSIS-NN / Vendor-specific kernels</text><path d="M170 275 V289" stroke="currentColor" fill="none" /><rect x="60" y="289" width="220" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="310" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Microcontroller Hardware</text></svg>

#### Important components of TFLite Micro

| Component | Purpose |
|---|---|
| FlatBuffer model | Stores neural network architecture and trained parameters |
| MicroInterpreter | Controls model execution |
| MicroMutableOpResolver | Registers the operators required by the model |
| Tensor Arena | Preallocated memory for inference |
| Memory Planner | Plans and reuses tensor memory |
| Operator Kernels | Implements convolution, pooling, activation and other operations |
| CMSIS-NN | Provides optimized neural network kernels for supported ARM Cortex-M processors |

#### Step 1: Convert the trained model to TFLite

Suppose a neural network has already been trained and saved as `model.keras`.

```python
import tensorflow as tf

# Load trained model
model = tf.keras.models.load_model("model.keras")

# Create TFLite converter
converter = tf.lite.TFLiteConverter.from_keras_model(model)

# Enable model optimization
converter.optimizations = [tf.lite.Optimize.DEFAULT]

# Convert the model
tflite_model = converter.convert()

# Save converted model
with open("model.tflite", "wb") as file:
    file.write(tflite_model)
```

This generates:

```text
model.keras
     |
     v
TFLite Converter
     |
     v
model.tflite
```

For microcontrollers, full integer INT8 quantization is often preferred. It requires a representative calibration dataset and appropriate converter configuration. The default optimization setting alone does not guarantee a fully INT8 model.

#### Step 2: Convert the TFLite model into a C array

Microcontrollers often store the model directly in firmware flash memory.

```bash
xxd -i model.tflite > model_data.h
```

The generated array looks similar to:

```c
unsigned char model_tflite[] = {
    0x20, 0x00, 0x00, 0x00,
    0x54, 0x46, 0x4c, 0x33,
    /* Remaining model data */
};

unsigned int model_tflite_len = 10240;
```

For production firmware, the model array is normally declared `const` and appropriately aligned so that it can remain in flash memory, depending on the target platform and linker configuration.

#### Step 3: Allocate tensor memory

```cpp
constexpr int kTensorArenaSize = 32 * 1024;

alignas(16) static uint8_t tensor_arena[kTensorArenaSize];
```

The tensor arena is a preallocated memory region used to store input, output and intermediate tensors, scratch buffers and runtime metadata.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 227" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Microcontroller memory layout"><text x="170" y="16" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Microcontroller Memory Layout</text><rect x="8" y="30" width="150" height="175" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="182" y="30" width="150" height="175" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="83" y="48" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Flash Memory</text><text x="257" y="48" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">RAM</text><rect x="18" y="58" width="130" height="58" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="83" y="91" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Firmware Code</text><rect x="18" y="121" width="130" height="74" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="83" y="162" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">AI Model / Weights</text><rect x="192" y="58" width="130" height="25" rx="5" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="257" y="74.5" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Stack / Globals</text><rect x="192" y="88" width="130" height="107" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257" y="102" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Tensor Arena</text><rect x="199" y="108" width="116" height="17" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257" y="120" text-anchor="middle" font-size="8.7" font-weight="400" fill="currentColor">Input / Output Tensors</text><rect x="199" y="128" width="116" height="17" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257" y="140" text-anchor="middle" font-size="8.7" font-weight="400" fill="currentColor">Intermediate Tensors</text><rect x="199" y="148" width="116" height="17" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257" y="160" text-anchor="middle" font-size="8.7" font-weight="400" fill="currentColor">Scratch Buffers</text><rect x="199" y="168" width="116" height="17" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257" y="180" text-anchor="middle" font-size="8.7" font-weight="400" fill="currentColor">Runtime Metadata</text><text x="170" y="220" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Model storage and runtime memory are different.</text></svg>

The tensor arena size depends on the model architecture, tensor dimensions, operator implementations and memory planning.

**Important:** A model size of 20 KB does not necessarily mean that only 20 KB of RAM is required for inference.

#### Step 4: Execute inference on the microcontroller

The following example assumes a floating-point model containing a fully connected operator, two input features and one scalar output.

```cpp
#include <stdint.h>

#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
#include "tensorflow/lite/schema/schema_generated.h"

#include "model_data.h"

constexpr int kTensorArenaSize = 32 * 1024;

alignas(16) static uint8_t tensor_arena[kTensorArenaSize];

int run_inference(float feature1, float feature2,
                  float *result)
{
    // Load model from firmware memory
    const tflite::Model *model =
        tflite::GetModel(model_tflite);

    // Validate model schema
    if (model->version() != TFLITE_SCHEMA_VERSION)
        return -1;

    // Register required neural network operators
    tflite::MicroMutableOpResolver<1> resolver;

    if (resolver.AddFullyConnected() != kTfLiteOk)
        return -1;

    // Create interpreter
    tflite::MicroInterpreter interpreter(
        model,
        resolver,
        tensor_arena,
        kTensorArenaSize
    );

    // Allocate tensor buffers
    if (interpreter.AllocateTensors() != kTfLiteOk)
        return -1;

    TfLiteTensor *input = interpreter.input(0);
    TfLiteTensor *output = interpreter.output(0);

    // Validate expected tensor types and sizes
    if (input->type != kTfLiteFloat32 ||
        output->type != kTfLiteFloat32 ||
        input->bytes != 2 * sizeof(float) ||
        output->bytes != sizeof(float))
        return -1;

    // Populate input tensor
    input->data.f[0] = feature1;
    input->data.f[1] = feature2;

    // Execute neural network
    if (interpreter.Invoke() != kTfLiteOk)
        return -1;

    // Read inference result
    *result = output->data.f[0];

    return 0;
}
```

In a production implementation, the interpreter and tensor allocation should normally be initialized once and reused for subsequent inferences. All operators required by the actual model must be registered.

#### How does TFLite Micro inference work internally?

```text
Application
     |
     v
MicroInterpreter::Invoke()
     |
     v
Execute Neural Network Operators
     |
     +----> Fully Connected
     |
     +----> Convolution
     |
     +----> ReLU
     |
     +----> Softmax
     |
     v
Reference / Optimized Kernels
     |
     v
Microcontroller CPU / Accelerator
     |
     v
Output Tensor
```

#### Advantages and limitations

| Advantages | Limitations |
|---|---|
| Small runtime footprint | Limited operator support |
| Does not require a full OS | Limited by microcontroller memory |
| Predictable memory allocation | Not suitable for most large AI models |
| Low power consumption | Hardware acceleration is platform-dependent |
| Suitable for bare-metal and RTOS | Requires careful memory optimization |

**Applications:** Keyword detection, sensor classification, human activity recognition, predictive maintenance and intelligent IoT devices.

---

## 4. ONNX Runtime (ORT)

**ONNX Runtime** is a cross-platform machine learning inference engine originally developed by Microsoft. It allows trained models to execute on different hardware platforms without requiring the original training framework.

ONNX stands for **Open Neural Network Exchange**.

ONNX is a model representation format, whereas ONNX Runtime is software that executes the model.

#### ONNX Runtime architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 333" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="ONNX Runtime architecture"><rect x="20" y="5" width="300" height="42" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="21" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">PyTorch / TensorFlow / Scikit-learn</text><text x="170" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Model development</text><path d="M170 47 v14 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="61" width="300" height="42" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="77" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">ONNX Model (.onnx)</text><text x="170" y="91" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Portable computation graph</text><path d="M170 103 v14 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="117" width="300" height="42" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="133" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">ONNX Runtime</text><text x="170" y="147" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Model loading and graph optimization</text><path d="M170 159 v14 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="173" width="300" height="42" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="189" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Graph Partitioning</text><text x="170" y="203" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Assign operators to execution providers</text><path d="M170 215 V228 H43 V240 M128 228 V240 M212 228 V240 M297 228 V240" stroke="currentColor" fill="none" /><rect x="3" y="240" width="79" height="34" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="42.5" y="261" text-anchor="middle" font-size="9.5" font-weight="600" fill="currentColor">CPU EP</text><path d="M42.5 274 V288" stroke="currentColor" fill="none" /><rect x="3" y="288" width="79" height="33" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="42.5" y="308" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">CPU</text><rect x="88" y="240" width="79" height="34" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="127.5" y="261" text-anchor="middle" font-size="9.5" font-weight="600" fill="currentColor">CUDA EP</text><path d="M127.5 274 V288" stroke="currentColor" fill="none" /><rect x="88" y="288" width="79" height="33" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="127.5" y="308" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">GPU</text><rect x="173" y="240" width="79" height="34" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="212.5" y="261" text-anchor="middle" font-size="9.5" font-weight="600" fill="currentColor">QNN EP</text><path d="M212.5 274 V288" stroke="currentColor" fill="none" /><rect x="173" y="288" width="79" height="33" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="212.5" y="308" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">NPU / DSP</text><rect x="258" y="240" width="79" height="34" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="297.5" y="261" text-anchor="middle" font-size="9.5" font-weight="600" fill="currentColor">TensorRT EP</text><path d="M297.5 274 V288" stroke="currentColor" fill="none" /><rect x="258" y="288" width="79" height="33" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="297.5" y="308" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">NVIDIA GPU</text></svg>

#### What are Execution Providers?

Execution Providers (EPs) are hardware-specific backends that allow ONNX Runtime to execute supported portions of a model on specialized hardware.

| Execution Provider | Target hardware |
|---|---|
| CPU EP | General-purpose CPUs |
| CUDA EP | NVIDIA GPUs |
| TensorRT EP | NVIDIA AI acceleration |
| QNN EP | Supported Qualcomm hardware |
| OpenVINO EP | Supported Intel hardware |
| XNNPACK EP | Optimized CPU inference |
| CoreML EP | Apple hardware |
| NNAPI EP | Supported Android hardware |

ONNX Runtime partitions the computation graph according to the capabilities of available execution providers. Unsupported operations may fall back to another registered provider, such as the CPU. [Execution Providers documentation](https://onnxruntime.ai/docs/execution-providers/)

#### Supported embedded platforms

- Raspberry Pi.
- NVIDIA Jetson.
- ARM-based Embedded Linux devices.
- x86 industrial computers.
- Android devices.
- Qualcomm-based platforms.
- Supported automotive and robotics platforms.

Availability of individual execution providers depends on the platform, installed runtime build and hardware SDK.

#### Step 1: Export a PyTorch model to ONNX

```python
import torch

# Assume model is an already trained PyTorch model
model.eval()

# Example input: RGB image of 224 x 224 pixels
dummy_input = torch.randn(1, 3, 224, 224)

# Export model to ONNX format
torch.onnx.export(
    model,
    dummy_input,
    "model.onnx",
    input_names=["input"],
    output_names=["output"],
    opset_version=17
)
```

The generated `model.onnx` contains the model graph and trained parameters.

#### Step 2: Install ONNX Runtime

On a supported Embedded Linux platform:

```bash
pip install onnxruntime numpy
```

Hardware-specific builds or cross-compilation may be required for some embedded processors.

#### Step 3: Execute inference

```python
import onnxruntime as ort
import numpy as np

# Load ONNX model
session = ort.InferenceSession(
    "model.onnx",
    providers=["CPUExecutionProvider"]
)

# Get input tensor name
input_name = session.get_inputs()[0].name

# Create example input
input_data = np.random.rand(
    1, 3, 224, 224
).astype(np.float32)

# Execute inference
outputs = session.run(
    None,
    {input_name: input_data}
)

# Display results
print(outputs)
```

This example uses randomly generated input for demonstration. An actual application must perform image preprocessing according to the model's training requirements. [ONNX Runtime documentation](https://onnxruntime.ai/docs/)

#### Step 4: Enable hardware acceleration

On an NVIDIA platform with a compatible ONNX Runtime build:

```python
session = ort.InferenceSession(
    "model.onnx",
    providers=[
        "TensorrtExecutionProvider",
        "CUDAExecutionProvider",
        "CPUExecutionProvider"
    ]
)
```

The priority is:

```text
TensorRT Execution Provider
            |
      Unsupported operators
            |
            v
CUDA Execution Provider
            |
      Unsupported operators
            |
            v
CPU Execution Provider
```

This requires the appropriate TensorRT and CUDA dependencies. [TensorRT Execution Provider documentation](https://onnxruntime.ai/docs/execution-providers/TensorRT-ExecutionProvider.html)

#### Advantages and limitations

| Advantages | Limitations |
|---|---|
| Cross-platform model deployment | Generally larger footprint than TFLite Micro |
| Supports multiple hardware backends | Not intended for typical low-memory MCUs |
| Graph optimization | Hardware-specific dependencies |
| Supports C, C++ and Python APIs | Unsupported operators may require fallback |
| Independent of training framework | Data transfers between providers can introduce overhead |

**Applications:** Computer vision, industrial automation, robotics, smart cameras, automotive systems and Embedded Linux AI applications.

---

## 5. NVIDIA TensorRT

**TensorRT** is NVIDIA's high-performance deep learning inference SDK designed to optimize and execute trained neural networks on supported NVIDIA hardware.

TensorRT focuses on reducing inference latency and increasing throughput through hardware-specific optimizations.

It is commonly used on NVIDIA Jetson platforms, autonomous systems, robotics and GPU-based AI systems.

#### TensorRT architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 434" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="TensorRT architecture"><rect x="20" y="5" width="300" height="32" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="25" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Trained Model (ONNX)</text><path d="M170 37 V53" stroke="currentColor" fill="none" /><rect x="20" y="53" width="300" height="187" rx="7" fill="#16a34a" fill-opacity=".04" stroke="#16a34a"/><text x="170" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="#16a34a">TensorRT Builder</text><rect x="35" y="84" width="270" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="100" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">ONNX Parser</text><rect x="35" y="113" width="270" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="129" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Graph and Layer Fusion</text><rect x="35" y="142" width="270" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="158" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Precision Optimization</text><rect x="35" y="171" width="270" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="187" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Kernel / Tactic Selection</text><rect x="35" y="200" width="270" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="216" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Memory Optimization</text><path d="M170 240 V255" stroke="currentColor" fill="none" /><rect x="30" y="255" width="280" height="35" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="269" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Optimized TensorRT Engine</text><text x="170" y="282" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">.engine / .plan</text><path d="M170 290 V305" stroke="currentColor" fill="none" /><rect x="30" y="305" width="280" height="35" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="326" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Runtime / Execution Context</text><path d="M170 340 V355" stroke="currentColor" fill="none" /><rect x="30" y="355" width="280" height="27" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="372" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">CUDA / GPU Driver</text><path d="M170 382 V397" stroke="currentColor" fill="none" /><rect x="30" y="397" width="280" height="31" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="417" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NVIDIA GPU / Tensor Cores</text></svg>

#### Important components of TensorRT

| Component | Purpose |
|---|---|
| ONNX Parser | Imports the ONNX computation graph |
| Builder | Creates an optimized inference engine |
| Builder Configuration | Controls optimization and build settings |
| Engine | Contains optimized model execution information |
| Runtime | Deserializes the engine |
| Execution Context | Maintains inference execution state |
| CUDA Stream | Enables asynchronous GPU execution |
| Tensor Cores | Accelerate supported matrix operations |

#### How does TensorRT optimize AI models?

**1. Layer fusion**

Multiple neural network operations can be combined to reduce intermediate memory accesses and execution overhead.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 194" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Layer fusion before and after optimization"><text x="80" y="15" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Before Optimization</text><text x="260" y="15" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">After Optimization</text><rect x="5" y="29" width="150" height="35" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="51" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Convolution</text><path d="M80 64 V84" stroke="currentColor" fill="none" /><rect x="5" y="84" width="150" height="35" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="106" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Batch Normalization</text><path d="M80 119 V139" stroke="currentColor" fill="none" /><rect x="5" y="139" width="150" height="35" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="161" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">ReLU</text><path d="M164 101 H183 m-5 -5 l5 5 l-5 5" stroke="currentColor" fill="none" /><rect x="191" y="60" width="144" height="82" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="263" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Fused Operation</text><text x="263" y="101" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Conv + BN + ReLU</text><text x="263" y="122" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Reduced memory traffic</text></svg>

**2. Reduced-precision execution**

TensorRT supports various numerical formats depending on the GPU, model and TensorRT version.

| Precision | Bits per value | Typical purpose |
|---|---:|---|
| FP32 | 32 | Standard floating-point computation |
| FP16 | 16 | Reduced memory and faster supported computation |
| BF16 | 16 | Reduced precision with a wider exponent range |
| INT8 | 8 | Quantized inference |
| FP8 | 8 | Accelerated computation on supported hardware |
| INT4 | 4 | Supported low-precision weight representations |

**3. Kernel selection**

TensorRT evaluates available implementation strategies, known as tactics, and selects suitable ones for the target hardware.

**4. Memory optimization**

TensorRT optimizes intermediate tensor storage, memory reuse and data movement.

#### Step 1: Export the trained model to ONNX

```text
PyTorch / TensorFlow Model
            |
            v
        model.onnx
```

#### Step 2: Build the TensorRT engine

TensorRT provides a command-line utility named `trtexec`.

```bash
trtexec --onnx=model.onnx \
        --saveEngine=model.engine
```

For TensorRT 10.x, FP16 optimization can be enabled on supported hardware using:

```bash
trtexec --onnx=model.onnx \
        --fp16 \
        --saveEngine=model_fp16.engine
```

**Version note:** TensorRT 11.x removed these global precision flags in favor of strongly typed networks. Reduced-precision configuration must follow the installed TensorRT version's requirements. [NVIDIA TensorRT documentation](https://docs.nvidia.com/deeplearning/tensorrt/latest/)

#### Step 3: Execute and benchmark the engine

```bash
trtexec --loadEngine=model.engine
```

The tool reports performance information such as:

- Inference latency.
- Throughput.
- GPU compute time.
- Host-to-device transfer time.
- Device-to-host transfer time.

#### Step 4: Execute inference from a C++ application

A simplified TensorRT execution sequence is:

```cpp
// Load serialized TensorRT engine
// Create TensorRT runtime
// Deserialize engine

// Create execution context
auto *context = engine->createExecutionContext();

// Set device memory addresses
context->setTensorAddress("input", d_input);
context->setTensorAddress("output", d_output);

// Copy input data to GPU memory
cudaMemcpyAsync(
    d_input,
    h_input,
    input_bytes,
    cudaMemcpyHostToDevice,
    stream
);

// Execute inference asynchronously
context->enqueueV3(stream);

// Copy output data back to CPU
cudaMemcpyAsync(
    h_output,
    d_output,
    output_bytes,
    cudaMemcpyDeviceToHost,
    stream
);

// Wait for inference to complete
cudaStreamSynchronize(stream);
```

This is a conceptual code snippet assuming the engine, buffers, tensor names and CUDA stream have already been initialized. Dynamic input shapes, error handling and resource cleanup must also be handled in a complete implementation. [NVIDIA TensorRT documentation](https://docs.nvidia.com/deeplearning/tensorrt/latest/)

#### TensorRT inference execution flow

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 330" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="TensorRT inference execution flow"><rect x="30" y="5" width="280" height="41" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="21" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Embedded Application</text><text x="170" y="35" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CPU</text><path d="M170 46 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="59" width="280" height="41" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="75" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Prepare Input Tensor</text><text x="170" y="89" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Host memory</text><path d="M170 100 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="113" width="280" height="41" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="129" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Transfer Input / Bind GPU Buffer</text><text x="170" y="143" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CUDA</text><path d="M170 154 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="167" width="280" height="41" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="183" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">TensorRT Engine Execution</text><text x="170" y="197" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">GPU / Tensor Cores</text><path d="M170 208 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="221" width="280" height="41" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="237" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Retrieve Output Tensor</text><text x="170" y="251" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">GPU or host memory</text><path d="M170 262 v13 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="30" y="275" width="280" height="41" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="291" text-anchor="middle" font-size="11.5" font-weight="600" fill="currentColor">Postprocessing</text><text x="170" y="305" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CPU or GPU</text></svg>

Unnecessary CPU-to-GPU memory transfers can reduce overall application performance. Therefore, keeping data in accelerator-accessible buffers and using asynchronous execution where appropriate are important optimization techniques.

#### Advantages and limitations

| Advantages | Limitations |
|---|---|
| High inference throughput | Requires supported NVIDIA hardware |
| Low inference latency | CUDA and TensorRT dependencies |
| Hardware-specific optimization | Engine compatibility restrictions |
| Reduced-precision support | Engine generation may take significant time |
| Efficient GPU utilization | Unsupported operators may require plugins or model changes |

**Important:** Serialized TensorRT engines are not universally portable across GPU architectures, operating systems and TensorRT versions. Building the engine on the target platform is often the simplest approach.

**Applications:** Autonomous vehicles, object detection, robotics, video analytics, computer vision and generative AI.

---

## 6. TensorFlow Lite Micro vs ONNX Runtime vs TensorRT

| Feature | TensorFlow Lite Micro | ONNX Runtime | TensorRT |
|---|---|---|---|
| Primary purpose | Microcontroller inference | Cross-platform inference | NVIDIA-optimized inference |
| Target hardware | MCU | CPU, GPU, DSP, NPU | NVIDIA GPU and supported accelerators |
| Operating system | Bare-metal / RTOS | Linux, Android, Windows and others | Supported Linux / Windows platforms |
| Model format | `.tflite` | `.onnx` / `.ort` | `.engine` / `.plan` |
| Memory requirement | Very low | Model-dependent, generally higher | Model and engine-dependent |
| Programming language | C++ | C, C++, Python and others | C++, Python |
| Hardware portability | Across supported MCUs | High | Hardware-specific |
| Memory allocation | Preallocated tensor arena | Runtime memory management | Engine and execution-context buffers |
| Hardware acceleration | CMSIS-NN / vendor kernels | Execution Providers | CUDA / Tensor Cores |
| Typical model size | Small | Small to large | Small to large |
| Example hardware | STM32, ESP32 | Raspberry Pi, Qualcomm platforms | NVIDIA Jetson |
| Best suited for | TinyML | Embedded Linux and cross-platform AI | High-performance GPU inference |

## 7. Memory requirements during AI deployment

The total memory requirement of an AI application is not just the model file size.

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>M</mi><mtext>total</mtext></msub><mo>=</mo><msub><mi>M</mi><mtext>model</mtext></msub><mo>+</mo><msub><mi>M</mi><mtext>activations</mtext></msub><mo>+</mo><msub><mi>M</mi><mtext>runtime</mtext></msub><mo>+</mo><msub><mi>M</mi><mtext>buffers</mtext></msub><mo>+</mo><msub><mi>M</mi><mtext>application</mtext></msub></math></p>

For example, consider a neural network with 1 million parameters.

**Model parameter memory comparison**

*1 million parameters, excluding runtime overhead and intermediate tensors.*

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 152" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Model parameter memory comparison for one million parameters"><text x="27" y="23" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">FP32</text><rect x="54" y="8" width="225" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="54" y="8" width="225" height="24" rx="5" fill="#3b82f6" fill-opacity=".65" stroke="#3b82f6"/><text x="310" y="23" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">4 MB</text><text x="27" y="58" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">FP16</text><rect x="54" y="43" width="225" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="54" y="43" width="112.5" height="24" rx="5" fill="#3b82f6" fill-opacity=".65" stroke="#3b82f6"/><text x="310" y="58" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">2 MB</text><text x="27" y="93" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">INT8</text><rect x="54" y="78" width="225" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="54" y="78" width="56.25" height="24" rx="5" fill="#0d9488" fill-opacity=".65" stroke="#0d9488"/><text x="310" y="93" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">1 MB</text><text x="27" y="128" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">INT4</text><rect x="54" y="113" width="225" height="24" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="54" y="113" width="28.125" height="24" rx="5" fill="#0d9488" fill-opacity=".65" stroke="#0d9488"/><text x="310" y="128" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0.5 MB</text></svg>

INT8 reduces theoretical parameter storage by 75% compared with FP32. However, the actual model file size depends on quantization metadata, padding and whether all parameters are quantized.

## 8. What is model quantization?

Quantization is the process of representing model weights and/or activations using lower-precision numerical formats.

For example, converting FP32 values into INT8 values.

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>q</mi><mo>=</mo><mi>clamp</mi><mo>(</mo><mi>round</mi><mo>(</mo><mfrac><mi>x</mi><mi>S</mi></mfrac><mo>)</mo><mo>+</mo><mi>Z</mi><mo>)</mo></math></p>

Where:

- x = Original floating-point value.
- q = Quantized integer value.
- S = Scale factor.
- Z = Zero point.

During dequantization:

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>x</mi><mo>≈</mo><mi>S</mi><mo>(</mo><mi>q</mi><mo>−</mo><mi>Z</mi><mo>)</mo></math></p>

<section data-ai-deploy-memory style="border:1px solid #94a3b8;border-radius:12px;padding:1em;margin:1em 0">
<h4>AI model memory calculator</h4>
<p>Calculate theoretical parameter storage after precision reduction.</p>
<p><label>Number of model parameters <input data-mem-params type="number" min="0" step="1" value="1000000" style="width:100%"></label></p>
<p>Target numerical precision</p>
<label style="display:block"><input type="radio" name="ai-deploy-precision" data-mem-precision value="32" > FP32 — 32 bits</label>
<label style="display:block"><input type="radio" name="ai-deploy-precision" data-mem-precision value="16" > FP16 — 16 bits</label>
<label style="display:block"><input type="radio" name="ai-deploy-precision" data-mem-precision value="8" checked> INT8 — 8 bits</label>
<label style="display:block"><input type="radio" name="ai-deploy-precision" data-mem-precision value="4" > INT4 — 4 bits</label>
<p>Original FP32 size: <strong data-mem-original>4.000 MB</strong></p>
<p>Optimized size: <strong data-mem-optimized>1.000 MB</strong></p>
<p>Original model</p><progress value="100" max="100" style="width:100%"></progress>
<p>Optimized model</p><progress data-mem-bar value="25" max="100" style="width:100%"></progress>
<p>Theoretical storage reduction: <strong data-mem-reduction>75%</strong></p>
<p>Excludes activation memory, quantization metadata, runtime overhead and alignment.</p>
</section>

#### Benefits of quantization

- Reduced model storage.
- Reduced memory bandwidth requirements.
- Lower power consumption.
- Faster inference on supported hardware.
- Ability to deploy models on resource-constrained devices.

The model must be evaluated after quantization because reduced numerical precision can affect accuracy.

## 9. How does an AI runtime communicate with hardware accelerators?

For a typical accelerator-based Embedded Linux system, the inference runtime communicates with the accelerator through user-space libraries, kernel device drivers and hardware command interfaces.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 425" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="AI runtime and hardware accelerator communication"><rect x="5" y="5" width="330" height="155" rx="7" fill="#3b82f6" fill-opacity=".04" stroke="#3b82f6"/><text x="57" y="22" text-anchor="middle" font-size="10" font-weight="700" fill="#3b82f6">USER SPACE</text><rect x="35" y="30" width="270" height="30" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="49" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">AI Application</text><path d="M170 60 v12" stroke="currentColor" fill="none" /><rect x="35" y="72" width="270" height="30" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="91" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Inference Runtime</text><path d="M170 102 v12" stroke="currentColor" fill="none" /><rect x="35" y="114" width="270" height="30" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="133" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Vendor SDK / User-Space Driver</text><path d="M170 144 v12" stroke="currentColor" fill="none" /><rect x="75" y="169" width="190" height="27" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="186" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">System Calls / IOCTL</text><path d="M170 196 V218" stroke="currentColor" fill="none" /><rect x="5" y="207" width="330" height="113" rx="7" fill="#8b5cf6" fill-opacity=".04" stroke="#8b5cf6"/><text x="64" y="222" text-anchor="middle" font-size="10" font-weight="700" fill="#8b5cf6">KERNEL SPACE</text><rect x="30" y="232" width="280" height="31" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="252" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Accelerator Device Driver</text><path d="M170 263 V277" stroke="currentColor" fill="none" /><rect x="15" y="277" width="70" height="30" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="50" y="296" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DMA</text><rect x="95" y="277" width="70" height="30" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="130" y="296" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">IOMMU</text><rect x="175" y="277" width="70" height="30" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="210" y="296" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">MMIO</text><rect x="255" y="277" width="70" height="30" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="290" y="296" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Interrupts</text><path d="M170 320 V342" stroke="currentColor" fill="none" /><rect x="5" y="335" width="330" height="85" rx="7" fill="#0d9488" fill-opacity=".04" stroke="#0d9488"/><text x="53" y="351" text-anchor="middle" font-size="10" font-weight="700" fill="#0d9488">HARDWARE</text><rect x="20" y="360" width="145" height="43" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="92" y="378" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">GPU / NPU / DSP</text><text x="92" y="391" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Compute engine</text><path d="M165 381 H185 m-4 -4 l4 4 l-4 4" stroke="currentColor" fill="none" /><rect x="185" y="360" width="135" height="43" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="252" y="378" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">System Memory</text><text x="252" y="391" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Weights and tensors</text></svg>

A typical hardware-accelerated inference flow is:

1. The application provides an input tensor to the inference runtime.
2. The runtime prepares hardware-specific commands.
3. User-space software communicates with the kernel driver.
4. The driver prepares and maps input, output and command buffers.
5. The accelerator accesses data using DMA and appropriate address translation.
6. The hardware executes neural network operations.
7. Completion is communicated using interrupts, synchronization objects or polling.
8. The runtime returns the result to the application.

The exact implementation varies across GPU, DSP and NPU architectures.

## 10. Which inference framework should be selected?

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 322" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Selecting an inference framework"><rect x="65" y="5" width="210" height="32" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="25" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Select Target Hardware</text><path d="M170 37 V53" stroke="currentColor" fill="none" /><path d="M170 53 L270 92 L170 131 L70 92 Z" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="89" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Microcontroller?</text><text x="170" y="103" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Limited RAM / Flash</text><path d="M70 92 H42 V153" stroke="currentColor" fill="none" /><text x="48" y="84" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Yes</text><rect x="3" y="153" width="107" height="48" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="56" y="173" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">TFLite Micro</text><text x="56" y="187" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">STM32 / ESP32</text><path d="M170 131 V150" stroke="currentColor" fill="none" /><text x="181" y="145" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">No</text><path d="M225 150 L328 189 L225 228 L122 189 Z" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="225" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">NVIDIA GPU?</text><text x="225" y="199" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Performance priority</text><path d="M328 189 V244 H274 V260 M122 189 V244 H105 V260" stroke="currentColor" fill="none" /><text x="310" y="239" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Yes</text><text x="128" y="239" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">No</text><rect x="28" y="260" width="154" height="50" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="105" y="280" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">ONNX Runtime</text><text x="105" y="294" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Cross-platform inference</text><rect x="208" y="260" width="129" height="50" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="272" y="280" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">TensorRT</text><text x="272" y="294" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">NVIDIA acceleration</text></svg>

| Use case | Recommended framework |
|---|---|
| Keyword detection on STM32 | TensorFlow Lite Micro |
| Motion detection on ESP32 | TensorFlow Lite Micro |
| Object detection on Raspberry Pi | ONNX Runtime |
| Industrial AI on Embedded Linux | ONNX Runtime |
| Cross-platform AI application | ONNX Runtime |
| Qualcomm NPU acceleration | ONNX Runtime with QNN or vendor SDK |
| Object detection on NVIDIA Jetson | TensorRT |
| GPU-accelerated robotics | TensorRT |
| Autonomous driving with NVIDIA hardware | TensorRT |
| Cross-platform application with NVIDIA acceleration | ONNX Runtime with TensorRT EP |

These are typical selections, not exclusive requirements. Other runtimes may be more appropriate depending on model compatibility, available memory and hardware support.

## 11. Important performance metrics after deployment

| Metric | Description |
|---|---|
| Inference latency | Time required to execute one inference |
| End-to-end latency | Total time including preprocessing and postprocessing |
| Throughput | Number of inferences completed per second |
| Peak RAM usage | Maximum memory consumed during execution |
| Model size | Storage required for model parameters and metadata |
| Power consumption | Energy requirements during inference |
| Hardware utilization | Percentage of available compute resources being used |
| Accuracy | Quality of model predictions |
| Thermal performance | Performance under sustained operation |
| Startup time | Time required to initialize the runtime and model |

<section data-ai-deploy-latency style="border:1px solid #94a3b8;border-radius:12px;padding:1em;margin:1em 0">
<h4>Embedded AI latency calculator</h4>
<p><label>Preprocessing: <strong data-lat-pre-value>3 ms</strong><input data-lat-pre type="range" min="0" max="50" step="1" value="3" style="display:block;width:100%"></label></p>
<p><label>Inference: <strong data-lat-infer-value>10 ms</strong><input data-lat-infer type="range" min="1" max="100" step="1" value="10" style="display:block;width:100%"></label></p>
<p><label>Postprocessing: <strong data-lat-post-value>2 ms</strong><input data-lat-post type="range" min="0" max="50" step="1" value="2" style="display:block;width:100%"></label></p>
<div style="display:flex;height:28px;border-radius:6px;overflow:hidden"><div data-lat-pre-bar style="background:#3b82f6;width:20%"></div><div data-lat-infer-bar style="background:#0d9488;width:66.6667%"></div><div data-lat-post-bar style="background:#d97706;width:13.3333%"></div></div>
<p><span style="color:#3b82f6">■</span> Preprocessing &nbsp; <span style="color:#0d9488">■</span> Inference &nbsp; <span style="color:#d97706">■</span> Postprocessing</p>
<p>End-to-end latency: <strong data-lat-total>15 ms</strong></p>
<p>Theoretical sequential throughput: <strong data-lat-fps>66.7 FPS</strong></p>
<p>Assumes sequential execution with no additional overhead, batching or pipeline overlap.</p>
</section>
<script src="/static/embedded-ai-deployment.js?v=1" defer></script>

## 12. Common deployment problems and debugging

| Problem | Possible cause | Solution |
|---|---|---|
| Model conversion fails | Unsupported operator | Modify model or use compatible operators |
| Tensor allocation fails | Insufficient RAM | Reduce tensor arena requirements or model size |
| Incorrect predictions | Different preprocessing | Match training-time preprocessing |
| Low accuracy after quantization | Precision loss | Improve calibration or use quantization-aware training |
| Slow inference | CPU fallback | Check hardware execution provider support |
| TensorRT engine fails to load | Hardware or version incompatibility | Rebuild engine for target hardware |
| High CPU utilization | Excessive preprocessing or memory copies | Optimize processing and buffer management |
| Accelerator timeout | Driver, firmware or command execution issue | Inspect kernel logs and accelerator status |
| GPU out of memory | Large tensors or workspace requirements | Reduce batch size or optimize memory usage |
| Performance decreases over time | Thermal throttling | Improve thermal and power management |
| Random inference crashes | Buffer corruption or synchronization issue | Validate buffer sizes, lifetimes and synchronization |

## 13. Complete practical deployment examples

| Stage | Microcontroller project | Embedded Linux project | GPU-based project |
|---|---|---|---|
| Application | Keyword detection | Object detection | Real-time video analytics |
| Hardware | STM32 | Raspberry Pi | NVIDIA Jetson |
| Training framework | TensorFlow | PyTorch | PyTorch |
| Model conversion | TFLite | ONNX | ONNX |
| Optimization | INT8 quantization | Graph optimization | TensorRT engine optimization |
| Runtime | TFLite Micro | ONNX Runtime | TensorRT |
| Application language | C++ | C++ / Python | C++ / Python |
| Execution hardware | Cortex-M CPU | ARM CPU | NVIDIA GPU |

## Conclusion

Deploying an AI model on an embedded device requires understanding the complete software and hardware stack, from model conversion to memory management and hardware acceleration.

- **TensorFlow Lite Micro:** Designed for resource-constrained microcontrollers, bare-metal and RTOS environments.
- **ONNX Runtime:** Designed for portable, cross-platform AI inference using multiple hardware execution providers.
- **TensorRT:** Designed for hardware-specific, high-performance inference on NVIDIA platforms.

The main objective of Embedded AI deployment is to achieve the best balance between **model accuracy, inference latency, memory consumption, power efficiency and hardware utilization.**

#### Official learning resources

- [TensorFlow Lite Micro — Source code and documentation](https://github.com/tensorflow/tflite-micro)
- [ONNX Runtime — Official documentation](https://onnxruntime.ai/docs/)
- [NVIDIA TensorRT — Official documentation](https://docs.nvidia.com/deeplearning/tensorrt/latest/)

The code examples demonstrate the deployment concepts and documented APIs; they have not been compiled or executed on physical target hardware for this explanation.
