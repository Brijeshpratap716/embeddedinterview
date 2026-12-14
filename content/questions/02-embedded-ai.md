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

### How are DMA, cache coherency, shared memory and memory bandwidth important in Embedded AI systems? {H}

Embedded AI systems process large amounts of data, including images, audio, sensor readings, model weights and intermediate tensors. Efficiently moving this data between the CPU, GPU, DSP, NPU and system memory is as important as performing the AI computations themselves.

Even a powerful AI accelerator can deliver poor performance if it spends most of its time waiting for data.

The four fundamental concepts are:

- **DMA:** Transfers data without continuous CPU involvement.
- **Cache coherency:** Ensures processors and accelerators access consistent data.
- **Shared memory:** Allows multiple processing units to access common buffers.
- **Memory bandwidth:** Determines how quickly data can be transferred between memory and processing units.

## 1. Memory architecture of an Embedded AI system

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 350" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Simplified heterogeneous Embedded AI SoC memory architecture"><rect x="5" y="5" width="79" height="53" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="44.5" y="25" text-anchor="middle" font-size="14" font-weight="700" fill="currentColor">CPU</text><text x="44.5" y="43" text-anchor="middle" font-size="8.5" font-weight="400" fill="currentColor">Application</text><rect x="5" y="75" width="79" height="31" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="44.5" y="88" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Cache /</text><text x="44.5" y="100" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Local memory</text><path d="M44.5 58 V75 M44.5 106 V124" stroke="currentColor" fill="none" /><rect x="92" y="5" width="79" height="53" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="131.5" y="25" text-anchor="middle" font-size="14" font-weight="700" fill="currentColor">GPU</text><text x="131.5" y="43" text-anchor="middle" font-size="8.5" font-weight="400" fill="currentColor">Parallel compute</text><rect x="92" y="75" width="79" height="31" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="131.5" y="88" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Cache /</text><text x="131.5" y="100" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Local memory</text><path d="M131.5 58 V75 M131.5 106 V124" stroke="currentColor" fill="none" /><rect x="179" y="5" width="79" height="53" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="218.5" y="25" text-anchor="middle" font-size="14" font-weight="700" fill="currentColor">DSP</text><text x="218.5" y="43" text-anchor="middle" font-size="8.5" font-weight="400" fill="currentColor">Signal processing</text><rect x="179" y="75" width="79" height="31" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="218.5" y="88" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Cache /</text><text x="218.5" y="100" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Local memory</text><path d="M218.5 58 V75 M218.5 106 V124" stroke="currentColor" fill="none" /><rect x="266" y="5" width="79" height="53" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="305.5" y="25" text-anchor="middle" font-size="14" font-weight="700" fill="currentColor">NPU</text><text x="305.5" y="43" text-anchor="middle" font-size="8.5" font-weight="400" fill="currentColor">AI inference</text><rect x="266" y="75" width="79" height="31" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="305.5" y="88" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Cache /</text><text x="305.5" y="100" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Local memory</text><path d="M305.5 58 V75 M305.5 106 V124" stroke="currentColor" fill="none" /><rect x="5" y="124" width="340" height="44" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">SoC Interconnect / Network-on-Chip</text><text x="175" y="157" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Data transfer and coherency mechanisms</text><path d="M65 168 V188 M175 168 V188 M285 168 V188" stroke="currentColor" fill="none" /><rect x="5" y="188" width="110" height="33" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="60" y="208" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Camera / ISP</text><rect x="120" y="188" width="110" height="33" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="175" y="208" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">Memory Controller</text><rect x="235" y="188" width="110" height="33" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="290" y="208" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">DMA Engine</text><path d="M175 221 V243 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><rect x="5" y="243" width="340" height="101" rx="6" fill="#0d9488" fill-opacity=".04" stroke="#0d9488"/><text x="175" y="262" text-anchor="middle" font-size="12" font-weight="700" fill="currentColor">Shared System Memory — DDR / LPDDR</text><rect x="15" y="274" width="155" height="26" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="92.5" y="291" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Input Tensors</text><rect x="180" y="274" width="155" height="26" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257.5" y="291" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Model Weights</text><rect x="15" y="306" width="155" height="26" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="92.5" y="323" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Intermediate Tensors</text><rect x="180" y="306" width="155" height="26" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="257.5" y="323" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Output Tensors</text></svg>

*Simplified heterogeneous Embedded AI SoC memory architecture*

Modern AI SoCs often contain multiple processing units connected through a high-speed interconnect. These processors may share external DRAM while maintaining their own caches or local SRAM.

The exact architecture and coherency capabilities depend on the SoC.

## 2. Why is DMA important in Embedded AI?

**DMA (Direct Memory Access)** allows hardware to transfer data between memory and peripherals or accelerators without requiring the CPU to copy every byte.

#### Without DMA vs with DMA

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1em;margin:1em 0">
<div style="border:1px solid #94a3b8;border-radius:8px;padding:.75em"><strong>Without DMA</strong><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 220" width="100%" style="max-width:250px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Without DMA"><rect x="10" y="5" width="140" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="31" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">Camera / Sensor</text><rect x="10" y="78" width="140" height="43" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="80" y="104" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">CPU</text><rect x="10" y="151" width="140" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="177" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">System Memory</text><path d="M80 48 V78 m-4 -4 l4 4 l4 -4 M80 121 V151 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" /><text x="105" y="65" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Read</text><text x="105" y="139" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Write</text><text x="80" y="213" text-anchor="middle" font-size="10" font-weight="400" fill="#d97706">CPU copies data</text></svg><p>Higher CPU involvement and instruction overhead.</p></div>
<div style="border:1px solid #94a3b8;border-radius:8px;padding:.75em"><strong>With DMA</strong><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 220" width="100%" style="max-width:250px;display:block;margin:1em auto;color:inherit" role="img" aria-label="With DMA"><rect x="10" y="5" width="140" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="31" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">Camera / Sensor</text><rect x="10" y="78" width="88" height="43" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="54" y="104" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">DMA</text><rect x="110" y="78" width="40" height="43" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="130" y="104" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CPU</text><rect x="10" y="151" width="140" height="43" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="177" text-anchor="middle" font-size="12" font-weight="400" fill="currentColor">System Memory</text><path d="M54 48 V78 m-4 -4 l4 4 l4 -4 M54 121 V151 m-4 -4 l4 4 l4 -4" stroke="#0d9488" fill="none" stroke-width="2"/><path d="M110 99 H98" stroke="#3b82f6" fill="none" stroke-dasharray="3 2"/><text x="80" y="213" text-anchor="middle" font-size="10" font-weight="400" fill="#0d9488">Hardware copies data</text></svg><p>CPU configures the transfer and handles completion.</p></div>
</div>

#### Applications of DMA in Embedded AI

| Operation | Role of DMA |
|---|---|
| Camera capture | Transfer image frames into system memory |
| Audio processing | Transfer microphone samples into audio buffers |
| AI inference | Transfer input tensors to accelerator-accessible memory |
| Model loading | Move model weights into accelerator local memory |
| Intermediate computation | Transfer feature maps between memory and compute engines |
| Inference completion | Write output tensors back to system memory |

#### DMA transfer flow in an AI accelerator

1. The CPU or driver allocates an input buffer.
2. The application prepares the input tensor.
3. The driver maps the buffer for DMA access.
4. The driver configures hardware commands or DMA descriptors.
5. The accelerator's DMA engine reads the input tensor and model weights.
6. The accelerator performs neural network computations.
7. Results are written into the output buffer.
8. The hardware signals completion using an interrupt or another synchronization mechanism.
9. The CPU or another accelerator consumes the results.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 305" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="DMA transfer flow in an AI accelerator"><rect x="55" y="5" width="230" height="36" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="27" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU / AI Accelerator Driver</text><path d="M170 41 V68" stroke="currentColor" fill="none" stroke-dasharray="4 3"/><text x="225" y="56" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Configure commands</text><rect x="15" y="68" width="310" height="60" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="84" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">System Memory</text><rect x="24" y="92" width="140" height="27" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="94" y="109" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Input / Model Weights</text><rect x="176" y="92" width="140" height="27" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="246" y="109" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Output Tensor</text><path d="M94 128 V166 m-4 -4 l4 4 l4 -4 M246 166 V128 m-4 4 l4 -4 l4 4" stroke="#0d9488" fill="none" stroke-width="2"/><text x="63" y="148" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Read</text><text x="272" y="148" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Write</text><rect x="15" y="166" width="310" height="133" rx="6" fill="#8b5cf6" fill-opacity=".04" stroke="#8b5cf6"/><text x="170" y="182" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">AI Accelerator</text><rect x="28" y="192" width="284" height="26" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="209" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">DMA Engine / Memory Interface</text><path d="M170 218 V232" stroke="currentColor" fill="none" /><rect x="28" y="232" width="130" height="53" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="93" y="254" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Local SRAM</text><text x="93" y="270" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Tensors and weights</text><rect x="181" y="232" width="131" height="53" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="246" y="254" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Compute Engine</text><text x="246" y="270" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">MAC / Tensor units</text><path d="M158 258 H181 m-4 -4 l4 4 l-4 4 M181 266 H158 m4 -4 l-4 4 l4 4" stroke="currentColor" fill="none" /></svg>

#### Advantages of DMA

