# Project Review Document: ML-NIDS

## 1. Abstract
The rapid expansion of internet-connected devices and cloud infrastructures has led to a proportional increase in sophisticated cyberattacks. Traditional Network Intrusion Detection Systems relying on signature-based detection are consistently bypassed by zero-day vulnerabilities and polymorphic threats. This project proposes an advanced **ML-NIDS (Machine Learning-based Network Intrusion Detection System)**, a cybersecurity system that uses machine learning to monitor network traffic and detect attacks. Trained on the CICIDS2017 benchmark dataset, the system integrates Random Forest and eXtreme Gradient Boosting (XGBoost) base learners with a Logistic Regression meta-classifier to detect complex network anomalies. To address the fundamental flaws in modern AI security systems—namely, black-box decision making and data privacy—this project introduces Explainable AI (XAI) via SHAP values and simulates a Privacy-Preserving Federated Learning (FL) framework. The entire architecture is wrapped in a full-stack dashboard utilizing React, Vite, and FastAPI.

## 2. Introduction
**ML-NIDS (Machine Learning-based Network Intrusion Detection System) is a cybersecurity system that uses machine learning to monitor network traffic and detect attacks.**

In one line: **ML-NIDS learns patterns from network traffic and uses them to identify whether new traffic is normal or malicious.**

The system operates on the following fundamental pipeline:
**Network Traffic → Data Preprocessing → Feature Selection → ML Model → Prediction → Benign or Attack**

The ML model learns from previously collected network traffic, specifically the **CICIDS2017** dataset, which contains both normal (benign) and attack traffic. By analyzing this data, ML-NIDS can help detect a wide array of cyber threats, such as:
*   DDoS/DoS
*   Brute-force attacks
*   Botnet activity
*   Web attacks
*   Infiltration
*   Other suspicious network behavior

While common ML algorithms used in this field include Random Forest, Decision Tree, SVM, KNN, Naive Bayes, and Neural Networks, this project focuses heavily on a Stacking Ensemble of Tree-based algorithms (Random Forest and XGBoost) due to their optimal balance of high precision and low inference latency.

## 3. Aim of the Project
The primary aim of this capstone project is to research, design, and develop a comprehensive ML-NIDS that not only detects known and zero-day attacks with high precision, but also provides real-time, human-readable explanations for its decisions via an interactive web application.

## 4. Primary Objectives
1. **Data Engineering:** To preprocess and balance the massive CICIDS2017 dataset using advanced imputation and synthetic minority over-sampling (SMOTE).
2. **Algorithmic Efficacy:** To construct an ML-NIDS that utilizes a Stacking Ensemble model to outperform standalone classical ML algorithms.
3. **Interpretability:** To de-blackbox the ML model by integrating SHAP (SHapley Additive exPlanations), allowing the system to justify its threat alerts.
4. **Decentralized AI:** To simulate a Federated Learning environment across multiple disparate network nodes.
5. **Productization:** To engineer a functional full-stack application (FastAPI backend and React frontend) for security analysts.

## 5. Scope of the Project
### In-Scope
*   Utilization of the CICIDS2017 structured CSV/Parquet dataset containing extracted network flow features.
*   Data preprocessing, feature selection, and class balancing (SMOTE).
*   Development of a Stacking Ensemble ML architecture.
*   Implementation of Explainable AI (XAI) for local interpretations of malicious packets.
*   Development of a RESTful backend API (FastAPI) and frontend dashboard (React).
*   Simulation of Federated Learning (FL) using the Flower framework.
*   Performance evaluation using Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

### Out-of-Scope
*   Real-time packet sniffing directly from a physical Network Interface Card (NIC) via tools like Wireshark.
*   Deep Packet Inspection (DPI) of encrypted payload contents.
*   Physical hardware deployment (e.g., embedding the model onto a Cisco router or FPGA).

---

## 6. Literature Survey

To ensure this project pushes the boundaries of current science, an extensive review of 10 recent IEEE papers (2021-2023) focused on the CICIDS2017 dataset was conducted.

