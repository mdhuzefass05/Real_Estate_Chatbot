# Real Estate Market Analysis Chatbot
**Project Documentation & Explanation**

## 1. Project Overview
This project is an **AI-powered Real Estate Analysis System** that allows users to analyze property market trends using natural language. It bridges the gap between raw data (CSV/Excel) and actionable insights by combining:
- **Natural Language Processing (NLP)**: To understand user queries like "Analyze sales in Wakad".
- **Data Visualization**: To render interactive charts for price trends, demand, and growth rates.
- **Generative AI**: To provide intelligent, context-aware textual summaries of the market data.

**Key Features:**
- **Dynamic File Processing**: Users can upload custom datasets; the system processes them in-memory without permanent storage.
- **Instant Analytics**: Automatically calculates Growth Rates, Average Prices, and Demand Indices.
- **Dual Interface**: A robust Django API backend and a responsive React frontend.

---

## 2. System Architecture & Flow

### High-Level Flow
1.  **User Action**: User uploads a file and types a query (e.g., "How is the market in Baner?") in the React Frontend.
2.  **API Request**: The frontend sends this data to the Django Backend via REST API.
3.  **Data Processing**:
    *   The backend reads the uploaded file into **RAM (In-Memory)**.
    *   It filters the data based on the identified locality in the query.
    *   It calculates metrics like Year-over-Year Growth Rate.
4.  **AI Integration**: The filtered data is sent to an external LLM (OpenRouter/GPT-3.5) to generate a text summary.
5.  **Response**: The backend returns a JSON response containing:
    *   The LLM Summary
    *   Processed Chart Data (Price, Demand, Growth)
    *   Raw Table Data
6.  **Visualization**: The frontend renders this data into Line/Bar charts and a formatted table.

---

## 3. Directory Structure & File Explanation

### Backend (`/backend`)
Built with **Django** and **Django REST Framework (DRF)**.

*   **`manage.py`**: The command-line utility for Django (used to run the server, make migrations, etc.).
*   **`db.sqlite3`**: The default database file. Required by Django for session and admin management, even if we process external CSVs.
*   **`realestatebot/`** (Project Configuration):
    *   `settings.py`: Global settings (Database config, Installed Apps, Middleware, CORS settings).
    *   `urls.py`: The main entry point for URL routing.
*   **`api/`** (The Core Application):
    *   `urls.py`: Defines API endpoints (`/upload`, `/analyze`).
    *   **`views.py` (THE BRAIN)**: Contains the logic for:
        *   `UploadView`: Handling file uploads and storing them in memory (`ACTIVE_DF`).
        *   `AnalyzeView`: Loading data, mapping columns (e.g., finding "Price" even if named "Rate"), filtering by locality, calculating Growth Rate, and calling the LLM.
    *   `apps.py`, `models.py`, `admin.py`: Standard Django files (mostly unused in this specific stateless architecture).

### Frontend (`/frontend`)
Built with **React (Vite)** and **Chart.js**.

*   **`index.html`**: The main HTML entry point.
*   **`vite.config.js`**: Configuration for the Vite build tool.
*   **`src/`**:
    *   **`main.jsx`**: Bootstraps the React application.
    *   **`App.jsx`**: The main layout container.
    *   **`api/api.js`**: contains the `analyzeData` and `uploadFile` functions that uses `axios` to make HTTP requests to the Django backend.
    *   **`components/`**:
        *   **`ChatInput.jsx`**: The search bar component. Handles user input, file selection, and "Enter" key events.
        *   **`Dashboard.jsx`**: The visualization engine. Receives data and uses `react-chartjs-2` to render:
            *   *Price Trends* (Line Chart)
            *   *Demand Trends* (Bar Chart)
            *   *Growth Rate* (Line Chart)
            *   *Market Data Table*

---

## 4. Detailed Working of Key Components

### A. Data Persistence (In-Memory)
To ensure user privacy and transient sessions, the project uses a global variable `ACTIVE_DF` in `backend/api/views.py`.
- **Upload**: When a file is uploaded, it is read directly into this Pandas DataFrame variable.
- **Analysis**: Subsequent queries check this variable.
- **Reset**: If the server restarts, this variable is cleared, and the system falls back to the default `realestate_data.csv`.

### B. Intelligent Column Mapping
The `AnalyzeView` in `backend/api/views.py` employs a "Best Effort" mapping strategy. It scans column names for keywords:
- *Location*: 'location', 'city', 'area' -> Maps to `Locality`
- *Price*: 'price', 'rate', 'amount' -> Maps to `Price_Per_SqFt`
This allows the system to work with various CSV formats without strict schema enforcement.

### C. AI Summary Generation
The backend constructs a prompt using the filtered data snippet (top rows) and the user's query. This is sent to the **OpenRouter API**, which returns a concise, professional summary displayed at the top of the Dashboard.
