# CDC-X-Yhills-Open-Project-2025-2026
A Real Estate Analytics firm aims to improve its valuation framework by developing a Multimodal Regression Pipeline that predicts property market value using both tabular data and satellite imagery.

# Satellite Imagery Based Property Valuation
### Multimodal Regression using Tabular Data and CNNs

This repository contains the complete implementation of a **multimodal property price prediction system** that integrates **structured housing data** with **satellite imagery** to estimate real estate market value.

The project combines **deep learning (CNNs)** for visual feature extraction and **MLP-based regression** for tabular data, enabling the model to capture both numerical attributes and environmental context such as neighborhood layout and surroundings.

---

## 📌 Project Objectives

- Predict property prices using a **multimodal regression framework**
- Programmatically fetch satellite images using latitude–longitude coordinates
- Perform **EDA and feature engineering** on housing data
- Train a **custom CNN (not frozen)** on satellite images
- Fuse image and tabular features for improved prediction accuracy
- Provide **model explainability** using Grad-CAM
- Compare tabular-only, image-only, and multimodal models

---

## 🧠 Model Architecture

Satellite Image ──► CNN ──► Image Embedding (256-d)
│
├──► Concatenation ──► Fully Connected Layers ──► Price
│
Tabular Data ──► MLP ──► Tabular Embedding (64-d)

yaml
Copy code

- CNN: Custom-trained convolutional neural network  
- Tabular Model: Multi-layer perceptron (MLP)  
- Fusion Strategy: Late fusion via embedding concatenation  
- Output: Continuous price prediction  

---

## 📂 Repository Structure

Satellite_Property_Valuation/
│
├── data_fetcher.py # Fetches satellite images via Google Maps API
├── preprocessing.ipynb # EDA, data cleaning & feature engineering
├── model_training.ipynb # Multimodal CNN + MLP training pipeline
├── README.md # Project documentation
│
├── images/ # Downloaded satellite images
│ ├── 0.png
│ ├── 1.png
│ └── ...
│
├── X_tab_train.npy # Preprocessed tabular training features
├── X_tab_val.npy # Preprocessed tabular validation features
├── y_train.npy # Training labels (log-price)
├── y_val.npy # Validation labels (log-price)
│
├── enrollno_final.csv # Final test predictions
└── enrollno_report.pdf # Final project report (PDF)

yaml
Copy code

---

## 🛠️ Tech Stack

- **Python**
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Deep Learning**: PyTorch
- **Image Processing**: PIL, OpenCV
- **Machine Learning Metrics**: Scikit-learn
- **Explainability**: Grad-CAM
- **API**: Google Maps Static API

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-github-repo-link>
cd Satellite_Property_Valuation
2️⃣ Install Required Libraries
bash
Copy code
pip install numpy pandas matplotlib seaborn scikit-learn
pip install torch torchvision pillow opencv-python pytorch-grad-cam geopy
3️⃣ Google Maps API Configuration
Create a project in Google Cloud Console

Enable Maps Static API

Enable Billing

Generate an API key

Add the key in data_fetcher.py:

python
Copy code
API_KEY = "YOUR_GOOGLE_MAPS_API_KEY"
🚀 How to Run the Project
Step 1: Download Satellite Images
bash
Copy code
python data_fetcher.py
This script:

Reads latitude & longitude from the dataset

Downloads satellite images

Stores them in the images/ directory

Step 2: Preprocess Data & Perform EDA
Open and run:

Copy code
preprocessing.ipynb
This notebook:

Performs exploratory data analysis

Log-transforms the target variable

Scales tabular features

Saves processed data for model training

Step 3: Train Multimodal Model
Open and run:

Copy code
model_training.ipynb
This notebook:

Trains a custom CNN on satellite images

Trains an MLP on tabular features

Fuses both representations

Evaluates performance using RMSE and R²

Generates Grad-CAM visual explanations

Step 4: Generate Final Predictions
The trained model produces predictions on the test dataset and saves:

Copy code
enrollno_final.csv
Required format:

cs
Copy code
id,predicted_price
📊 Evaluation Metrics
RMSE (Root Mean Squared Error)

R² Score

Model Comparison
Model Type	Performance
Tabular-only (MLP)	Moderate
Image-only (CNN)	Low
Multimodal (CNN + MLP)	Best

🔍 Model Explainability
Grad-CAM is applied to the CNN to:

Highlight influential regions in satellite images

Explain how environmental features affect predictions

These visualizations are included in the final report.

📄 Deliverables
data_fetcher.py

preprocessing.ipynb

model_training.ipynb

enrollno_final.csv

enrollno_report.pdf

All deliverables follow the prescribed submission format.

👤 Author
Tushar Bansal
Satellite Imagery Based Property Valuation Project