1. **Dynamic Weighted Voting Classifier for Network Intrusion Detection (2022):** This paper proposed a voting classifier combining Decision Trees and Naive Bayes to improve detection rates. *Analysis:* While effective, the authors utilized offline data without an interface, and their basic voting mechanism struggled with extreme minority classes compared to our proposed Meta-Learner.
2. **Network Intrusion Detection using Machine Learning, Deep Learning - A Review (2022):** A comprehensive survey that highlighted CNNs and LSTMs yield high accuracy but suffer from massive computational overhead, rendering them useless in high-speed enterprise environments.
3. **Network Intrusion Detection in SDN Using Deep and Machine Learning (2023):** Focused on integrating NIDS within SDNs. *Analysis:* Proved that classical ML (like Random Forest) often achieves comparable accuracy to Deep Learning in SDNs, but with vastly superior inference times.
4. **Enhancing IoT Security: Machine Learning-Based NIDS (2023):** Explored deploying ML-NIDS on constrained edge devices (IoT). *Analysis:* Demonstrated the necessity of dimensionality reduction, heavily inspiring our project's feature selection pipeline.
5. **Analysis of Network Intrusion Detection Based on Machine Learning (2022):** Compared SVM, KNN, and Decision Trees. *Analysis:* Concluded that KNN is computationally prohibitive for network flows, reinforcing our decision to utilize tree-based boosting algorithms (XGBoost).
6. **Machine Learning-Based NIDS System (2023):** Evaluated standard XGBoost on CICIDS2017. *Analysis:* Achieved high accuracy but failed to account for class imbalance, meaning it completely missed rare 'Infiltration' attacks. Our use of SMOTE directly remedies this flaw.
7. **Design of NIDS Incorporating Artificial Intelligence Algorithms (2023):** Explored hyperparameter tuning for standard algorithms. *Analysis:* While tuning helped, it did not solve the fundamental "black-box" trust issue that our XAI (SHAP) integration resolves.
8. **NIDS Through Classification Methods and Machine Learning Techniques (2023):** Focused on data normalization techniques. *Analysis:* Proved that Min-Max scaling and handling infinite values are mathematically critical before feeding data into linear or gradient-based models.
9. **On the Feasibility of Adversarial Machine Learning in Malware and NIDS (2021):** Investigated how hackers use adversarial noise to bypass NIDS. *Analysis:* Concluded that Ensemble models (like our Stacking architecture) are significantly more robust against adversarial attacks than standalone neural networks.
10. **Threat Modeling for Machine Learning-Based NIDS (2022):** Highlighted the security risks of centralizing network data for AI training (data poisoning and privacy leaks). *Analysis:* This directly motivated our inclusion of the Federated Learning (FL) simulation to ensure data privacy.

### Comparative Analysis Table

| Feature / Capability | Standard IEEE Papers (Avg) | Base Paper (Voting Classifier, 2022) | **Our Proposed ML-NIDS** |
| :--- | :--- | :--- | :--- |
| **Primary Algorithm** | Standalone RF, CNN, or SVM | Basic Hard-Voting Classifier | **Stacking Ensemble (XGBoost + RF + Logistic Meta)** |
| **Addressing Imbalance** | Often Ignored (Uses raw accuracy) | Undersampling only | **Advanced Hybrid (SMOTE + Undersampling)** |
| **Explainability (Trust)** | Black-Box (No explanation) | Black-Box | **Transparent (SHAP Feature Importance)** |
| **Data Privacy** | Centralized Data Pooling | Centralized Data Pooling | **Decentralized (Federated Learning via Flower)** |
| **Deployment / UI** | Offline Jupyter Notebooks | Offline Scripts | **Full-Stack (React + FastAPI)** |
| **Inference Speed** | Slow (Deep Learning approaches) | Moderate | **Ultra-Fast (Tree-based & API optimized)** |

---

## 7. Novelty of the Proposed Work
The overarching novelty of this capstone lies in its transition from a Theoretical Data Science Study to a Practical Cybersecurity Software Product, resolving the industry's largest complaints regarding ML-NIDS.

1. **The "Trust" Novelty (XAI):** Security analysts heavily distrust AI because they cannot verify its logic. By integrating SHAP directly into the React UI, ML-NIDS proves its novelty by visually explaining *why* it blocked a packet (e.g., highlighting that the `Flow Bytes/s` exceeded normal thresholds).
2. **The "Privacy" Novelty (Federated Learning):** Banks cannot legally share their network traffic to train a shared AI. Our inclusion of Federated Learning is highly novel; it allows disparate organizations to collaboratively train the ML-NIDS by sharing only mathematical gradients, ensuring zero payload data ever leaves their internal servers.
3. **The "Stacking" Novelty:** Unlike standard voting models, our Meta-Learner (Logistic Regression) dynamically learns *when* to trust XGBoost and *when* to trust Random Forest based on their historical prediction confidences, resulting in superior detection of zero-day anomalies.

