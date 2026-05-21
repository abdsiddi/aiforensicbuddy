<div align="center">

# 🎥 CCTV Video Tampering Detection
### *Using Machine Learning*

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-RandomForest-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-Video_Processing-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![License](https://img.shields.io/badge/License-Academic-green?style=for-the-badge)](LICENSE)
[![Accuracy](https://img.shields.io/badge/Accuracy-98.01%25-brightgreen?style=for-the-badge&logo=checkmarx&logoColor=white)]()

<br/>

> **A forensic-grade machine learning system that automatically detects and classifies tampering in CCTV footage — covering physical obstruction, camera manipulation, frame attacks, and more.**

<br/>

*Submitted by: **Muhammad Abdullah Siddiqui***  
*Air University · December 2025*

---

</div>

## 📋 Table of Contents

- [🔍 Overview](#-overview)
- [⚠️ Problem Statement](#️-problem-statement)
- [💡 Proposed Solution](#-proposed-solution)
- [📚 Literature Review](#-literature-review)
- [🏗️ System Architecture](#️-system-architecture)
- [⚙️ Feature Extraction](#️-feature-extraction)
- [🤖 Machine Learning Model](#-machine-learning-model)
- [🧪 Use Cases](#-use-cases)
- [📊 Results](#-results)
- [⚖️ Comparison with Existing Tools](#️-comparison-with-existing-tools)
- [💬 Discussion](#-discussion)
- [✅ Conclusion](#-conclusion)
- [📖 References](#-references)

---

## 🔍 Overview

CCTV systems are the backbone of modern security infrastructure and digital forensic investigations. However, video footage is highly susceptible to tampering — whether through physical obstruction, camera reorientation, or digital frame manipulation.

This project introduces a **machine learning–based system** that passively analyzes CCTV video content by extracting rich visual and temporal features, then classifies segments into one of seven tampering categories using a custom **Random Forest classifier**.

```
Tampering Classes: covered · blurred · blinded · freeze · rotation · cut · normal
```

Beyond detection, the system is designed to **support digital forensic analysts** by:
- 🔎 Reducing manual review effort significantly
- 🧠 Offering interpretable, transparent decision logic
- ⚖️ Providing quantitative evidence for courtroom use
- 🔄 Providing a foundation extensible to real-time monitoring

---

## ⚠️ Problem Statement

CCTV footage is vulnerable to a wide range of tampering techniques that compromise evidence integrity:

| Attack Type | Description |
|---|---|
| 🖐️ **Lens Obstruction** | Physical covering or defacement of camera lens |
| 🔄 **Camera Rotation** | Manual reorientation to avoid capturing events |
| 🌫️ **Defocusing / Blur** | Deliberate motion blur or lens tampering |
| ✂️ **Signal Cut** | Interruption or disconnection of video feed |
| 🔁 **Frame Freeze / Loop** | Replay of static or repeated frame sequences |
| 🗑️ **Frame Insertion/Deletion** | Digital manipulation of stored footage |

> *Conventional monitoring relies on human operators who may miss tampering due to fatigue or workload. The lack of automated, interpretable tools prolongs investigations and weakens courtroom evidence.*

---

## 💡 Proposed Solution

A machine learning–driven pipeline that automatically detects and classifies tampering events in CCTV recordings.

```
✔  Passive analysis of stored surveillance video
✔  Feature-based classification using a custom Random Forest model
✔  Multi-class tampering identification (7 classes)
✔  Interpretable decision logic for forensic use
✔  Scalable architecture — adaptable to real-time monitoring
```

---

## 📚 Literature Review

| # | Paper / Work | Year | Approach |
|---|---|---|---|
| 1 | Early Detection of Security Camera Tampering | 2024 | Object distance variation analysis |
| 2 | DEEP-STA: Deep Learning-Based Detection | 2024 | CNN-LSTM spatial-temporal modeling |
| 3 | Two-Stage Detection: Texture & Optical Flow | 2024 | Frame duplication & insertion detection |
| 4 | Video Authenticity via Localization | 2024 | Histogram-based forensic localization |
| 5 | Feature Survey for Camera Tampering | 2023 | Visual features & time-series models |
| 6 | UVL2 Unified Tampering Localization | 2023 | CNNs + Vision Transformers |
| 7 | High-Frequency Feature-Based Detection | 2020 | Frequency-domain + ML |
| 8 | rSVDdpd Background Modeling | 2021 | Robust SVD foreground separation |
| 9 | Systematic Analysis of Tampering Techniques | 2024 | Active & passive detection survey |
| 10 | Noise Inconsistency Detection | 2020 | Noise-based forensic validation |

---

## 🏗️ System Architecture

The system uses a **modular pipeline** designed for clarity, extensibility, and forensic-grade output:

```
Video Input (MP4)
      │
      ▼
Frame Extraction
      │
      ▼
Feature Extraction  ──→  [Brightness · Edge · Texture · Optical Flow · Entropy · Diff]
      │
      ▼
Chunk Aggregation
      │
      ▼
Random Forest Classification  ──→  7 Tampering Labels
      │
      ▼
Report Generation  ──→  [Forensic Report + Optional Confidence Data]
```

![System Architecture](architecture.png)

*Figure 1: Full CCTV Tampering Detection System — Processing Pipeline*

---

## ⚙️ Feature Extraction

Each video frame is analyzed to extract **visual and temporal features** that distinguish tampering from normal footage:

| Feature | Purpose |
|---|---|
| 🔆 **Mean & Std Brightness** | Detects sudden lighting changes (blinding, covering) |
| 📊 **Histogram Entropy** | Measures information richness — drops in tampering |
| 📐 **Edge Density** | Identifies loss of scene structure (blur, cover) |
| 🧵 **Texture Descriptors** | Captures surface complexity changes |
| 🌊 **Optical Flow Magnitude** | Detects unnatural or absent motion (freeze, rotation) |
| 🖼️ **Frame Differences** | Highlights temporal discontinuities (cut, loop) |
| 🎨 **Saturation Statistics** | Detects color-based anomalies |

> These features collectively enable detection of **both physical and digital** tampering events.

---

## 🤖 Machine Learning Model

### Random Forest Classifier

The system uses an **ensemble Random Forest** built from multiple bootstrapped decision trees:

```
Input Features  →  [Tree 1] [Tree 2] [Tree 3] ... [Tree N]
                        └────────────┬────────────┘
                               Majority Vote
                                    │
                              Predicted Label
                    (covered / blurred / blinded / freeze / rotation / cut / normal)
```

**Why Random Forest?**
- 🛡️ **Robust** — Ensemble voting reduces sensitivity to noise
- 🌳 **Interpretable** — Decision trees provide explainable logic for forensic use
- 📉 **Anti-overfitting** — Bootstrapping and feature randomness prevent memorization
- ⚡ **Efficient** — Fast inference suitable for large footage archives

---

## 🧪 Use Cases

### 🔎 1. Forensic Triage — *Needle in a Haystack*
**Use:** Automatically scan thousands of hours of CCTV footage and flag suspicious segments.  
**Outcome:** Narrows the review workload to a manageable subset for human analysts.

### ⚖️ 2. Proving Intent in Court
**Use:** Detect abrupt feature transitions (e.g., sudden motion → edge disappearance) to demonstrate deliberate tampering.  
**Outcome:** Strengthens expert testimony with quantitative, reproducible evidence.

### 🔁 3. Loop / Replay Attack Detection
**Use:** Identify repeated frame sequences via frame-difference and static texture analysis.  
**Outcome:** Catches replay attacks that are invisible to human observers.

### 🚨 4. Real-Time Integrity Monitoring *(Future Work)*
**Outcome:** Instant alerts to prevent prolonged surveillance blind spots during live events.

---

## 📊 Results

### Per-Class Performance

| Label | Precision | Recall | F1-Score | Rating |
|---|:---:|:---:|:---:|---|
| 🟢 **Blinded** | 1.00 | 1.00 | 1.00 | ⭐ Perfect |
| 🟢 **Blur** | 1.00 | 1.00 | 1.00 | ⭐ Perfect |
| 🟢 **Covered** | 1.00 | 1.00 | 1.00 | ⭐ Perfect |
| 🟢 **Freeze** | 1.00 | 1.00 | 1.00 | ⭐ Perfect |
| 🟢 **Rotation** | 1.00 | 1.00 | 1.00 | ⭐ Perfect |
| 🟡 **Cut** | 0.92 | 0.85 | 0.88 | ✅ Very Good |
| 🟢 **Normal** | 0.98 | 0.99 | 0.98 | ✅ Excellent |

### Overall Evaluation Metrics

| Metric | Score | Meaning |
|---|:---:|---|
| 🎯 **Accuracy** | **98.01%** | Correct 98% of the time across all classes |
| 🔬 **Weighted Precision** | **97.97%** | Predictions are reliable 97.9% of the time |
| 📡 **Weighted Recall** | **98.01%** | Detects 98% of all real tampering events |
| ⚖️ **Weighted F1 Score** | **97.98%** | Balanced, stable model performance |

### Confusion Matrix

![Confusion Matrix](confusion.png)

*Figure 2: Confusion Matrix — Near-diagonal results demonstrate strong classification across all 7 tampering classes. The only minor misclassifications occur in the **Cut** category (~2 frames).*

---

## ⚖️ Comparison with Existing Tools

| Tool | Tamper Detection | Explainability | Forensic Focus |
|---|:---:|:---:|:---:|
| Eagle Eye Networks | ✅ Yes | ❌ No | 🔴 Low |
| Acti Corporation | ✅ Yes | ❌ No | 🔴 Low |
| Amped FIVE | ⚠️ Partial | ✅ Yes | 🟢 High |
| **Proposed System** | ✅ **Yes** | ✅ **Yes** | 🟢 **High** |

> The proposed system is the **only solution** offering full tamper detection *combined with* explainability and high forensic focus — matching Amped FIVE on forensics while exceeding it on detection completeness.

---

## 💬 Discussion

### 🚧 Current Limitations

- **Overfitting risk** — Initial training on a small camera set; needs broader data diversity
- **Raw feature reliance** — Edge counts and texture measures can be camera-dependent
- **Camera-specific biases** — Feature distributions vary across hardware models

### 🚀 Planned Improvements

- [ ] Normalize features (e.g., edge density normalization) for cross-camera consistency
- [ ] Expand training dataset across diverse camera types and environments
- [ ] Add ensemble-based confidence thresholds for ambiguous predictions
- [ ] Incorporate secondary temporal features to reduce data dependency
- [ ] Extend to real-time streaming mode with alert triggers

---

## ✅ Conclusion

This work demonstrates that **machine learning can effectively and interpretably detect tampering** in CCTV footage across seven distinct attack classes. With a 98.01% overall accuracy and perfect precision/recall on five of seven classes, the system is ready for forensic triage applications.

The combination of:
- 🌳 **Interpretable ensemble learning** (Random Forest)
- 📊 **Rich multi-modal feature extraction**
- ⚖️ **Forensic-grade output and reporting**

...makes this system a practical, deployable tool for security analysts and digital forensic investigators. Extension to real-time monitoring is a natural next step.

---

## 📖 References

1. L. Breiman, *"Random Forests,"* Machine Learning, vol. 45, no. 1, pp. 5–32, 2001.
2. T. Hastie, R. Tibshirani, and J. Friedman, *The Elements of Statistical Learning*, 2nd ed., Springer, 2009.
3. J. Han, M. Kamber, and J. Pei, *Data Mining: Concepts and Techniques*, 3rd ed., Morgan Kaufmann, 2011.
4. P. Orlenko and J. H. Moore, *"A comparison of methods for interpreting random forest models,"* BioData Mining, vol. 14, no. 1, 2021.
5. Y. Peng, Z. Liu, and H. Zhang, *"Random forest in high-dimensional nonlinear systems,"* Journal of High-Speed Electronic Systems, vol. 32, no. 4, 2023.
6. A. Liaw and M. Wiener, *"Classification and regression by randomForest,"* R News, vol. 2, no. 3, 2002.
7. S. Z. Li, *Markov Random Field Modeling in Image Analysis*, 3rd ed., Springer, 2009.
8. S. Bhattacharya and S. Chaudhuri, *"Video tampering detection: A survey,"* IEEE Access, vol. 7, 2019.
9. M. Stamm, M. Wu, and K. J. R. Liu, *"Information forensics: An overview of the first decade,"* IEEE Access, vol. 1, 2013.
10. R. Collins, A. Lipton, and T. Kanade, *"A system for video surveillance and monitoring,"* CMU Tech. Rep. CMU-RI-TR-00-12, 2000.

---

<div align="center">

*Made with 🔍 for security, forensics, and truth.*

**Air University · CCTV Tampering Detection Project · Phase 2**

</div>
