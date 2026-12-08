# ML-NIDS Review 1: Viva Preparation & Possible Professor Questions

This document contains 20 highly probable, in-depth questions your professor might ask after reading your Review 1 document. It also includes the technical topics you absolutely must learn to successfully defend your project.

---

## Part 1: Topics You MUST Learn for the Explanation

Before facing your professor, you must be comfortable speaking about these 4 core concepts without looking at your notes:

1. **The Stacking Ensemble Pipeline (XGBoost + Random Forest + Logistic Regression):**
   * *What to learn:* Understand the difference between Bagging (Random Forest builds independent trees) and Boosting (XGBoost builds sequential trees fixing past errors). Know that Logistic Regression acts as the "Meta-Learner" combining their answers.
2. **SMOTE (Synthetic Minority Over-sampling Technique):**
   * *What to learn:* Know that it does *not* just copy/paste existing minority data (which causes overfitting). Instead, it uses K-Nearest Neighbors mathematics to synthetically generate *new* data points between existing ones.
3. **SHAP (Explainable AI):**
   * *What to learn:* Know that SHAP stands for SHapley Additive exPlanations, derived from game theory. It calculates how much each feature (e.g., Packet Size) contributed to the final prediction (Malicious vs Benign), solving the "black-box" problem.
4. **Federated Learning (FL):**
   * *What to learn:* Understand that FL allows multiple clients to train the model locally and share only the mathematical weights (gradients) with the central server, not the raw network data. This protects privacy.

---

## Part 2: 20 In-Depth Viva Questions & Answers

### **Basic Project Understanding**
**1. Q: What is the main objective of your ML-NIDS project?**
**A:** The main objective is to detect cyberattacks on a network using machine learning. More specifically, we are addressing three major industry flaws: low detection of rare attacks (using SMOTE), lack of transparency (using SHAP XAI), and data privacy concerns (using Federated Learning).

**2. Q: Why did you choose the CICIDS2017 dataset over older datasets like KDD Cup 99?**
**A:** Older datasets like KDD99 are obsolete because they do not reflect modern network topologies, encrypted HTTPS traffic, or contemporary attack vectors. CICIDS2017 contains modern attacks like slowloris DDoS and Heartbleed, making our model applicable to today's networks.

**3. Q: What do you mean by "Feature Selection" in your pipeline?**
**A:** The dataset has over 70 features. We use Feature Selection to drop columns that have zero variance (meaning the value never changes across millions of rows) or highly correlated columns. This drastically reduces the dimensionality, making our inference speed much faster without losing accuracy.

### **Machine Learning & Architecture**
**4. Q: Why did you use a Stacking Ensemble instead of just a single Deep Learning model like CNN or LSTM?**
**A:** While Deep Learning yields high accuracy, it is incredibly slow and computationally heavy. In a real-world enterprise network handling gigabits of packets per second, deep learning is too slow. Our tree-based Stacking Ensemble (XGBoost + RF) achieves similar accuracy but with ultra-fast, millisecond latency.

**5. Q: Explain the difference between your Level-0 and Level-1 models.**
**A:** Level-0 consists of our base learners, Random Forest and XGBoost. They analyze the network features and output a probability of an attack. Level-1 is our Meta-Learner (Logistic Regression). It takes the probabilities from Level-0 and mathematically decides which base learner to trust more to make the final binary prediction.

**6. Q: Random Forest and XGBoost are both tree algorithms. How are they different?**
**A:** Random Forest uses **Bagging**—it builds hundreds of independent trees simultaneously to reduce variance. XGBoost uses **Boosting**—it builds shallow trees sequentially, where each new tree tries to fix the residual errors of the previous trees to minimize bias.

**7. Q: You mentioned your dataset has an extreme class imbalance (80% Benign). Why is this a problem?**
**A:** If 99% of traffic is Benign, a "dumb" model could just guess "Benign" every single time and achieve 99% accuracy, completely failing to catch the 1% of hackers. This is the Accuracy Paradox.

