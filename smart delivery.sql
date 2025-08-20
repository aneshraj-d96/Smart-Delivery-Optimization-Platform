# DESCRIPTIVE ANALYTICS

# 1. Delivery Volume Over Time
SELECT DATE(start_time) AS delivery_date, COUNT(*) AS total_deliveries
FROM delivery_data
GROUP BY delivery_date
ORDER BY delivery_date;

# 2. Average Delivery Time by Mode
SELECT delivery_mode, AVG(actual_time_min) AS avg_actual_time
FROM delivery_data
GROUP BY delivery_mode;

# 3. Regional Delivery Performance
SELECT region, COUNT(*) AS deliveries, AVG(actual_time_min) AS avg_time
FROM delivery_data
GROUP BY region
ORDER BY deliveries DESC;

# 4. Impact of Weather on Delivery Time
SELECT weather, AVG(actual_time_min) AS avg_time, COUNT(*) AS total_deliveries
FROM delivery_data
GROUP BY weather
ORDER BY avg_time DESC;

# DIAGNOSTIC ANALYTICS

# 5. Late Deliveries
SELECT * FROM delivery_data
WHERE actual_time_min > estimated_time_min;

# 6. Delivery Efficiency by Region
SELECT region,
       AVG(actual_time_min - estimated_time_min) AS avg_delay
FROM delivery_data
GROUP BY region
ORDER BY avg_delay DESC;

# 7. Missing or Null Time Entries
SELECT * FROM delivery_data
WHERE start_time IS NULL OR end_time IS NULL;

# BUSINESS INSIGHTS

# 8. Delivery Mode Popularity
SELECT delivery_mode, COUNT(*) AS usage_count
FROM delivery_data
GROUP BY delivery_mode
ORDER BY usage_count DESC;

# 9. Delivery Status Breakdown
SELECT status, COUNT(*) AS total
FROM delivery_data
GROUP BY status;

# 10. Average Distance by Region
SELECT region, AVG(distance_km) AS avg_distance
FROM delivery_data
GROUP BY region;

# 11. Monthly Delivery Trends
SELECT DATE_FORMAT(start_time, '%Y-%m') AS month, COUNT(*) AS deliveries
FROM delivery_data
GROUP BY month
ORDER BY month;

# ADVANCED ANALYSIS

# 12. Delivery Time Distribution
SELECT actual_time_min, COUNT(*) AS frequency
FROM delivery_data
GROUP BY actual_time_min
ORDER BY actual_time_min;

# 13. Estimated vs Actual Time Comparison
SELECT estimated_time_min, actual_time_min,
       (actual_time_min - estimated_time_min) AS time_diff
FROM delivery_data;

# 14. Top 10 Longest Deliveries
SELECT delivery_id, distance_km, actual_time_min
FROM delivery_data
ORDER BY actual_time_min DESC
LIMIT 10;