- Reduces CPU utilization.
- Enables computation and data transfer to overlap.
- Improves data transfer efficiency.
- Reduces software copying overhead.
- Enables continuous camera and audio processing.
- Helps meet real-time inference requirements.

DMA does not eliminate memory traffic. DMA transfers still consume memory bandwidth and can compete with other processors accessing the same DRAM.

## 3. Why is cache coherency important in Embedded AI?

**Cache coherency** ensures that multiple processors or hardware devices accessing the same memory location observe consistent data.

Modern processors use caches to reduce memory access latency. However, when a CPU and an AI accelerator access the same buffer, one processor may have an outdated copy of the data.

#### Cache coherency problem: CPU writes, NPU reads

Suppose the CPU prepares an input tensor for an NPU.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 235" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Non-coherent DMA reads stale CPU data"><rect x="10" y="5" width="135" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="77" y="26" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU</text><rect x="195" y="5" width="135" height="34" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="262" y="26" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NPU</text><path d="M77 39 V59" stroke="currentColor" fill="none" /><rect x="10" y="59" width="135" height="62" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="77" y="76" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">CPU Cache</text><text x="77" y="97" text-anchor="middle" font-size="16" font-weight="700" fill="#3b82f6">Data = 100</text><text x="77" y="112" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Modified / Dirty</text><path d="M77 121 V164" stroke="#ef4444" fill="none" stroke-dasharray="4 3"/><path d="M71 139 l12 12 m0 -12 l-12 12" stroke="#ef4444" fill="none" stroke-width="2"/><path d="M262 164 V39 m-4 5 l4 -5 l4 5" stroke="#d97706" fill="none" stroke-width="1.8"/><text x="227" y="93" text-anchor="middle" font-size="10" font-weight="400" fill="#d97706">Reads 20</text><rect x="10" y="164" width="320" height="50" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="181" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">System Memory</text><text x="170" y="202" text-anchor="middle" font-size="15" font-weight="700" fill="#ef4444">Data = 20 (Old value)</text><text x="170" y="230" text-anchor="middle" font-size="10" font-weight="400" fill="#ef4444">NPU receives incorrect input data</text></svg>

The following sequence occurs on a non-coherent system:

1. System memory initially contains the value 20.
2. CPU updates the value to 100 in its write-back cache.
3. The modified cache line has not yet been written back to memory.
4. NPU reads the buffer through DMA.
5. NPU receives the old value, 20.
6. AI inference produces an incorrect result.

#### Cache coherency problem: NPU writes, CPU reads

The reverse problem can also occur.

- CPU has an old output tensor cached.
- NPU completes inference and writes new results into system memory.
- CPU reads its cached copy instead of the updated data.
- Application receives an outdated inference result.

#### Cache maintenance operations

| Operation | Purpose |
|---|---|
| Cache Clean | Write modified cache data back to the appropriate coherency point |
| Cache Invalidate | Discard cached data so subsequent reads obtain updated data |
| Clean and Invalidate | Write back modified data and invalidate cached copies |
| Memory Barrier | Enforce required ordering of memory operations |

For non-coherent DMA, appropriate cache maintenance must be performed when transferring buffer ownership between the CPU and the device.

Memory barriers alone do not clean or invalidate caches.

#### Coherent DMA vs non-coherent DMA

| Feature | Coherent DMA | Non-coherent DMA |
|---|---|---|
| Data visibility | Maintained through coherent mappings | Requires appropriate cache maintenance |
| Hardware snooping | Often supported | Generally absent for the relevant path |
| Software cache management | Not required for coherent DMA buffers | Required where necessary |
| Software complexity | Lower | Higher |
| Memory barriers | Still required where appropriate | Still required where appropriate |
| Typical usage | Command queues and descriptors | Streaming image and tensor buffers |

