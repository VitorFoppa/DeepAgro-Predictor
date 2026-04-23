# EcoPredictor

## Agricultural Monitoring System

EcoPredictor is an intelligent agricultural monitoring platform designed not only to display sensor data, but to predict crop management needs using Machine Learning.

The system simulates agricultural sensors, stores environmental data, processes information through a scalable backend pipeline, and predicts the ideal moment for irrigation based on soil conditions.

This project combines:

* FastAPI
* PostgreSQL
* Machine Learning
* Next.js
* Real-time Dashboard
* Sensor Simulation
* Agricultural Intelligence

---

# Features

## Backend

* REST API with FastAPI
* PostgreSQL database integration
* SQLAlchemy ORM
* Pydantic validation
* Sensor data persistence
* Historical sensor tracking
* Automatic sensor simulation
* Irrigation prediction using Machine Learning

## Frontend

* Interactive dashboard with Next.js
* Real-time charts using Recharts
* Sensor simulation button
* Irrigation prediction display
* Clean modern UI

## AI Layer

* Random Forest Classifier
* Smart irrigation prediction
* Simulated agricultural dataset
* Expandable ML architecture

---

# How It Works

```text
Sensor Simulation
        ↓
Data Collection
        ↓
PostgreSQL Storage
        ↓
Machine Learning Analysis
        ↓
Irrigation Prediction
        ↓
Dashboard Visualization
```

---

# Tech Stack

## Backend

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* Scikit-Learn
* Pandas
* NumPy
* Uvicorn

## Frontend

* Next.js
* React
* Tailwind CSS
* Recharts
* Axios


# Machine Learning Logic

The system uses environmental variables:

* Soil Moisture
* Temperature

To predict:

## Should irrigation happen now?

Output:

```json
{
  "irrigation_needed": true
}
```

---

# Project Structure

```text
EcoPredictor/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── ml/
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── src/app/
│   ├── lib/
│   └── package.json
│
├── .gitignore
├── docker-compose.yml
├── README.md
└── LICENSE
```

---

#  Installation

## Backend

```bash
cd backend

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

---

#  API Documentation

FastAPI Swagger:

```text
http://127.0.0.1:8000/docs
```


---


# License

This project is licensed under the MIT License.