**8. Q: How exactly does SMOTE solve this class imbalance?**
**A:** SMOTE generates synthetic data for the minority attack classes. It selects a minority sample, finds its k-nearest neighbors in the feature space, and interpolates new data points mathematically between them, forcing the model to learn the attack boundaries.

### **Explainable AI (XAI)**
**9. Q: You state that your model solves the "Black-Box" problem. What is the black-box problem?**
**A:** Standard ML models output a prediction (e.g., "This IP is malicious") but cannot explain *why*. Network analysts cannot blindly trust an AI to block traffic without a reason. This lack of transparency is the black-box problem.

**10. Q: What is SHAP and how does it work in your system?**
**A:** SHAP is an Explainable AI framework based on cooperative game theory. It calculates the exact marginal contribution of every single network feature to the final prediction. If traffic is blocked, SHAP generates a visual graph proving that a specific feature (like extremely high Flow Duration) triggered the alert.

### **Federated Learning & Privacy**
**11. Q: Why did you implement Federated Learning?**
**A:** Modern privacy laws (like GDPR) and corporate policies prevent banks and hospitals from sharing their raw network traffic payloads with a central AI server. Federated Learning solves this privacy issue.

**12. Q: Explain the Federated Averaging (FedAvg) equation in your methodology.**
**A:** FedAvg is the algorithm the central server uses. Instead of collecting raw data, the server collects the locally trained model *weights* from the clients. It then mathematically averages those weights to create an updated, smarter global model, keeping all raw payloads strictly local.

### **Deployment & Productization**
**13. Q: What is the role of FastAPI in your architecture?**
**A:** FastAPI serves as our ultra-fast backend inference engine. It loads our trained `.pkl` ML model and exposes it as a RESTful API, allowing our frontend dashboard to send network data and instantly receive a threat prediction.

**14. Q: How would this system be deployed in a real corporate environment?**
**A:** We would containerize the system using Docker for consistency, and use Kubernetes to auto-scale the FastAPI inference pods. This ensures the system remains online even if the network is hit with a massive volume-based DDoS attack.

### **Advanced / Tricky Questions (Be Prepared!)**
**15. Q: If an attacker knows you are using Machine Learning, can they bypass your system?**
**A:** Yes, through Adversarial Machine Learning (AML), an attacker might slightly pad their packets or alter flow durations to trick the model. However, our Stacking Ensemble is highly robust against this because an attacker would have to simultaneously fool both a Bagging algorithm (RF) and a Boosting algorithm (XGBoost), which rely on different mathematical splits.

**16. Q: What do you do about infinite values in your dataset?**
**A:** If a network flow starts and ends in the exact same microsecond, dividing bytes by a time of zero creates an infinite value. We cap these infinite values at the 99th percentile maximum of that feature column to prevent mathematical instability in the ML algorithms.

**17. Q: Why do you apply a logarithmic transformation to features like Flow Duration?**
**A:** Features like Flow Duration are extremely right-skewed and span several orders of magnitude. A log transformation compresses this massive variance, creating a more normalized distribution that tree-based algorithms can process much more efficiently.

**18. Q: Why use Logistic Regression as the Meta-Learner instead of another Decision Tree?**
**A:** The base learners already handle the complex, non-linear relationships. We only need the Meta-Learner to linearly weigh their outputs (probabilities). Logistic Regression is extremely fast, highly interpretable, and prevents overfitting at Level-1.

**19. Q: The base paper used a K-Nearest Neighbor (KNN) algorithm for dynamic voting. Why did you remove it?**
**A:** KNN calculates the mathematical distance between a new point and *all* training points. This has a time complexity of $O(N^2)$, which introduces severe latency, making real-time Gigabit packet inspection impossible. We replaced it with our Logistic Meta-Learner.

**20. Q: Is your model detecting payload contents or just behavior?**
**A:** We are detecting behavior. We analyze statistical flow features (like bytes per second, packet length, TCP window size). We do *not* use Deep Packet Inspection (DPI) to read the actual payload contents, which is why our system works perfectly even on encrypted HTTPS traffic.