Linux abstracts these platform-specific differences through its DMA mapping API. [Linux DMA Mapping Guide](https://www.kernel.org/doc/html/latest/core-api/dma-api-howto.html)

## 4. DMA and cache coherency in Linux device drivers

Linux provides several APIs for managing DMA buffers.

| Linux API | Purpose |
|---|---|
| `dma_alloc_coherent()` | Allocate coherent DMA memory |
| `dma_free_coherent()` | Release coherent DMA memory |
| `dma_map_single()` | Map a buffer for streaming DMA |
| `dma_unmap_single()` | Release a streaming DMA mapping |
| `dma_sync_single_for_device()` | Prepare a mapped buffer for device access |
| `dma_sync_single_for_cpu()` | Prepare a mapped buffer for CPU access |
| `dma_map_sg()` | Map a scatter-gather list |
| `dma_mapping_error()` | Check whether DMA mapping failed |
| `dma_wmb()` | Enforce ordering of writes to DMA-accessible memory |
| `dma_rmb()` | Enforce ordering of reads from DMA-accessible memory |

#### Example 1: Allocating coherent DMA memory

```c
void *cpu_addr;
dma_addr_t dma_addr;
size_t size = 4096;

/* Allocate DMA-accessible memory */
cpu_addr = dma_alloc_coherent(dev, size,
                              &dma_addr, GFP_KERNEL);

if (!cpu_addr)
	return -ENOMEM;

/* CPU accesses memory using cpu_addr */
memset(cpu_addr, 0, size);

/*
 * Device accesses the same buffer using dma_addr.
 * Configure hardware and perform DMA here.
 */

/* Release only after hardware completes access */
dma_free_coherent(dev, size, cpu_addr, dma_addr);
```

Here:

- `cpu_addr` is the CPU virtual address.
- `dma_addr` is the device-visible DMA address.
- Both refer to the same allocated buffer.

The DMA address must not be assumed to be identical to the physical address.

#### Example 2: Streaming DMA for AI input and output tensors

```c
dma_addr_t input_dma;
dma_addr_t output_dma;

/* CPU has already prepared the input tensor */
input_dma = dma_map_single(dev, input_buf,
                           input_size, DMA_TO_DEVICE);

if (dma_mapping_error(dev, input_dma))
	return -EIO;

/* Map output buffer for accelerator writes */
output_dma = dma_map_single(dev, output_buf,
                            output_size, DMA_FROM_DEVICE);

if (dma_mapping_error(dev, output_dma)) {
	dma_unmap_single(dev, input_dma,
	                 input_size, DMA_TO_DEVICE);

	return -EIO;
}

/*
 * Submit input_dma and output_dma to the accelerator.
 *
 * Wait until hardware has completed accessing
 * both buffers before unmapping them.
 */

/* Release DMA mappings */
dma_unmap_single(dev, input_dma,
                 input_size, DMA_TO_DEVICE);

dma_unmap_single(dev, output_dma,
                 output_size, DMA_FROM_DEVICE);

/* CPU can now consume the output tensor */
```

For a persistent streaming mapping that is reused across multiple transfers, synchronization APIs are used when ownership changes between the CPU and the device.

The following example shows an output buffer that remains mapped:

```c
/* Wait for accelerator completion first */

/* Transfer ownership to CPU */
dma_sync_single_for_cpu(dev, output_dma,
                        output_size, DMA_FROM_DEVICE);

/* CPU reads inference results */
process_output(output_buf);

/* Return ownership to accelerator */
dma_sync_single_for_device(dev, output_dma,
                           output_size, DMA_FROM_DEVICE);

/* Buffer is ready for another DMA operation */
```

The Linux DMA API handles the appropriate cache maintenance and device address mapping for the platform. [Linux DMA API](https://docs.kernel.org/core-api/dma-api.html)

These examples assume DMA-compatible allocated buffers, a properly configured device DMA mask and hardware-specific submission and completion handling.

#### Important interview point

**Cache coherency, memory ordering and synchronization are three different concepts.**

| Concept | Responsibility |
|---|---|
| Cache coherency | Whether participants observe consistent data |
| Memory ordering | Whether memory operations become visible in the required order |
| Synchronization | Whether a producer has finished before a consumer accesses the data |

A coherent buffer does not automatically prevent race conditions.

---

## 5. Why is shared memory important in Embedded AI?

Shared memory allows multiple processors and hardware accelerators to access common memory buffers without necessarily creating separate copies of the data.

For example, a camera frame may be processed by an ISP, GPU, NPU and display controller.

#### Without shared memory

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 225" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Without shared memory"><rect x="12" y="5" width="136" height="39" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="29" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Camera / ISP</text><rect x="192" y="5" width="136" height="39" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="260" y="29" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Buffer A</text><path d="M148 24 H192" stroke="currentColor" fill="none" /><path d="M260 44 V60" stroke="#d97706" fill="none" stroke-width="2"/><text x="235" y="55" text-anchor="middle" font-size="9" font-weight="400" fill="#d97706">Copy</text><rect x="12" y="60" width="136" height="39" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="84" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">CPU / GPU</text><rect x="192" y="60" width="136" height="39" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="260" y="84" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Buffer B</text><path d="M148 79 H192" stroke="currentColor" fill="none" /><path d="M260 99 V115" stroke="#d97706" fill="none" stroke-width="2"/><text x="235" y="110" text-anchor="middle" font-size="9" font-weight="400" fill="#d97706">Copy</text><rect x="12" y="115" width="136" height="39" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="139" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">NPU</text><rect x="192" y="115" width="136" height="39" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="260" y="139" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Buffer C</text><path d="M148 134 H192" stroke="currentColor" fill="none" /><path d="M260 154 V170" stroke="#d97706" fill="none" stroke-width="2"/><text x="235" y="165" text-anchor="middle" font-size="9" font-weight="400" fill="#d97706">Copy</text><rect x="12" y="170" width="136" height="39" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="80" y="194" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Display</text><rect x="192" y="170" width="136" height="39" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="260" y="194" text-anchor="middle" font-size="11" font-weight="600" fill="currentColor">Buffer D</text><path d="M148 189 H192" stroke="currentColor" fill="none" /></svg>

Each processing stage uses a separate buffer, potentially requiring multiple full-frame copies.

This increases:

- Memory consumption.
- Memory bandwidth usage.
- Processing latency.
- CPU overhead when software copying is used.
- Power consumption.

#### With shared memory

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 235" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="With shared memory"><rect x="5" y="5" width="160" height="40" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="85" y="29" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Camera / ISP</text><rect x="175" y="5" width="160" height="40" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="255" y="29" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU / GPU</text><rect x="5" y="185" width="160" height="40" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="85" y="209" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NPU</text><rect x="175" y="185" width="160" height="40" rx="5" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="255" y="209" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Display</text><rect x="45" y="83" width="250" height="70" rx="7" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="105" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Shared Image Buffer</text><text x="170" y="123" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">System DRAM</text><text x="170" y="140" text-anchor="middle" font-size="10" font-weight="400" fill="#0d9488">No unnecessary full-frame copies</text><path d="M85 45 V83 M255 45 V83 M85 153 V185 M255 153 V185" stroke="currentColor" fill="none" stroke-width="1.6"/></svg>

Compatible devices access the same underlying buffer, using their respective memory mappings.

Separate output buffers may still be required when operations change the data format, dimensions or contents.

#### Advantages of shared memory

- Reduced redundant data copies.
- Lower memory bandwidth consumption.
- Reduced memory allocation overhead.
- Faster communication between processing units.
- Improved real-time performance.
- Efficient heterogeneous computing.

## 6. What is DMA-BUF in Embedded Linux?

**DMA-BUF** is a Linux kernel framework that enables memory buffers to be shared between different device drivers and user-space applications.

It is widely used in graphics, multimedia, camera pipelines and hardware-accelerated AI systems.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 263" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="DMA-BUF sharing between camera GPU and NPU drivers"><rect x="30" y="5" width="280" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="26" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">User-space AI Application</text><path d="M170 39 V58" stroke="currentColor" fill="none" /><rect x="55" y="58" width="230" height="34" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="79" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">DMA-BUF File Descriptor</text><path d="M170 92 V109 H58 V123 M170 109 V123 M170 109 H282 V123" stroke="currentColor" fill="none" /><rect x="5" y="123" width="106" height="36" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="58" y="145" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">Camera Driver</text><path d="M58 159 V188" stroke="currentColor" fill="none" /><rect x="117" y="123" width="106" height="36" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="145" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">GPU Driver</text><path d="M170 159 V188" stroke="currentColor" fill="none" /><rect x="229" y="123" width="106" height="36" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="282" y="145" text-anchor="middle" font-size="10.5" font-weight="400" fill="currentColor">NPU Driver</text><path d="M282 159 V188" stroke="currentColor" fill="none" /><rect x="5" y="188" width="330" height="69" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="211" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Shared DMA Buffer</text><text x="170" y="229" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Same underlying memory allocation</text><text x="170" y="244" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Device-specific DMA mappings</text></svg>

#### Important DMA-BUF components

| Component | Purpose |
|---|---|
| DMA-BUF Exporter | Allocates or manages the underlying buffer and exports it |
| DMA-BUF Importer | Imports the buffer for another hardware device |
| File Descriptor | Allows user-space applications to share the buffer |
| Attachment | Represents a device's association with the shared buffer |
| Scatter-Gather Table | Describes memory segments for device access |
| DMA Fence | Represents completion of asynchronous hardware work |
| Reservation Object | Tracks synchronization fences associated with the buffer |

#### Typical DMA-BUF flow in an AI camera application

1. Camera driver allocates and exports an image buffer.
2. Application obtains the DMA-BUF file descriptor.
3. GPU or NPU driver imports the buffer.
4. Driver maps the buffer for the accelerator.
5. Accelerator waits for camera capture or preprocessing to complete.
6. Accelerator consumes the image directly from the shared buffer.
7. A completion fence indicates that processing has finished.
8. The buffer can be reused once all consumers have completed access.

DMA-BUF provides buffer-sharing mechanisms, while DMA fences and explicit or implicit synchronization coordinate asynchronous access. [DMA-BUF documentation](https://docs.kernel.org/driver-api/dma-buf.html)

#### Common DMA-BUF kernel APIs

```c
dma_buf_get()
dma_buf_attach()
dma_buf_map_attachment()
dma_buf_unmap_attachment()
dma_buf_detach()
dma_buf_put()
```

For CPU access to DMA-BUF memory, the appropriate CPU-access synchronization mechanisms must also be used, such as `dma_buf_begin_cpu_access()` and `dma_buf_end_cpu_access()` in kernel space or `DMA_BUF_IOCTL_SYNC` in user space.

**Important:** Sharing a DMA-BUF file descriptor does not automatically guarantee zero-copy execution, cache coherency or safe concurrent access. Hardware compatibility and synchronization must also be considered.

---

## 7. What is the role of IOMMU in Embedded AI memory management?

An **IOMMU (Input-Output Memory Management Unit)** translates device-visible I/O virtual addresses into physical memory addresses.

It performs a function for DMA-capable devices similar to what an MMU performs for CPU memory accesses.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 284" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="CPU MMU and device IOMMU address translation"><rect x="10" y="5" width="150" height="38" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="85" y="20" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU</text><text x="85" y="34" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Virtual Address</text><rect x="180" y="5" width="150" height="38" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="255" y="20" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NPU / GPU</text><text x="255" y="34" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">IOVA</text><path d="M85 43 V68 M255 43 V68" stroke="currentColor" fill="none" /><rect x="10" y="68" width="150" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="85" y="87" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">MMU</text><text x="85" y="102" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">CPU page tables</text><rect x="180" y="68" width="150" height="45" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="255" y="87" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">IOMMU / SMMU</text><text x="255" y="102" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Device page tables</text><path d="M85 113 V140 H170 M255 113 V140 H170 M170 140 V165" stroke="currentColor" fill="none" /><text x="170" y="155" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Physical Address</text><rect x="10" y="165" width="320" height="113" rx="6" fill="#0d9488" fill-opacity=".04" stroke="#0d9488"/><text x="170" y="183" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Physical System Memory</text><rect x="20" y="195" width="70" height="30" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="55" y="214" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 0</text><rect x="96" y="195" width="70" height="30" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="131" y="214" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 1</text><rect x="172" y="195" width="70" height="30" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="207" y="214" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 2</text><rect x="248" y="195" width="70" height="30" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="283" y="214" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 3</text><rect x="20" y="232" width="70" height="30" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="55" y="251" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 4</text><rect x="96" y="232" width="70" height="30" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="131" y="251" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 5</text><rect x="172" y="232" width="70" height="30" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="207" y="251" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 6</text><rect x="248" y="232" width="70" height="30" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="283" y="251" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Page 7</text></svg>

#### Why is IOMMU important?

- Provides DMA address translation.
- Allows physically scattered pages to appear contiguous in device address space when appropriately mapped.
- Protects memory from unauthorized device access.
- Supports isolation between AI applications.
- Enables secure sharing of accelerators.
- Supports accelerator virtualization.
- Simplifies management of large tensor buffers.

| Address type | Used by |
|---|---|
| Virtual Address (VA) | CPU application or kernel |
| Physical Address (PA) | Physical memory system |
| I/O Virtual Address (IOVA) | DMA-capable hardware device |

The IOMMU provides address translation and protection, but it does not itself guarantee cache coherency.

---

## 8. Why is memory bandwidth important in Embedded AI?

**Memory bandwidth** is the amount of data that can be transferred between memory and processing units per unit of time.

It is generally measured in MB/s or GB/s.

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>Bandwidth</mi><mo>=</mo><mfrac><mtext>Data Transferred</mtext><mtext>Time</mtext></mfrac></math></p>

AI workloads require frequent access to:

- Model weights.
- Input tensors.
- Intermediate activations.
- Feature maps.
- Output tensors.
- Command and descriptor buffers.

If memory cannot supply data fast enough, AI computation units remain underutilized.

#### High compute performance does not guarantee high AI performance

Consider two hypothetical AI accelerators.

| Feature | Accelerator A | Accelerator B |
|---|---:|---:|
| Compute performance | 20 TOPS | 10 TOPS |
| Memory bandwidth | 10 GB/s | 50 GB/s |

Accelerator A has twice the theoretical computational performance. However, Accelerator B may execute memory-intensive models faster because of its higher memory bandwidth.

Actual performance depends on the workload and how efficiently data is reused.

## 9. Understanding memory-bound and compute-bound AI workloads

#### Compute-bound workload

A workload is compute-bound when computational throughput limits performance.

Typical characteristics:

- High utilization of compute units.
- Frequent mathematical operations.
- Efficient reuse of model weights and activations.
- Performance improves with additional computational resources.

#### Memory-bound workload

A workload is memory-bound when data transfer capacity limits performance.

Typical characteristics:

- Compute units frequently wait for data.
- High memory traffic.
- Low arithmetic intensity.
- Additional computational resources provide limited improvement.

#### Roofline performance model

The roofline model explains the relationship between computational performance, memory bandwidth and arithmetic intensity. [NERSC — Roofline Performance Model](https://docs.nersc.gov/tools/performance/roofline/)

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>I</mi><mo>=</mo><mfrac><mtext>Number of Operations</mtext><mtext>Bytes Transferred</mtext></mfrac></math></p>

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>P</mi><mi>max</mi></msub><mo>=</mo><mi>min</mi><mo>(</mo><msub><mi>P</mi><mi>peak</mi></msub><mo>,</mo><mi>B</mi><mo>×</mo><mi>I</mi><mo>)</mo></math></p>

Where:

- I = Arithmetic intensity in operations per byte.
- P_peak = Peak computational performance.
- B = Memory bandwidth.
- P_max = Theoretical achievable performance upper bound.

**Roofline model for an AI accelerator**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 250" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Roofline model for an AI accelerator"><rect x="49" y="22" width="138" height="186" rx="0" fill="#3b82f6" fill-opacity=".05" stroke="#3b82f6"/><rect x="187" y="22" width="140" height="186" rx="0" fill="#0d9488" fill-opacity=".06" stroke="#0d9488"/><path d="M49 208 H327" stroke="currentColor" fill="none" opacity=".12"/><text x="33" y="212" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">0</text><path d="M49 165.5 H327" stroke="currentColor" fill="none" opacity=".12"/><text x="33" y="169.5" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">5</text><path d="M49 123 H327" stroke="currentColor" fill="none" opacity=".12"/><text x="33" y="127" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">10</text><path d="M49 80.5 H327" stroke="currentColor" fill="none" opacity=".12"/><text x="33" y="84.5" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">15</text><path d="M49 38 H327" stroke="currentColor" fill="none" opacity=".12"/><text x="33" y="42" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">20</text><path d="M49 18 V208 H327" stroke="currentColor" fill="none" /><path d="M49 208 L187 38 H327" stroke="#0d9488" fill="none" stroke-width="3"/><path d="M187 38 V208" stroke="#94a3b8" fill="none" stroke-dasharray="5 4"/><text x="258" y="29" text-anchor="middle" font-size="10" font-weight="600" fill="#0d9488">Peak compute: 20 TOPS</text><text x="99" y="61" text-anchor="middle" font-size="11" font-weight="400" fill="#3b82f6">Memory-bound</text><text x="257" y="85" text-anchor="middle" font-size="11" font-weight="400" fill="#0d9488">Compute-bound</text><circle cx="118" cy="123" r="4.5" fill="#3b82f6"/><circle cx="257" cy="38" r="4.5" fill="#0d9488" stroke="currentColor"/><text x="153" y="140" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Workload A</text><text x="257" y="53" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Workload B</text><text x="188" y="220" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Ridge point</text><text x="188" y="241" text-anchor="middle" font-size="11" font-weight="400" fill="currentColor">Arithmetic Intensity (Operations / Byte)</text><text x="12" y="119" transform="rotate(-90 12 119)" font-size="11" text-anchor="middle" fill="currentColor">Performance (TOPS)</text></svg>

*Illustrative performance upper bound. Actual performance is typically below the roofline.*

#### Practical example

Suppose an AI accelerator has:

- Peak performance: 20 TOPS.
- Memory bandwidth: 25 GB/s.
- Workload arithmetic intensity: 100 operations/byte.

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>P</mi><mi>memory</mi></msub><mo>=</mo><mn>25</mn><mo>×</mo><msup><mn>10</mn><mn>9</mn></msup><mo>×</mo><mn>100</mn></math></p>

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>P</mi><mi>memory</mi></msub><mo>=</mo><mn>2.5</mn><mtext> TOPS</mtext></math></p>

Although the accelerator supports 20 TOPS, the memory bandwidth limits theoretical performance to only 2.5 TOPS for this workload.

The theoretical compute utilization is:

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>Utilization</mi><mo>=</mo><mfrac><mn>2.5</mn><mn>20</mn></mfrac><mo>×</mo><mn>100</mn><mo>=</mo><mn>12.5</mn><mo>%</mo></math></p>

<section data-ai-roofline style="border:1px solid #94a3b8;border-radius:12px;padding:1em;margin:1em 0">
<h4>Interactive AI accelerator performance calculator</h4>
<p>Understand how memory bandwidth affects achievable AI performance.</p>
<p><label>Peak compute performance: <strong data-roof-tops-value>20 TOPS</strong><input data-roof-tops type="range" min="1" max="100" step="1" value="20" style="display:block;width:100%"></label></p>
<p><label>Memory bandwidth: <strong data-roof-bw-value>25 GB/s</strong><input data-roof-bw type="range" min="1" max="200" step="1" value="25" style="display:block;width:100%"></label></p>
<p><label>Arithmetic intensity: <strong data-roof-intensity-value>100 ops/byte</strong><input data-roof-intensity type="range" min="10" max="2000" step="10" value="100" style="display:block;width:100%"></label></p>
<p>Achievable upper bound: <strong data-roof-achieved>2.50 TOPS</strong></p>
<p>Theoretical compute utilization: <strong data-roof-util>12.5%</strong></p>
<p>Peak compute performance</p><progress max="100" value="100" style="width:100%;accent-color:#3b82f6"></progress>
<p>Achievable performance upper bound</p><progress data-roof-bar max="100" value="12.5" style="width:100%;accent-color:#0d9488"></progress>
<p>Performance bottleneck: <strong data-roof-bottleneck>Memory-bound</strong></p>
<p>Ridge point: <strong data-roof-ridge>800.0 operations/byte</strong>. Assumes consistent operation-counting conventions and theoretical hardware limits.</p>
</section>

This is why TOPS alone is not sufficient when evaluating AI accelerators.

---

## 10. Practical memory bandwidth calculation for camera-based AI

Consider an AI system processing 4K RGB video at 60 FPS.

| Parameter | Value |
|---|---:|
| Resolution | 3840 × 2160 |
| Pixel format | RGB888 |
| Bytes per pixel | 3 |
| Frame rate | 60 FPS |
| Frame size | 24.88 MB |

The raw video bandwidth for one complete transfer of each frame is:

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mn>3840</mn><mo>×</mo><mn>2160</mn><mo>×</mo><mn>3</mn><mo>×</mo><mn>60</mn></math></p>

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>Bandwidth</mi><mo>=</mo><mn>1.493</mn><mtext> GB/s</mtext></math></p>

A single additional full-frame copy requires reading and writing the entire frame, potentially adding approximately 2.986 GB/s of memory traffic if both accesses reach DRAM.

**Estimated memory traffic at 4K, 60 FPS**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 186" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Estimated memory traffic at 4K 60 FPS"><text x="5" y="13" font-size="11" fill="currentColor">Original frame writes</text><text x="335" y="13" font-size="11" text-anchor="end" fill="currentColor">1.49 GB/s</text><rect x="5" y="20" width="330" height="19" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="5" y="20" width="47.142857142857146" height="19" rx="5" fill="#0d9488" fill-opacity=".65" stroke="#0d9488"/><text x="5" y="57" font-size="11" fill="currentColor">Frame writes + 1 extra copy</text><text x="335" y="57" font-size="11" text-anchor="end" fill="currentColor">4.48 GB/s</text><rect x="5" y="64" width="330" height="19" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="5" y="64" width="141.42857142857142" height="19" rx="5" fill="#0d9488" fill-opacity=".65" stroke="#0d9488"/><text x="5" y="101" font-size="11" fill="currentColor">Frame writes + 2 extra copies</text><text x="335" y="101" font-size="11" text-anchor="end" fill="currentColor">7.46 GB/s</text><rect x="5" y="108" width="330" height="19" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="5" y="108" width="235.7142857142857" height="19" rx="5" fill="#0d9488" fill-opacity=".65" stroke="#0d9488"/><text x="5" y="145" font-size="11" fill="currentColor">Frame writes + 3 extra copies</text><text x="335" y="145" font-size="11" text-anchor="end" fill="currentColor">10.45 GB/s</text><rect x="5" y="152" width="330" height="19" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><rect x="5" y="152" width="330" height="19" rx="5" fill="#0d9488" fill-opacity=".65" stroke="#0d9488"/></svg>

*Illustrative uncompressed frame traffic. Excludes inference reads, model weights, intermediate tensors, display reads and protocol overhead.*

<section data-ai-camera-bandwidth style="border:1px solid #94a3b8;border-radius:12px;padding:1em;margin:1em 0">
<h4>Camera memory bandwidth calculator</h4>
<p><label>Camera resolution <select data-cam-resolution style="display:block;width:100%"><option value="1280x720">720p — 1280 × 720</option><option value="1920x1080">1080p — 1920 × 1080</option><option value="3840x2160" selected>4K — 3840 × 2160</option><option value="7680x4320">8K — 7680 × 4320</option></select></label></p>
<p><label>Pixel format <select data-cam-bpp style="display:block;width:100%"><option value="1">Grayscale — 1 byte/pixel</option><option value="1.5">NV12 — 1.5 bytes/pixel</option><option value="2">RGB565 — 2 bytes/pixel</option><option value="3" selected>RGB888 — 3 bytes/pixel</option><option value="4">RGBA8888 — 4 bytes/pixel</option></select></label></p>
<p><label>Frame rate: <strong data-cam-fps-value>60 FPS</strong><input data-cam-fps type="range" min="15" max="120" step="15" value="60" style="display:block;width:100%"></label></p>
<p><label>Additional full-frame copies: <strong data-cam-copies-value>1</strong><input data-cam-copies type="range" min="0" max="5" step="1" value="1" style="display:block;width:100%"></label></p>
<p>Single frame size: <strong data-cam-frame>24.88 MB</strong></p>
<p>Raw video bandwidth: <strong data-cam-raw>1.493 GB/s</strong></p>
<p>Additional copy traffic: <strong data-cam-extra>2.986 GB/s</strong></p>
<p>Estimated total traffic: <strong data-cam-total>4.479 GB/s</strong></p>
<p>Assumes tightly packed frames, one original frame write and a full DRAM read/write for each additional copy.</p>
</section>
<script src="/static/embedded-ai-memory.js?v=1" defer></script>

This demonstrates why shared memory and zero-copy techniques are particularly important in camera-based AI applications.

## 11. How is DMA used to overlap computation and data transfer?

AI accelerators frequently use **double buffering**, also known as ping-pong buffering, to overlap data movement with computation.

Two buffers are allocated:

- Buffer A.
- Buffer B.

While the accelerator processes Buffer A, DMA transfers the next input into Buffer B.

**Without double buffering**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 94" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Without double buffering"><rect x="10" y="15" width="58" height="38" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="40" y="38" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DMA A</text><rect x="70" y="15" width="98" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="120" y="38" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Compute A</text><rect x="170" y="15" width="58" height="38" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="200" y="38" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DMA B</text><rect x="230" y="15" width="98" height="38" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="280" y="38" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Compute B</text><path d="M10 65 H330 m-5 -4 l5 4 l-5 4" stroke="currentColor" fill="none" /><text x="170" y="83" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Total time: 16 ms</text></svg>

**With double buffering**

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 145" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="With double buffering"><rect x="10" y="10" width="58" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="40" y="31" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DMA A</text><rect x="70" y="10" width="58" height="34" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="100" y="31" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DMA B</text><rect x="70" y="53" width="98" height="34" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="120" y="74" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Compute A</text><rect x="170" y="53" width="98" height="34" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="220" y="74" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Compute B</text><path d="M10 100 H270 m-5 -4 l5 4 l-5 4" stroke="currentColor" fill="none" /><text x="140" y="116" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Total time: 13 ms</text><text x="140" y="136" text-anchor="middle" font-size="10" font-weight="400" fill="#0d9488">DMA and computation overlap</text></svg>

*Illustrative example with 3 ms DMA transfer and 5 ms computation per input. Output transfers and synchronization overhead are excluded.*

#### Sequential execution

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mi>T</mi><mo>=</mo><msub><mi>T</mi><mi>DMA</mi></msub><mo>+</mo><msub><mi>T</mi><mi>compute</mi></msub></math></p>

#### Pipelined execution

With sufficient buffering and independent hardware resources, the ideal steady-state processing interval becomes:

<p style="text-align:center"><math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><msub><mi>T</mi><mi>interval</mi></msub><mo>=</mo><mi>max</mi><mo>(</mo><msub><mi>T</mi><mi>DMA</mi></msub><mo>,</mo><msub><mi>T</mi><mi>compute</mi></msub><mo>)</mo></math></p>

| Parameter | Sequential | Double-buffered |
|---|---:|---:|
| DMA transfer | 3 ms | 3 ms |
| Computation | 5 ms | 5 ms |
| Steady-state interval | 8 ms | 5 ms |
| Theoretical throughput | 125 FPS | 200 FPS |

Double buffering improves throughput by overlapping operations. It does not necessarily reduce the latency of an individual input, and it requires additional buffer memory.

## 12. How can memory bandwidth be optimized in Embedded AI?

| Optimization technique | Purpose |
|---|---|
| Zero-copy buffers | Eliminate unnecessary data copies |
| INT8 / INT4 quantization | Reduce model and tensor data size where supported |
| Operator fusion | Avoid storing unnecessary intermediate results in external memory |
| Double buffering | Overlap DMA transfers and computation |
| Tiling | Process smaller blocks that fit in local memory |
| Weight reuse | Avoid repeatedly fetching the same model parameters |
| Activation reuse | Reduce repeated intermediate tensor accesses |
| Memory alignment | Improve compatible hardware memory accesses |
| Burst DMA transfers | Improve transfer efficiency |
| Local SRAM utilization | Reduce external DRAM accesses |
| Tensor layout optimization | Improve sequential and vectorized memory access |
| Memory QoS | Manage contention between processing units |
| Scatter-gather DMA | Access scattered memory segments without unnecessary staging copies |

#### Example: Using on-chip SRAM

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 277" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Using on-chip SRAM"><rect x="20" y="5" width="300" height="52" rx="5" fill="#94a3b8" fill-opacity=".12" stroke="#94a3b8"/><text x="170" y="24" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">External DRAM</text><text x="170" y="42" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">Model weights and large tensors</text><path d="M170 57 V93 m-4 -4 l4 4 l-4 4" stroke="currentColor" fill="none" /><text x="220" y="77" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">DMA transfer</text><rect x="20" y="93" width="300" height="178" rx="7" fill="#8b5cf6" fill-opacity=".04" stroke="#8b5cf6"/><text x="170" y="113" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Accelerator</text><rect x="35" y="124" width="270" height="49" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Local SRAM</text><rect x="43" y="149" width="80" height="18" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="83" y="161" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Weights</text><rect x="130" y="149" width="80" height="18" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="170" y="161" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Input tile</text><rect x="217" y="149" width="80" height="18" rx="5" fill="#d97706" fill-opacity=".12" stroke="#d97706"/><text x="257" y="161" text-anchor="middle" font-size="9" font-weight="400" fill="currentColor">Output tile</text><path d="M135 173 V195 m-4 -4 l4 4 l4 -4 M205 195 V173 m-4 4 l4 -4 l4 4" stroke="#0d9488" fill="none" stroke-width="2"/><rect x="35" y="195" width="270" height="58" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><rect x="45" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="77" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="109" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="141" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="173" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="205" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="237" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="269" y="204" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="45" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="77" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="109" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="141" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="173" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="205" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="237" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><rect x="269" y="217" width="23" height="10" rx="2" fill="#8b5cf6" fill-opacity=".65" stroke="#8b5cf6"/><text x="170" y="244" text-anchor="middle" font-size="10" font-weight="400" fill="currentColor">MAC / Tensor Compute Array</text><text x="170" y="266" text-anchor="middle" font-size="9" font-weight="400" fill="#0d9488">Reuse data locally instead of repeatedly accessing DRAM</text></svg>

Instead of fetching weights from external memory for every mathematical operation, the accelerator loads blocks of weights and activations into local SRAM and reuses them for multiple computations.

This reduces memory traffic, improves arithmetic intensity and lowers energy consumption.

---

## 13. Complete example: Camera-based Embedded AI pipeline

Consider a real-time object detection system running on an Embedded Linux SoC.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 456" width="100%" style="max-width:560px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Camera-based Embedded AI pipeline"><rect x="20" y="5" width="300" height="47" rx="5" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="23" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Camera Sensor</text><text x="170" y="39" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Capture image frame</text><path d="M170 52 v17 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="69" width="300" height="47" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="87" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">ISP + DMA</text><text x="170" y="103" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Write processed image into DMA-BUF</text><path d="M170 116 v17 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="133" width="300" height="47" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a"/><text x="170" y="151" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">GPU / DSP</text><text x="170" y="167" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Import buffer and preprocess image</text><path d="M170 180 v17 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="197" width="300" height="47" rx="5" fill="#8b5cf6" fill-opacity=".12" stroke="#8b5cf6"/><text x="170" y="215" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">NPU</text><text x="170" y="231" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Read input tensor and execute inference</text><path d="M170 244 v17 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="261" width="300" height="47" rx="5" fill="#0d9488" fill-opacity=".12" stroke="#0d9488"/><text x="170" y="279" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Output Tensor</text><text x="170" y="295" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Write results to accelerator-accessible memory</text><path d="M170 308 v17 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="325" width="300" height="47" rx="5" fill="#3b82f6" fill-opacity=".12" stroke="#3b82f6"/><text x="170" y="343" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">CPU</text><text x="170" y="359" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Synchronize and perform postprocessing</text><path d="M170 372 v17 m-4 -4 l4 4 l4 -4" stroke="currentColor" fill="none" opacity=".6"/><rect x="20" y="389" width="300" height="47" rx="5" fill="#64748b" fill-opacity=".12" stroke="#64748b"/><text x="170" y="407" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Display Controller</text><text x="170" y="423" text-anchor="middle" font-size="9.5" font-weight="400" fill="currentColor">Display image and detection results</text></svg>

The complete flow is:

1. Camera captures an image.
2. ISP processes the raw camera data.
3. DMA writes the processed image into a shared buffer.
4. GPU or DSP imports the buffer and performs resizing, normalization or other preprocessing.
5. NPU accesses the prepared input tensor.
6. NPU reads model weights and executes neural network operations.
7. Output tensors are written into memory.
8. Completion interrupts or fences indicate that inference is finished.
9. CPU performs the required synchronization and reads the results.
10. The application displays detected objects.

Each processing stage must manage buffer ownership, cache coherency, synchronization and memory bandwidth correctly.

## 14. Common Embedded AI memory-related issues and debugging

| Problem | Possible cause |
|---|---|
| Randomly incorrect inference results | Cache coherency or synchronization issue |
| NPU reads old input data | Missing DMA synchronization |
| CPU reads old inference results | Missing cache maintenance or premature access |
| Corrupted image frames | Buffer reuse before consumer completion |
| IOMMU page fault | Invalid DMA address or missing mapping |
| Accelerator timeout | Invalid command, DMA failure or firmware issue |
| High CPU utilization | Excessive memory copies or CPU fallback |
| Low NPU utilization | Memory bandwidth bottleneck |
| High inference latency | Memory contention or inefficient tensor transfers |
| Out-of-memory errors | Large intermediate tensors or excessive buffer allocation |
| Performance drops when camera and display run together | Shared DRAM bandwidth contention |
| Random memory corruption | DMA buffer overflow or invalid buffer lifetime |

#### Debugging tools

| Tool | Purpose |
|---|---|
| `dmesg` | Kernel, DMA and IOMMU error logs |
| `ftrace` | Kernel and driver execution tracing |
| `perf` | CPU performance, cache misses and supported hardware events |
| Hardware PMU counters | Memory and compute performance monitoring |
| NVIDIA Nsight | GPU profiling and memory analysis |
| Vendor NPU profilers | Accelerator utilization and inference analysis |
| KASAN | Detect supported kernel memory access errors |
| DMA API debugging | Detect certain incorrect DMA API usages |
| Memory controller counters | Measure DRAM bandwidth and contention |

## 15. DMA vs cache coherency vs shared memory vs memory bandwidth

| Feature | DMA | Cache Coherency | Shared Memory | Memory Bandwidth |
|---|---|---|---|---|
| Primary purpose | Data transfer | Data consistency | Buffer sharing | Data transfer capacity |
| Main benefit | Reduced CPU overhead | Correct computation | Reduced redundant copies | Higher potential throughput |
| Hardware involved | DMA engines | Caches and coherent interconnects | Memory and address mappings | DRAM and memory controllers |
| Software involvement | DMA configuration | Cache and ownership management | Buffer allocation and synchronization | Performance optimization |
| Impact on correctness | Correct data movement | Correct data visibility | Safe access and sharing | Mainly performance and deadline compliance |
| Typical problem | DMA timeout | Stale data | Race condition | Accelerator starvation |
| Linux mechanisms | DMA mapping API | DMA synchronization API | DMA-BUF | Performance counters and hardware QoS |

## Conclusion

DMA, cache coherency, shared memory and memory bandwidth form the foundation of efficient Embedded AI system architecture.

- **DMA** enables efficient movement of images, weights and tensors without continuous CPU intervention.
- **Cache coherency** ensures that processors and accelerators observe the correct data.
- **Shared memory** reduces redundant memory copies between hardware components.
- **Memory bandwidth** determines how quickly AI accelerators can receive and transfer data.
- **IOMMU** provides device address translation and memory isolation.
- **Synchronization** ensures that hardware and software access buffers at the correct time.

**The performance of an Embedded AI system depends not only on how fast it computes, but also on how efficiently it moves, shares, synchronizes and reuses data.**

#### Official learning resources

- [Linux Kernel — Dynamic DMA Mapping Guide](https://www.kernel.org/doc/html/latest/core-api/dma-api-howto.html)
- [Linux Kernel — DMA API](https://docs.kernel.org/core-api/dma-api.html)
- [Linux Kernel — DMA-BUF Buffer Sharing and Synchronization](https://docs.kernel.org/driver-api/dma-buf.html)
- [NERSC — Roofline Performance Model](https://docs.nersc.gov/tools/performance/roofline/)

The code examples demonstrate Linux driver programming concepts and are not complete hardware-specific accelerator drivers. Performance calculations are theoretical examples rather than measured hardware benchmarks.


### Edge AI career roadmap {M}

## Embedded AI Career Roadmap 2027: Beginner to Advanced

A complete roadmap for college students, freshers, embedded software engineers and experienced professionals who want to build a career in Embedded AI (Edge AI).

## 1. Complete learning roadmap

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 600" width="100%" style="max-width:540px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Complete Embedded AI learning roadmap"><rect x="10" y="4" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">01. Programming Fundamentals</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">C, C++, Python, Data Structures</text><path d="M170 50 V62 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="64" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">02. Embedded Systems</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">ARM, Microcontrollers, RTOS, Embedded Linux</text><path d="M170 110 V122 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="124" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">03. Mathematics for AI</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">Linear Algebra, Probability, Statistics</text><path d="M170 170 V182 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="184" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">04. Machine Learning</text><text x="170" y="217" text-anchor="middle" font-size="10" fill="currentColor">Regression, Classification, Neural Networks</text><path d="M170 230 V242 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="244" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="262" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">05. Deep Learning</text><text x="170" y="277" text-anchor="middle" font-size="10" fill="currentColor">CNN, Transformers, PyTorch, TensorFlow</text><path d="M170 290 V302 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="304" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="322" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">06. Embedded AI Deployment</text><text x="170" y="337" text-anchor="middle" font-size="10" fill="currentColor">TinyML, LiteRT, ONNX Runtime</text><path d="M170 350 V362 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="364" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="382" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">07. AI Hardware Architecture</text><text x="170" y="397" text-anchor="middle" font-size="10" fill="currentColor">GPU, NPU, DSP, TPU, SIMD, MAC</text><path d="M170 410 V422 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="424" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="442" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">08. Model Optimization</text><text x="170" y="457" text-anchor="middle" font-size="10" fill="currentColor">Quantization, Pruning, Compression</text><path d="M170 470 V482 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="484" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="502" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">09. AI System Software</text><text x="170" y="517" text-anchor="middle" font-size="10" fill="currentColor">Accelerator Drivers, DMA, IOMMU, CUDA</text><path d="M170 530 V542 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="544" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="562" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">10. Projects &amp; Interview Preparation</text><text x="170" y="577" text-anchor="middle" font-size="10" fill="currentColor">Real-world deployment, Profiling, Debugging</text></svg>

## 2. Programming fundamentals

**Duration: 4–6 weeks**

#### C programming

- Pointers and function pointers
- Structures, unions and bitfields
- Dynamic memory allocation
- Memory alignment and structure padding
- Bitwise operations
- Storage classes and volatile keyword
- Memory management
- Multithreading and synchronization

#### C++ programming

- Object-oriented programming
- STL containers
- Smart pointers and RAII
- Templates
- Move semantics
- Modern C++ fundamentals

#### Python programming

- Python fundamentals
- NumPy
- Pandas
- Matplotlib
- OpenCV
- Python scripting and automation

C and C++ are important for firmware, inference engines and performance-critical applications, while Python is widely used for model training, conversion and experimentation.

## 3. Embedded systems fundamentals

**Duration: 6–8 weeks**

| Topic | Concepts to learn |
|---|---|
| Computer architecture | CPU, registers, cache, memory hierarchy |
| ARM architecture | Cortex-M, Cortex-A, exception levels |
| Microcontrollers | STM32, ESP32, ARM-based MCUs |
| Communication protocols | UART, SPI, I2C, CAN |
| Interrupts | ISR, interrupt controllers, latency |
| DMA | Data transfer and cache coherency |
| RTOS | FreeRTOS, Zephyr, scheduling |
| Embedded Linux | Kernel, device tree, BSP, bootloader |
| Device drivers | MMIO, ioctl, interrupts, memory mapping |
| Power management | DVFS, clock gating, low-power modes |
| Debugging | GDB, JTAG, perf, ftrace |

## 4. Mathematics for artificial intelligence

**Duration: 2–3 weeks**

Focus on practical mathematics required to understand AI algorithms.

- Linear algebra: vectors, matrices, tensors and matrix multiplication
- Probability and statistics
- Mean, variance and standard deviation
- Derivatives and gradients
- Gradient descent
- Activation functions
- Convolution operations
- Floating-point and fixed-point arithmetic

Advanced mathematical expertise is not mandatory for every Embedded AI role, particularly firmware and accelerator driver development.

## 5. Machine learning fundamentals

**Duration: 3–4 weeks**

Learn how machine learning models are trained, evaluated and deployed.

| Topic | Concepts |
|---|---|
| Supervised learning | Classification and regression |
| Unsupervised learning | Clustering |
| Model training | Dataset, epochs, batches |
| Model evaluation | Accuracy, precision, recall, F1 score |
| Model optimization | Loss functions, gradient descent |
| Generalization | Overfitting and underfitting |
| Data processing | Normalization, feature extraction |
| Inference | Executing a trained model |

Recommended library: Scikit-learn.

**Practice project:** Train a machine learning model to detect abnormal temperature or vibration sensor readings.

## 6. Deep learning fundamentals

**Duration: 4–6 weeks**

Learn the following concepts:

- Artificial neural networks (ANN)
- Convolutional neural networks (CNN)
- Recurrent neural networks (RNN)
- LSTM
- Transformers and attention mechanisms
- Backpropagation
- Tensor operations
- Activation functions: ReLU, Sigmoid, Softmax
- Training versus inference
- Computer vision
- Object detection and image classification
- Large language model fundamentals

#### Important frameworks

- **PyTorch** — Model development, training and deployment.
- **TensorFlow** — Machine learning and neural network development.
- **OpenCV** — Image processing and computer vision applications.
- **ONNX** — Portable representation and exchange of AI models.

## 7. Embedded AI architecture

An Embedded AI system consists of multiple software and hardware layers.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 480" width="100%" style="max-width:540px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Embedded AI architecture"><rect x="10" y="4" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Application Layer</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">Robotics, ADAS, Computer Vision, IoT</text><path d="M170 50 V62 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="64" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Model</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">YOLO, MobileNet, CNN, Transformer</text><path d="M170 110 V122 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="124" width="320" height="45" rx="7" fill="#8b5cf6" fill-opacity=".09" stroke="#8b5cf6" stroke-opacity=".8"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Model Optimization &amp; Compilation</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">ONNX, Quantization, TVM, MLIR</text><path d="M170 170 V182 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="184" width="320" height="45" rx="7" fill="#8b5cf6" fill-opacity=".09" stroke="#8b5cf6" stroke-opacity=".8"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Inference Runtime</text><text x="170" y="217" text-anchor="middle" font-size="10" fill="currentColor">LiteRT, TensorRT, ONNX Runtime</text><path d="M170 230 V242 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="244" width="320" height="45" rx="7" fill="#2563eb" fill-opacity=".09" stroke="#2563eb" stroke-opacity=".8"/><text x="170" y="262" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Hardware-specific SDK</text><text x="170" y="277" text-anchor="middle" font-size="10" fill="currentColor">CUDA, QNN, CMSIS-NN</text><path d="M170 290 V302 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="304" width="320" height="45" rx="7" fill="#0891b2" fill-opacity=".09" stroke="#0891b2" stroke-opacity=".8"/><text x="170" y="322" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Operating System &amp; Drivers</text><text x="170" y="337" text-anchor="middle" font-size="10" fill="currentColor">Linux, RTOS, DMA, IOMMU, Interrupts</text><path d="M170 350 V362 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="364" width="320" height="45" rx="7" fill="#16a34a" fill-opacity=".09" stroke="#16a34a" stroke-opacity=".8"/><text x="170" y="382" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">AI Hardware</text><text x="170" y="397" text-anchor="middle" font-size="10" fill="currentColor">CPU, GPU, NPU, DSP, FPGA</text><path d="M170 410 V422 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="424" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="442" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Input Devices</text><text x="170" y="457" text-anchor="middle" font-size="10" fill="currentColor">Camera, Microphone, Sensors</text></svg>

## 8. AI hardware architecture

**Duration: 3–4 weeks**

Understand how different processors execute AI workloads.

- **CPU:** General-purpose processing and AI inference.
- **GPU:** Massively parallel computation.
- **NPU:** Dedicated neural network acceleration.
- **DSP:** Efficient signal and numerical processing.
- **TPU:** Specialized tensor computation.
- **FPGA:** Reconfigurable hardware acceleration.

#### Important hardware concepts

- Multiply-Accumulate (MAC) units
- Matrix multiplication engines
- Systolic arrays
- SIMD, ARM NEON and SVE
- Parallel processing
- Hardware acceleration
- SRAM and DRAM
- Cache coherency
- Memory bandwidth
- DMA and shared memory
- Fixed-point and floating-point arithmetic
- INT8, INT4, FP16, BF16 and FP32
- TOPS and FLOPS
- Performance per watt

## 9. AI model deployment on embedded devices

**Duration: 4–6 weeks**

Learn how to convert a trained AI model into a format suitable for embedded hardware.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 360" width="100%" style="max-width:540px;display:block;margin:1em auto;color:inherit" role="img" aria-label="AI model deployment flow"><rect x="10" y="4" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Train AI Model</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">PyTorch / TensorFlow</text><path d="M170 50 V62 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="64" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Export / Convert Model</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">ONNX / LiteRT</text><path d="M170 110 V122 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="124" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Optimize Model</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">Quantization / Compression</text><path d="M170 170 V182 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="184" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Deploy Inference Runtime</text><text x="170" y="217" text-anchor="middle" font-size="10" fill="currentColor">TensorRT / ExecuTorch / ONNX Runtime</text><path d="M170 230 V242 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="244" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="262" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Execute on Target Hardware</text><text x="170" y="277" text-anchor="middle" font-size="10" fill="currentColor">CPU / GPU / NPU / MCU</text><path d="M170 290 V302 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="304" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="322" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Benchmark and Debug</text><text x="170" y="337" text-anchor="middle" font-size="10" fill="currentColor">Latency / Accuracy / Power / Memory</text></svg>

#### Important AI deployment frameworks

| Framework | Application |
|---|---|
| LiteRT (TensorFlow Lite) | On-device AI inference |
| LiteRT for Microcontrollers | TinyML applications |
| ONNX Runtime | Cross-platform inference |
| TensorRT | NVIDIA GPU acceleration |
| ExecuTorch | On-device PyTorch deployment |
| CMSIS-NN | Optimized ARM Cortex-M inference |
| Qualcomm QNN / QAIRT | Qualcomm AI acceleration |
| Edge Impulse | End-to-end Edge AI development |
| OpenVINO | Intel hardware acceleration |
| Apache TVM | Machine learning compilation |

These frameworks cover different hardware architectures and deployment requirements. Engineers should choose frameworks according to their target platform rather than trying to master all of them.

## 10. AI model optimization

**Duration: 3–4 weeks**

Embedded devices have limited memory, processing power and battery capacity. Model optimization is therefore one of the most important Embedded AI skills.

| Technique | Purpose |
|---|---|
| Quantization | Reduce numerical precision and model size |
| Pruning | Remove unnecessary weights or connections |
| Knowledge distillation | Train smaller models using larger models |
| Operator fusion | Reduce intermediate operations |
| Memory tiling | Improve memory access efficiency |
| SIMD optimization | Execute multiple operations in parallel |
| Zero-copy buffers | Avoid unnecessary memory copies |
| Hardware offloading | Execute operations on accelerators |
| Graph optimization | Improve execution efficiency |
| KV cache optimization | Optimize transformer inference |

#### Example: Model quantization

Raw weight storage for a model with 10 million parameters

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 142" width="100%" style="max-width:540px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Raw weight storage: FP32 40 MB, FP16 20 MB, INT8 10 MB, INT4 5 MB"><text x="4" y="21" font-size="11" fill="currentColor">FP32</text><rect x="52" y="5" width="220" height="24" rx="4" fill="#64748b"/><text x="335" y="21" text-anchor="end" font-size="11" fill="currentColor">40 MB</text><text x="4" y="55" font-size="11" fill="currentColor">FP16</text><rect x="52" y="39" width="110" height="24" rx="4" fill="#3b82f6"/><text x="335" y="55" text-anchor="end" font-size="11" fill="currentColor">20 MB</text><text x="4" y="89" font-size="11" fill="currentColor">INT8</text><rect x="52" y="73" width="55" height="24" rx="4" fill="#0d9488"/><text x="335" y="89" text-anchor="end" font-size="11" fill="currentColor">10 MB</text><text x="4" y="123" font-size="11" fill="currentColor">INT4</text><rect x="52" y="107" width="27.5" height="24" rx="4" fill="#16a34a"/><text x="335" y="123" text-anchor="end" font-size="11" fill="currentColor">5 MB</text></svg>

Actual model size includes metadata and other overhead. Lower precision may affect accuracy and requires hardware support.

## 11. AI accelerator firmware and device drivers

**Duration: 6–8 weeks | Advanced specialization**

This section is particularly important for embedded Linux, semiconductor, firmware and system software engineers.

#### Topics to learn

- AI accelerator boot and initialization
- Linux accelerator device drivers
- PCIe and platform drivers
- MMIO register programming
- DMA buffer allocation
- IOMMU and SMMU
- Command queues and ring buffers
- User-space and kernel-space communication
- IOCTL interfaces
- Firmware communication
- Interrupt-driven job completion
- Memory sharing and DMA-BUF
- Hardware scheduling
- Synchronization and fences
- Accelerator reset and recovery
- Power and thermal management
- Accelerator virtualization
- SR-IOV and VFIO

#### AI accelerator execution flow

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 540" width="100%" style="max-width:540px;display:block;margin:1em auto;color:inherit" role="img" aria-label="AI accelerator execution flow"><rect x="10" y="4" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="31" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">1. User application submits inference request</text><path d="M170 50 V62 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="64" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="91" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">2. AI runtime prepares tensors and commands</text><path d="M170 110 V122 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="124" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="151" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">3. Kernel driver maps buffers for device access</text><path d="M170 170 V182 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="184" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="211" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">4. Driver submits commands to the hardware queue</text><path d="M170 230 V242 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="244" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="271" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">5. Accelerator fetches input using DMA</text><path d="M170 290 V302 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="304" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="331" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">6. NPU executes neural network operations</text><path d="M170 350 V362 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="364" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="391" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">7. Accelerator writes results to memory</text><path d="M170 410 V422 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="424" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="451" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">8. Interrupt notifies the driver of completion</text><path d="M170 470 V482 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="484" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="511" text-anchor="middle" font-size="10" font-weight="600" fill="currentColor">9. Runtime returns inference results to application</text></svg>

This is a representative execution flow; implementation varies according to accelerator architecture.

## 12. Best hardware platforms for learning Embedded AI

**ESP32-S3**

Beginner

TinyML, keyword spotting, sensor classification and low-power AI.

**STM32 development board**

Beginner to intermediate

MCU inference, RTOS, CMSIS-NN and sensor-based AI.

**Raspberry Pi 5**

Intermediate

Embedded Linux, computer vision and CPU-based inference.

**Raspberry Pi AI HAT+**

Intermediate to advanced

Dedicated AI acceleration and real-time object detection.

**NVIDIA Jetson Orin Nano**

Advanced

CUDA, TensorRT, robotics, computer vision and generative AI.

**NXP i.MX 93**

Advanced

Embedded Linux, ARM Ethos-U NPU and industrial AI.

Beginners can also start using an existing computer and pretrained models without purchasing any hardware.

## 13. Top 15 Embedded AI projects

| Project | Difficulty |
|---|---|
| Temperature anomaly detection | Beginner |
| Handwritten digit recognition | Beginner |
| Human activity recognition using accelerometer | Beginner |
| Voice keyword detection on STM32 | Beginner |
| Gesture recognition on ESP32 | Beginner |
| Face detection on Raspberry Pi | Intermediate |
| Real-time object detection using YOLO | Intermediate |
| Predictive maintenance using vibration sensors | Intermediate |
| Industrial product defect detection | Intermediate |
| AI-based smart surveillance camera | Intermediate |
| INT8 vs FP32 inference benchmarking | Advanced |
| GPU-accelerated inference using TensorRT | Advanced |
| Autonomous robot with Edge AI | Advanced |
| Simulated AI accelerator Linux device driver | Advanced |
| Small language model inference on embedded Linux | Advanced |

Every project should include source code, architecture documentation, deployment instructions, inference latency, memory consumption and accuracy measurements in its GitHub repository.

## 14. Embedded AI career paths

| Career path | Skills |
|---|---|
| TinyML / AI Firmware Engineer | C, C++, STM32, ESP32, RTOS, CMSIS-NN |
| Embedded AI Application Engineer | Python, C++, OpenCV, ONNX, LiteRT |
| AI Accelerator Driver Engineer | Linux kernel, DMA, PCIe, IOMMU, MMIO |
| AI Systems Software Engineer | C++, Linux, inference runtimes, memory management |
| GPU Software Engineer | CUDA, GPU architecture, parallel programming |
| NPU Firmware Engineer | Bare-metal, RTOS, accelerator architecture, command queues |
| AI Compiler Engineer | LLVM, MLIR, TVM, graph optimization |
| AI Performance Engineer | Profiling, quantization, SIMD, memory optimization |
| Robotics and Perception Engineer | ROS 2, computer vision, sensor fusion, Edge AI |
| Embedded ML Engineer | PyTorch, model training, optimization, deployment |

## 15. Companies working in Embedded AI

| Domain | Companies |
|---|---|
| Semiconductor | NVIDIA, Qualcomm, AMD, Intel, Arm |
| Microcontrollers | STMicroelectronics, NXP, Renesas, Texas Instruments, Nordic Semiconductor |
| AI accelerators | Hailo, SiMa.ai, Synaptics, Ambarella |
| Automotive AI | Bosch, Continental, Aptiv, Mobileye |
| Consumer electronics | Apple, Samsung, Google, Sony |
| Robotics | ABB, FANUC, Boston Dynamics |
| Industrial AI | Siemens, Honeywell, Schneider Electric |
| Aerospace and defence | Boeing, Airbus, Thales |

## 16. Six-month Embedded AI study plan

This accelerated study plan is suitable for candidates who already have basic programming or embedded systems knowledge.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 360" width="100%" style="max-width:540px;display:block;margin:1em auto;color:inherit" role="img" aria-label="Six-month Embedded AI study plan"><rect x="10" y="4" width="320" height="45" rx="7" fill="#64748b" fill-opacity=".09" stroke="#64748b" stroke-opacity=".8"/><text x="170" y="22" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Month 1: Programming &amp; Embedded Systems</text><text x="170" y="37" text-anchor="middle" font-size="10" fill="currentColor">C, C++, Python, ARM, Linux, RTOS</text><path d="M170 50 V62 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="64" width="320" height="45" rx="7" fill="#2563eb" fill-opacity=".09" stroke="#2563eb" stroke-opacity=".8"/><text x="170" y="82" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Month 2: Machine Learning &amp; Deep Learning</text><text x="170" y="97" text-anchor="middle" font-size="10" fill="currentColor">NumPy, neural networks, CNN, PyTorch</text><path d="M170 110 V122 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="124" width="320" height="45" rx="7" fill="#0891b2" fill-opacity=".09" stroke="#0891b2" stroke-opacity=".8"/><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Month 3: AI Deployment &amp; TinyML</text><text x="170" y="157" text-anchor="middle" font-size="10" fill="currentColor">LiteRT, ONNX, STM32, Raspberry Pi</text><path d="M170 170 V182 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="184" width="320" height="45" rx="7" fill="#0d9488" fill-opacity=".09" stroke="#0d9488" stroke-opacity=".8"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Month 4: Hardware Acceleration</text><text x="170" y="217" text-anchor="middle" font-size="10" fill="currentColor">GPU, NPU, CUDA, TensorRT, DMA</text><path d="M170 230 V242 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="244" width="320" height="45" rx="7" fill="#9333ea" fill-opacity=".09" stroke="#9333ea" stroke-opacity=".8"/><text x="170" y="262" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Month 5: Optimization &amp; Specialization</text><text x="170" y="277" text-anchor="middle" font-size="10" fill="currentColor">Quantization, profiling, drivers or computer vision</text><path d="M170 290 V302 m-4 -4 l4 4 l4 -4" fill="none" stroke="currentColor" opacity=".45"/><rect x="10" y="304" width="320" height="45" rx="7" fill="#16a34a" fill-opacity=".09" stroke="#16a34a" stroke-opacity=".8"/><text x="170" y="322" text-anchor="middle" font-size="12" font-weight="600" fill="currentColor">Month 6: Projects &amp; Interview Preparation</text><text x="170" y="337" text-anchor="middle" font-size="10" fill="currentColor">Portfolio, debugging, system design, coding</text></svg>

#### Estimated learning duration

| Candidate background | Estimated duration |
|---|---|
| College student with no programming experience | 9–12 months |
| Fresher with C/C++ knowledge | 6–9 months |
| Embedded firmware engineer | 4–6 months |
| Embedded Linux and device driver engineer | 3–6 months |
| Machine learning engineer | 4–6 months |

These estimates assume consistent hands-on learning of approximately 10–15 hours per week.

## 17. Free learning resources

| Resource | Link |
|---|---|
| Arm Edge AI learning guide | [Arm Developer](https://developer.arm.com/edge-ai/quickstart-guide) |
| PyTorch tutorials | [PyTorch](https://pytorch.org/tutorials/) |
| Google LiteRT | [Google AI Edge](https://developers.google.com/edge/litert) |
| TinyML | [LiteRT for Microcontrollers](https://developers.google.com/edge/litert/microcontrollers/overview) |
| Embedded ML course | [Edge Impulse](https://github.com/edgeimpulse/course-embedded-machine-learning) |
| NVIDIA AI development | [NVIDIA Developer](https://developer.nvidia.com/embedded) |
| ONNX Runtime | [ONNX Documentation](https://onnxruntime.ai/docs/) |
| Qualcomm AI | [Qualcomm Developer](https://www.qualcomm.com/developer/artificial-intelligence) |
| ARM CMSIS-NN | [GitHub](https://github.com/ARM-software/CMSIS-NN) |
| Linux kernel development | [Kernel Documentation](https://docs.kernel.org/) |

## 18. Embedded AI interview preparation

Candidates should prepare the following areas before appearing for an Embedded AI interview:

- Embedded C and C++ programming
- Operating systems and RTOS
- ARM and computer architecture
- Memory management and cache coherency
- Machine learning and neural network fundamentals
- AI hardware accelerator architecture
- Model deployment and quantization
- DMA, interrupts and IOMMU
- Multithreading and synchronization
- Performance optimization and debugging
- AI system design
- Real-world project architecture

## Frequently asked questions

**Can an embedded software engineer transition into AI?**

Yes. Embedded engineers can leverage their hardware, firmware, operating system and optimization knowledge to specialize in AI deployment, accelerator firmware, inference runtimes and device drivers.

**Is Python sufficient for Embedded AI?**

Python is sufficient for many model development and prototyping tasks, but C and C++ are important for production firmware, low-level software and resource-constrained systems.

**Is CUDA mandatory for Embedded AI?**

No. CUDA is primarily relevant to NVIDIA GPU platforms. Other hardware platforms use different acceleration frameworks.

**Do Embedded AI engineers need to train AI models?**

Not necessarily. Many Embedded AI engineers focus on deploying, optimizing and executing pretrained models efficiently on hardware.

**Can freshers learn Embedded AI?**

Yes. Freshers should begin with programming, embedded systems and basic machine learning before moving to TinyML and hardware acceleration.

**What is the difference between an AI engineer and an Embedded AI engineer?**

An AI engineer primarily focuses on model development, training and AI applications. An Embedded AI engineer focuses on running AI efficiently on physical devices under memory, processing, latency and power constraints.

## Final roadmap summary

**C/C++ → Python → Embedded Systems → ARM → Linux/RTOS → Machine Learning → Deep Learning → TinyML → Model Deployment → AI Accelerators → Model Optimization → Real-world Projects → Interview Preparation.**

Embedded AI is a multidisciplinary field. Candidates do not need to master every technology. Build strong fundamentals, select a specialization and develop practical projects that demonstrate the ability to deploy AI efficiently on real hardware.
