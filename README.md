# B2B Audience Heatmap Prototype

This is a functional prototype of a B2B "audience heat map" platform.

## Project Context (The "Why")

The goal of the full B2B platform is to help event organizers de-risk their events (like concerts or art shows). Organizers will use the platform to select an interest (e.g., "Art" or "Jazz") and see a map showing the neighborhoods with the highest concentration of their target audience.

## What This Prototype Does (The "What")

This prototype is a fast, working demo of the core "Organizer Dashboard." It consists of two parts:

* **`backend` (FastAPI):** A Python API that serves data.
* **`frontend` (React):** A web page that shows the data on a map.

To make the demo powerful, we are not using real user data. Instead, the backend generates **10,000 simulated users** in a local SQLite database (`test.db`).

### The "90/10" Demo Logic

To clearly show the platform's value, the data is intentionally clustered. We use a **"90/10 Rule"**:

* For each interest (e.g., "Art"), we create ~1,250 users who like "Art."
* **90%** of these users are placed in a specific "Art Hotspot" (e.g., South Delhi).
* **10%** are scattered randomly across the entire map.

When an "organizer" (you) filters for "Art" on the dashboard, they will see a **bright red hotspot** (the 90% cluster) and a light, scattered "blue fog" (the 10%). This clearly demonstrates how an organizer could find their audience.

---

## Tech Stack

* **Backend:** Python, FastAPI, SQLAlchemy, SQLite
* **Frontend:** React, Leaflet, `react-leaflet`, `leaflet.heat`, Axios

---

## How to Run

You must run both the backend and frontend servers.

### 1. Backend (localhost:8000)

1.  Navigate to the `backend` folder:
    ```bash
    cd backend
    ```
2.  (If you have a virtual environment) Activate it:
    ```bash
    source venv/bin/activate
    # On Windows: .\venv\Scripts\activate
    ```
3.  **Generate the 10,000 users:**
    ```bash
    python seed.py
    ```
    *(Note: You can re-run this script any time. It will delete the old `test.db` and create a new one.)*

4.  **Run the server:**
    ```bash
    uvicorn main:app --reload
    ```

### 2. Frontend (localhost:3000)

1.  Open a **new terminal**.
2.  Navigate to the `frontend` folder:
    ```bash
    cd frontend
    ```
3.  Install all required packages (like React and Leaflet):
    ```bash
    npm install
    ```
4.  **Run the server:**
    ```bash
    npm start
    ```

### The Demo

Open **`http://localhost:3000`** in your browser.

You will see a map of Delhi. Use the dropdown filter to select "Art," "Tech," "Food," "Music," etc. You will see a unique red hotspot appear for each one.