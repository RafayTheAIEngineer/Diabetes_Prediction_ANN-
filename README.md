# 🩸 Diabetes Prediction using Deep Learning (ANN)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)
![Keras Tuner](https://img.shields.io/badge/Keras%20Tuner-Hyperband-red.svg)

## Live Demo
[My App](https://diabetes-ann.streamlit.app/)

## 📌 Project Overview
This project focuses on building a **Binary Classification Artificial Neural Network (ANN)** to predict the onset of diabetes based on diagnostic measures. The primary objective was to transition from traditional Machine Learning algorithms to Deep Learning, implementing advanced hyperparameter tuning and early stopping mechanisms to achieve 80%+ accuracy while strictly preventing model overfitting.

## 📊 Dataset Description
The model is trained on the **Pima Indians Diabetes Database**.
* **Goal:** Predict whether a patient has diabetes (Binary: `1` = Positive, `0` = Negative).
* **Key Features (8):** Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age.
* **Challenge:** The dataset contains missing values encoded as `0` (e.g., Blood Pressure = 0), which requires careful imputation, alongside an inherent class imbalance.

## 🛠️ Tech Stack & Architecture
* **Framework:** TensorFlow / Keras
* **Hyperparameter Optimization:** Keras Tuner (`Hyperband` algorithm)
* **Data Processing & Viz:** NumPy, Pandas, Matplotlib, Seaborn
* **Model Architecture:**
  * Fully connected Dense layers with `ReLU` activations.
  * **Output Layer:** 1 neuron with `Sigmoid` activation (outputting probabilities from 0.0 to 1.0).
* **Loss Function:** `binary_crossentropy`

## 🚀 Advanced Training & MLOps Pipeline
1. **Hyperparameter Tuning:** Utilized Keras Tuner to systematically search for the optimal number of hidden layers, neurons per layer, and learning rates, rather than relying on manual guesswork.
2. **Overfitting Prevention (Early Stopping):** Configured `EarlyStopping` monitoring the validation loss (`val_loss`) with a patience of 5 epochs. The model automatically restores the best weights from the optimal epoch, ignoring subsequent memorization.
3. **Threshold-Based Evaluation:** Shifted from standard class-based accuracy to probability-based evaluation, utilizing **Precision-Recall (PR) Curves** to better handle class imbalances.

## 📦 Final Production Model
After identifying the golden epoch (e.g., Epoch 4) where the validation loss reached its absolute minimum, the final architecture was **retrained on 100% of the dataset** for exactly that number of epochs. This ensures maximum data utilization for the production environment without the risk of overfitting.

## 💻 How to Run
1. Clone this repository:
```bash
   git clone [https://github.com/your-username/diabetes-ann-prediction.git](https://github.com/your-username/diabetes-ann-prediction.git)
```
2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the Jupyter Notebook to explore the EDA, model training, and advanced metric visualizations.


# 🤝 Let's Connect
If you found this project interesting or have any feedback, feel free to connect with me!
Let's connect on [LinkedIn](www.linkedin.com/in/abdulrafay-aiengineer).

GitHub: [GitHub Profile URL](https://github.com/RafayTheAIEngineer)