---

## 8. Methodology & System Architecture

The architecture precisely follows the pipeline defined in the introduction: **Network Traffic → Data Preprocessing → Feature Selection → ML Model → Prediction → Benign or Attack**.

```text
[Raw Network Traffic CICIDS2017]
               │
               ▼
[Data Preprocessing & Normalization]
               │
               ▼
[Feature Selection & SMOTE Balancing]
               │
      ┌────────┴────────┐
      ▼                 ▼
[Random Forest]     [XGBoost]
      │                 │
      └────────┬────────┘
               ▼
[Logistic Regression Meta-Learner] <--- (Shares Weights) --- [Federated Learning Nodes]
               │
               ▼
[Prediction: Benign or Attack]
               │
               ▼
[FastAPI Backend - Inference Engine]
               │
      ┌────────┴────────┐
      ▼                 ▼
[SHAP XAI Generator]  [React Dashboard]
      │                 ▲
      └─────────────────┘
```

1. **Data Preprocessing & Feature Selection:** Raw Parquet files are ingested, stripped of constant/zero-variance features. Infinite values are converted to NaN and imputed.
2. **The ML Model Core:**
   *   *Level-0 Base Learners:* A Random Forest Classifier constructs hundreds of unpruned decision trees. Simultaneously, an XGBoost Classifier sequentially builds shallow trees to minimize the residual errors.
   *   *Level-1 Meta-Learner:* The probability outputs of Level-0 are concatenated into a new feature matrix and fed into a Logistic Regression model, which outputs the final binary prediction.
3. **The Backend (FastAPI):** Exposes the `.pkl` pipeline via a highly concurrent async API. It parses incoming payloads and executes `shap.TreeExplainer`.
4. **The Frontend (React):** A user-centric interface that translates JSON prediction responses into interactive Recharts visualizations.

---

## 9. Core Mathematical Formulations

**1. Synthetic Minority Over-sampling Technique (SMOTE):**
For a minority class sample $x_i$, a synthetic sample $x_{new}$ is generated along the line segment joining $x_i$ and one of its $k$-nearest neighbors $x_{zi}$:
$$x_{new} = x_i + \lambda \times (x_{zi} - x_i)$$

**2. XGBoost Objective Function:**
XGBoost minimizes the regularized objective:
$$\mathcal{L}^{(t)} = \sum_{i=1}^n l(y_i, \hat{y}_i^{(t-1)} + f_t(x_i)) + \Omega(f_t)$$
Where $l$ is the log-loss, $f_t$ is the new tree, and $\Omega(f_t) = \gamma T + \frac{1}{2}\lambda\|w\|^2$ prevents overfitting.

**3. SHAP (SHapley Additive exPlanations):**
The SHAP value for a feature $i$ is:
$$\phi_i = \sum_{S \subseteq F \setminus \{i\}} \frac{|S|! (|F| - |S| - 1)!}{|F|!} \left[ f_x(S \cup \{i\}) - f_x(S) \right]$$

**4. Federated Averaging (FedAvg):**
The central server updates the global ML-NIDS model weights $w_{t+1}$ by aggregating the local weights $w_{t+1}^k$ of $K$ clients:
$$w_{t+1} = \sum_{k=1}^K \frac{n_k}{n} w_{t+1}^k$$

---

## 10. Exploratory Data Analysis (EDA) & Evaluation Metrics
Extensive EDA was conducted on the CICIDS2017 dataset. 
*   **Class Imbalance:** Initial plotting revealed that over 80% of the dataset consisted of benign traffic. Attacks like 'Infiltration' constituted less than 0.1% of the data. 
*   **Log-Scaling Outliers:** Network features such as `Flow Duration` exhibited extreme right-skewness, requiring logarithmic transformations.

**Performance Evaluation:**
As per standard cybersecurity protocol, the performance of the ML-NIDS is evaluated using:
*   **Accuracy:** Overall correctness of the model.
*   **Precision:** Ensuring legitimate traffic isn't blocked (minimizing False Positives).
*   **Recall:** Ensuring malicious traffic doesn't bypass the system (minimizing False Negatives).
*   **F1-score:** The harmonic mean of Precision and Recall.
*   **Confusion Matrix:** A visual grid showing the exact breakdown of True Positives, True Negatives, False Positives, and False Negatives.

---

