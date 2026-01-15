# 🏠 House Price Prediction in Marrakech

## 📌 Overview
This project is an end-to-end **Data Science & Machine Learning pipeline** for predicting house prices in **Marrakech**.

It covers:
- Web scraping real estate data using Selenium
- Creating and storing datasets (CSV)
- Data analysis and visualization with Jupyter Notebooks
- Training and comparing regression models

---

## 📂 Project Structure
HOUSE PRICE PREDICTION/
│
├── Data/
│ ├── get_data.py
│ ├── Marrackech_house_prices.csv
│ └── marrakech_houses_real.csv
│
├── notebooks/
│ ├── house_price_analysis.ipynb
│ └── V1.ipynb
│
├── outputs/
│ └── graphs/
│
├── src/
│ ├── train_model.py
│ └── utils.py
│
├── requirements.txt
├── LICENSE
└── README.md

---

## 🌐 Data Collection (Web Scraping) (OPTION)
Real estate data is collected using **Selenium**.

### Script

### Extracted Features
- Area (m²)
- Number of rooms
- Location
- Price (MAD)

The scraper navigates through multiple pages, extracts house listings, and saves the data into CSV files for later use in analysis and modeling.

---

## 📊 Data Analysis
Data exploration and preprocessing are done using **Jupyter Notebooks**:
notebooks/house_price_analysis.ipynb

Includes:
- Loading CSV datasets
- Cleaning and formatting data
- Visualizing relationships (Area vs Price)
- Preparing data for machine learning models

---

## 🤖 Machine Learning Models
The project trains and compares two regression models:

- **Linear Regression**
- **Decision Tree Regressor**

### Features
- Input: House Area (m²)
- Output: House Price (MAD)

### Evaluation Metrics
- Mean Absolute Error (MAE)
- R² Score

Models are trained using a train/test split and evaluated to compare performance.

---

## 📈 Visualizations
The project generates several plots:
- Training data visualization
- Test data visualization
- Real vs Predicted prices (Decision Tree)

Graphs are saved in:
outputs/graphs/

---

## ⚙️ Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/house-price-prediction.git
cd house-price-prediction
🎓 Academic Context

This project was developed as an academic / learning project to practice:

Web Scraping

Data Analysis

Machine Learning (Regression)

Python for Data Science

🚀 Future Improvements

Add more features (bathrooms, neighborhood encoding)

Use advanced models (Random Forest, Gradient Boosting)

Build a web interface for predictions
RATATTATATTATATAAT 
https://github.com/leader3348