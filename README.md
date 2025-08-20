# 🚚 Smart Delivery Optimization Platform

A predictive logistics platform designed to analyze delivery performance across regions, modes, and weather conditions. This system leverages 200K+ delivery records to forecast delays, optimize routes, and enhance operational efficiency.

---

## 🧠 Project Overview

Delivery reliability is crucial for customer satisfaction and cost control. This project evaluates delivery patterns, weather impact, and time deviations to predict delays and improve logistics planning.

### 🔍 Key Objectives
- Clean and preprocess delivery data  
- Analyze delay patterns across regions and modes  
- Build predictive models for delivery status  
- Deploy interactive dashboards for logistics insights  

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
| `Smart Delivery Optimization Platform dashboard.pbix` | Power BI dashboard file for delivery insights                  |

---

## 🧹 Data Preprocessing

- Converted `start_time` and `end_time` to datetime  
- Calculated delivery duration and delay metrics  
- Encoded categorical features (`region`, `delivery_mode`, `weather`, `status`)  
- Removed duplicates and ensured type consistency  

---

## 📈 Exploratory Data Analysis

- Delay trends by region and delivery mode  
- Weather impact on delivery performance  
- Distance vs. time deviation analysis  
- Status distribution across delivery types  
- Hourly and daily delivery patterns  

---

## 🤖 Modeling Approach

- **Target Variable**: `status` (Delivered, Delayed, Failed)  
- **Algorithms Used**: Random Forest, XGBoost, Logistic Regression  
- **Evaluation Metrics**: Accuracy, F1 Score, Confusion Matrix  
- **Feature Importance**: `distance_km`, `estimated_time_min`, `weather`, `region`  

---

## 📊 Dashboard Overview

Built using **Power BI**, the dashboard includes:

- 📍 Regional delivery performance  
- 🚚 Mode-wise delay analysis  
- 🌦️ Weather impact visualization  
- ⏱️ Estimated vs. actual time comparison  
- 📊 Status breakdown and predictive insights  

> _Add your hosted dashboard screenshot or link here once available._

---

## 🚀 Deployment

- Model serialized with `joblib` as `delivery_delay_model.pkl`  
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
- **Deployment**: GitHub, Git LFS  

---

## 📌 Future Enhancements

- Integrate real-time traffic and weather APIs  
- Add geospatial mapping for route optimization  
- Enable alert system for high-risk deliveries  
- Expand dashboard to include fleet performance metrics  

---

## 👤 Author

**Anesh Raj**  
Data Analyst | Data Scientist | Business Analyst  
Focused on multi-industry impact through predictive modeling and dashboarding.  
📍 Chennai, India
