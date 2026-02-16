# Avishkar Hyperloop Control Dashboard 🚄

### Recruitment 2026 - GUI Subsystem Task

This repository contains the **Hyperloop Control Dashboard**, a futuristic, data-driven web application designed to monitor and manage Hyperloop pod operations. It was built using **Streamlit** and **Python** as part of the Avishkar Hyperloop recruitment process.

---

## 🚀 Features

### 1. 📡 Fleet Monitoring (Pod Tracker)
* **Real-time Status:** Displays a live table of all pods (Avishkar-1 to Avishkar-10) with key telemetry:
    * Speed (km/h)
    * Battery Levels (%)
    * Operational Status (Operational, Maintenance, Docked)
* **Filtering:** Sidebar controls allow operators to filter the fleet by status.

### 2. 🌦️ Weather Integration (Route Safety)
* **Live Weather Data:** Integrates with the **OpenWeatherMap API** to fetch real-time weather conditions for the track location.
* **Smart Speed Limits:** Automatically suggests safe speed limits based on weather:
    * *Clear Sky:* Max Speed (1200 km/h)
    * *Rain/Storm:* Reduced Speed (700 km/h) with visual warnings.

### 3. ⚡ Energy Optimization
* **Energy Tips:** Fetches dynamic optimization tips using a public API (JSONPlaceholder) to simulate AI-driven energy advice for the engineering team.
* **Efficiency Analysis:** Interactive bar charts compare speed vs. battery usage across the fleet.

### 4. 🛠️ Comparisons & Analytics
* **Pod Comparator:** A dedicated tool to select two specific pods and compare their metrics side-by-side.
* **Maintenance Predictor (Bonus):** A simulation feature that identifies pods at risk of failure and alerts the user.