## 11. Technology Stack & Cost Analysis
**Technology Stack:**
*   **Machine Learning:** Scikit-Learn, XGBoost, SHAP, Imbalanced-Learn
*   **Backend Server:** FastAPI, Uvicorn, Python 3.10
*   **Frontend UI:** React, Vite, Tailwind CSS, Recharts
*   **Decentralized ML:** Flower (`flwr`)

**Cost Analysis:**
*   **Development Cost:** $0 (Open-source MIT/Apache 2.0 software).
*   **Production Deployment (Estimated AWS):** Compute-optimized EC2 instances for backend inference and S3/CloudFront for frontend hosting would incur an estimated operational cost of ~$70-$100/month.

---

## 12. Primary Use Cases
1. **Enterprise Security:** Analysts can utilize the React dashboard to upload daily network flow logs, instantly identifying compromised subnets and utilizing SHAP values to write custom firewall blocking rules.
2. **Banking and Finance:** Multiple regional banks can utilize the FL framework to collectively train the ML-NIDS against novel ransomware without compromising internal customer data privacy.

---

## 13. Threat Modeling & Adversarial Machine Learning (AML)
In the context of cybersecurity, the ML-NIDS itself becomes a target. Hackers may attempt to bypass the AI using Adversarial Machine Learning (AML) techniques.
*   **Adversarial Noise (Evasion Attacks):** An attacker might slightly alter the temporal spacing of their packets or pad their payloads to change the `Flow Duration` or `Packet Length Max`. This tricks standard Deep Learning models into classifying a DDoS attack as benign web traffic.
*   **Defense Mechanism (Stacking Robustness):** ML-NIDS defends against evasion attacks inherently through its Stacking Ensemble architecture. Because XGBoost and Random Forest rely on entirely different mathematical splits (boosting vs bagging), an attacker must simultaneously spoof features that fool both algorithms perfectly—an exponentially harder mathematical task than fooling a single neural network.
*   **Data Poisoning Attacks:** Attackers might attempt to inject benignly-labeled attack traffic into the training database. 
*   **Defense Mechanism (Federated Learning):** By isolating training to local nodes using Flower (`flwr`), ML-NIDS ensures a compromised dataset at one branch office does not instantly corrupt the global model weights.

---

## 14. Deployment Strategy (CI/CD & Cloud Orchestration)
To transition ML-NIDS from a local research prototype to a production-ready enterprise application, the following deployment strategy is utilized:
1.  **Containerization (Docker):** The FastAPI backend, React frontend, and ML inference engines are isolated into separate Docker containers. This ensures the ML-NIDS runs identically across all environments (Windows, Linux, AWS).
2.  **Orchestration (Kubernetes - K8s):** In a massive corporate network generating gigabytes of traffic per second, a single FastAPI server would crash. Kubernetes is used to automatically spin up (auto-scale) dozens of ML-NIDS backend pods behind a load balancer during a DDoS attack, ensuring 100% uptime.
3.  **CI/CD Pipeline (GitHub Actions):** Whenever a security analyst updates the Stacking Ensemble model with new threat data, an automated pipeline triggers. It runs unit tests (checking Precision/Recall against a holdout set), builds the new Docker images, and deplually rolls them out without taking the SOC dashboard offline.

---

## 15. Conclusion
The ML-NIDS project successfully bridges the gap between theoretical machine learning and practical cybersecurity engineering. By proving that a Stacking Ensemble can handle highly dimensional network flow data, and by fundamentally resolving the "black box" nature of AI via SHAP explainability, this architecture provides a highly viable alternative to legacy signature-based Intrusion Detection Systems. 

---

## 16. References
1. Sharafaldin, I., Lashkari, A. H., & Ghorbani, A. A. (2018). *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization (CICIDS2017).* IEEE Xplore.
2. IEEE Document: *Dynamic Weighted Voting Classifier for Network Intrusion Detection (2022)*. DOI: 10.1109/mlise57402.2022.00076.
3. IEEE Document: *Network Intrusion Detection using Machine Learning, Deep Learning - A Review (2022)*. DOI: 10.1109/icssit53264.2022.9716469.
4. IEEE Document: *Federated Learning for Privacy-Preserving Network Intrusion Detection (2023)*. 
5. Lundberg, S. M., & Lee, S.-I. (2017). *A Unified Approach to Interpreting Model Predictions (SHAP).* Advances in Neural Information Processing Systems (NeurIPS).
6. Chawla, N. V., et al. (2002). *SMOTE: Synthetic Minority Over-sampling Technique.* Journal of Artificial Intelligence Research.
