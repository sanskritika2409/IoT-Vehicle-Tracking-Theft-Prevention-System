# 🚗 IoT Vehicle Tracking & Theft Prevention System

An IoT-based Vehicle Tracking and Theft Prevention System developed using Python, Streamlit, MQTT, GPS Simulation, Geofencing, ThingSpeak, and Blynk.

The project provides real-time vehicle monitoring, theft detection, cloud communication, dashboard analytics, PDF report generation, and route visualization.

---

## 📌 Features

- Real-Time GPS Tracking
- Vehicle Route Monitoring
- Geofencing Security
- Theft Detection Alerts
- MQTT Communication
- ThingSpeak Cloud Integration
- Blynk Mobile Monitoring
- Interactive Dashboard
- PDF Report Generation
- CSV Data Logging
- Google Maps Location Links

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- MQTT
- ThingSpeak
- Blynk IoT
- Geopy
- FPDF

---

## 📂 Project Structure

```text
IoT-Vehicle-Tracking-Theft-Prevention-System
│
├── arduino_code
│   └── vehicle_tracker.ino
│
├── dashboard
│   └── app.py
│
├── python_simulation
│   ├── gps_simulator.py
│   ├── geofence.py
│   ├── theft_detector.py
│   ├── logger.py
│   ├── maps.py
│   ├── mqtt_client.py
│   ├── thingspeak.py
│   └── blynk.py
│
├── data
│   └── vehicle_history.csv
│
├── outputs
│   └── location_report.pdf
│
├── images
│
├── requirements.txt
├── README.md
└── main.py
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/IoT-Vehicle-Tracking-Theft-Prevention-System.git
```

### Move into Project

```bash
cd IoT-Vehicle-Tracking-Theft-Prevention-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start Vehicle Tracking

```bash
python main.py
```

### Launch Dashboard

```bash
streamlit run dashboard/app.py
```

### Generate PDF Report

```bash
python python_simulation/report_generator.py
```

---

## 🚨 Theft Detection Logic

The system generates alerts when:

- Vehicle exits geofence area
- Vehicle exceeds speed threshold
- Unauthorized movement detected

Example Alerts:

```text
NORMAL

HIGH SPEED MOVEMENT

GEOFENCE BREACH
```

---

## 📸 Screenshots

### Dashboard

![Dashboard](images/dashboard.png)

---

### Vehicle Route Tracking

![Route Tracking](images/route_tracking.png)

---

### Speed Analysis

![Speed Analysis](images/speed_chart.png)

---

### Theft Alert Detection

![Theft Alert](images/theft_alert.png)

---



![MQTT](images/mqtt_monitor.png)

---



![ThingSpeak](images/thingspeak_dashboard.png)

---

## ☁️ Cloud Integrations

### MQTT

Broker:

```text
broker.hivemq.com
```

Topic:

```text
vehicle/tracker/data
```

### ThingSpeak

- Real-time cloud storage
- Data visualization
- Remote monitoring

### Blynk

- Mobile application monitoring
- Remote vehicle status updates

---

## 📊 Sample Dataset

```csv
Timestamp,Latitude,Longitude,Speed,Alert
2026-06-01 10:00:00,26.8467,80.9462,0,NORMAL
2026-06-01 10:02:00,26.8471,80.9468,15,NORMAL
2026-06-01 10:05:00,26.8482,80.9473,40,NORMAL
2026-06-01 10:07:00,26.8530,80.9520,65,HIGH SPEED MOVEMENT
2026-06-01 10:10:00,26.8700,80.9800,72,GEOFENCE BREACH
```

---

## 🎯 Applications

- Smart Transportation
- Fleet Management
- Anti-Theft Systems
- Logistics Tracking
- Vehicle Security
- Smart City Solutions

---

## 📈 Future Enhancements

- Live GPS Module Integration
- ESP32 Deployment
- GSM SMS Alerts
- Firebase Integration
- Mobile App Dashboard
- AI-Based Theft Prediction
- Emergency SOS Feature

---

## 👩‍💻 Author

Sanskritika Awasthi

B.Tech Student

Shri Ramswaroop Memorial University

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

📢 Share with others