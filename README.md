# 🚚 Smart Delivery Optimization Platform

A full-stack logistics analytics solution designed to forecast delivery delays, optimize routes, and enhance operational efficiency across regions, modes, and weather conditions. This project analyzes **200,000+ delivery records** to empower supply chain teams with predictive insights and interactive dashboards.

---

## 🚗 GitHub Project Repository  
🔗 [Click to view Smart-Delivery-Optimization-Platform](https://github.com/aneshraj-d96/Smart-Delivery-Optimization-Platform)

---

## 🧠 Project Overview

Delivery reliability is critical for customer satisfaction and cost control. This project delivers an end-to-end analytics platform that enables:

- 📊 Delay prediction across regions and delivery modes  
- 🌦️ Weather impact analysis on delivery performance  
- 🚚 Route optimization and time deviation tracking  
- 📈 Executive dashboards for logistics planning  

---

## 🎯 Key Objectives

- Clean and preprocess delivery data  
- Engineer features for delay modeling and dashboarding  
- Build classification models to predict delivery status  
- Deploy interactive dashboards for stakeholder decision-making  

---

## 📁 Project Structure

| File Name                                      | Description                                                                 |
|-----------------------------------------------|-----------------------------------------------------------------------------|
| `delivery_data.csv`                            | Raw dataset with 200K+ delivery records                                     |
| `cleaned_delivery_data.csv`                    | Preprocessed dataset with engineered features                              |
| `delivery_delay_model.pkl`                     | Trained model for predicting delivery delays                               |
| `smart_delivery.sql`                           | SQL queries for delivery filtering and aggregation                         |
| `sqlconnect.py`                                | Python script for SQL database connection                                  |
| `app.py`                                       | Streamlit app for model testing and backend logic                          |
| `smart_delivery.ipynb`                         | Jupyter notebook with EDA, modeling, and insights                          |
| `Smart Delivery Optimization Platform dashboard.pbix` | Power BI dashboard visualizing delivery KPIs and trends                  |

---

## 🧹 Data Preprocessing

- Converted `start_time` and `end_time` to datetime format  
- Calculated delivery duration and delay metrics  
- Encoded categorical features (`region`, `delivery_mode`, `weather`, `status`)  
- Removed duplicates and ensured type consistency  
- Normalized `distance_km` and `estimated_time_min` for modeling  

---

## 📈 Exploratory Data Analysis

- 📍 Delay trends by region and delivery mode  
- 🌦️ Weather impact on delivery performance  
- ⏱️ Distance vs. time deviation analysis  
- 📊 Status distribution across delivery types  
- 📅 Hourly and daily delivery patterns  

---

## 🤖 Modeling Approach

- **Target Variable**: `status` (Delivered, Delayed, Failed)  
- **Algorithms Used**: Random Forest, XGBoost, Logistic Regression  
- **Evaluation Metrics**: Accuracy, F1 Score, Confusion Matrix  
- **Top Features**: `distance_km`, `estimated_time_min`, `weather`, `region`  

---

## 📊 Dashboard Overview

### 🔷 Power BI Dashboard  
Visualizes delivery performance and predictive insights:

- 📍 Regional delivery metrics  
- 🚚 Mode-wise delay analysis  
- 🌦️ Weather impact visualization  
- ⏱️ Estimated vs. actual time comparison  
- 📊 Status breakdown and forecasting  

![Power BI Preview](https://image2url.com/images/1755865658307-2782265b-eaf3-4188-99ec-918956a787b6.png)  
![Power BI Preview](https://image2url.com/images/1755865696047-ef598520-7f27-4764-8170-dc18c2d9b891.png)  
![Power BI Preview](https://image2url.com/images/1755865741864-8a1e5486-757e-4da9-a647-acc1092bbfde.png)

---

### 🟢 Streamlit App  
Interactive dashboard for real-time delivery insights:

- 🚚 Input delivery attributes to predict status  
- 📈 Feature importance visualization  
- 📍 Filters by region, mode, and weather  
- 📊 Delay forecasting and performance benchmarking  

![Streamlit Preview](https://image2url.com/images/1755866398009-23f65731-7041-477f-89c6-684076d558f9.png)  
![Streamlit Preview](https://image2url.com/images/1755865876335-ca16e11e-f9c5-44d6-b1cf-942dfe3aa2d0.png)  
![Streamlit Preview](https://image2url.com/images/1755865894955-4a17a163-246c-4c03-91f3-929a2f195cfc.png)  
![Streamlit Preview](https://image2url.com/images/1755865917370-8c7b1e27-f5f7-49d6-ae9e-4571674420bd.png)

---

## 🚀 Deployment

- Model serialized with `joblib` as `delivery_delay_model.pkl`  
- Dashboard deployed via **Streamlit Cloud**  
- SQL integration for dynamic delivery querying  
- Power BI dashboard built from cleaned dataset  
- Git LFS used for large file management  

---

## 🧠 Business Impact

- Predicts delivery delays for proactive planning  
- Improves route and mode selection  
- Enhances customer satisfaction through transparency  
- Reduces operational inefficiencies and cost overruns  

---

## 🛠️ Tech Stack

- **Python**: Pandas, NumPy, Scikit-learn  
- **SQL**: Data extraction and filtering  
- **Visualization**: Power BI, Matplotlib, Seaborn  
- **Deployment**: Streamlit Cloud, GitHub, Git LFS  

---

## 📌 Future Enhancements

- Integrate real-time traffic and weather APIs  
- Add geospatial mapping for route optimization  
- Enable alert system for high-risk deliveries  
- Expand dashboard to include fleet performance metrics  

---

## 👤 Author

**Anesh Raj**   
🔗 [GitHub Profile](https://github.com/aneshraj-d96)
