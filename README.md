# Real Estate Analysis Chatbot

A powerful, interactive web-based chatbot designed to analyze real estate market data. It combines a Django backend for data processing and LLM integration with a modern React frontend for visualization.

## 🚀 Features

*   **📂 Dynamic File Upload**: Upload your own market data (`.csv` or `.xlsx`). The system automatically switches context to analyze the most recently uploaded file.
*   **🤖 AI-Powered Analysis**: Integrates with OpenRouter (LLM) to provide intelligent, context-aware summaries of the data based on your queries.
*   **📊 Advanced Visualization**:
    *   **Price Trends**: Interactive Line Chart showing price per sq.ft over time.
    *   **Demand Trends**: Bar Chart visualizing sales volume/demand index.
*   **🔍 Smart Filtering**: Automatically filters data by locality based on natural language queries (e.g., "Analyze Wakad", "Show trends for Baner").
*   **📉 Data Export**: Download the filtered dataset as a CSV file directly from the dashboard.
*   **⚡ Real-time Feedback**: Glassmorphism UI with responsive design and loading states.

## 🛠️ Tech Stack

### Backend
*   **Framework**: Django & Django REST Framework (DRF)
*   **Data Processing**: Pandas, OpenPyxl
*   **AI/LLM**: OpenRouter API (GPT-3.5 Turbo)
*   **Utilities**: Requests

### Frontend
*   **Framework**: React (Vite)
*   **Styling**: Bootstrap 5, Custom CSS (Glassmorphism)
*   **Visualization**: Chart.js, React-Chartjs-2
*   **HTTP Client**: Axios

## ⚙️ Setup Instructions

### Prerequisites
*   Python 3.8+
*   Node.js 14+

### 1. Backend Setup
Navigate to the backend directory and set up the Python environment.

```bash
cd backend
```

Install the required dependencies:
```bash
pip install django djangorestframework django-cors-headers pandas openpyxl requests
```

Run database migrations:
```bash
python manage.py migrate
```

Start the Django server:
```bash
python manage.py runserver
```
*The backend API will run at `http://localhost:8000`.*

### 2. Frontend Setup
Open a new terminal and navigate to the frontend directory.

```bash
cd frontend
```

Install Node.js dependencies:
```bash
npm install
```

Start the Vite development server:
```bash
npm run dev
```
*The application will run at `http://localhost:5173`.*

## 📖 Usage Guide

1.  **Upload Data**: Click the 📎 (Paperclip) icon next to the chat input to upload your real estate data file (CSV or Excel).
    *   *Supported Columns*: `Locality`, `Year`, `Price_Per_SqFt`, `Demand_Index` (or similar variations).
2.  **Ask a Question**: Type a query like:
    *   *"Analyze Wakad"*
    *   *"How is the market in Baner?"*
    *   *"Show me price trends for Hinjewadi"*
3.  **View Results**:
    *   Read the **AI Analysis** summary.
    *   Explore the **Price** and **Demand** charts side-by-side.
    *   Check the detailed **Market Data** table below.

## 📂 Project Structure

```
Real_Estate_Chatbot/
├── backend/                # Django Backend
│   ├── api/                # API App (Views, URLs)
│   ├── data/               # Stored uploaded files
│   └── realestatebot/      # Project Settings
├── frontend/               # React Frontend
│   ├── src/
│   │   ├── components/     # Dashboard, ChatInput, etc.
│   │   └── api/            # Axios setup
│   └── public/
└── README.md               # Project Documentation
```

## ⚠️ Important Notes
*   **API Key**: The project currently uses a hardcoded OpenRouter API key for demonstration. For production, move this to a `.env` file.
*   **Data Persistence**: Uploaded files are stored locally in `backend/data/`. The system auto-loads the most recent file on startup.
