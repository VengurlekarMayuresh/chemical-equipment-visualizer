# Chemical Equipment Visualizer

This project is a comprehensive solution for visualizing chemical equipment data, generating PDF reports, and managing analysis history. It consists of three main components:

1.  **Backend (Django)**: REST API for data handling, authentication, and report generation.
2.  **Web Frontend (React)**: Modern web interface for users to upload data and view visualizations.
3.  **Desktop App (PyQt5)**: Native desktop application with offline-first capabilities and identical features to the web version.

## Project Structure

```
chemical-equipment-visualizer/
├── backend/                # Django Backend API
├── web-frontend/           # React Web Application
├── desktop-app/            # PyQt5 Desktop Application
├── requirements.txt        # Root Python dependencies (Backend & Desktop)
└── README.md               # Project Documentation
```

## Prerequisites

Before setting up the project, ensure you have the following installed:

-   **Python 3.8+**
-   **Node.js 16+** & **npm**
-   **Git**

## Configuration

The project uses environment variables for configuration. A template file `example.env` is provided in the root directory.

1.  **Refer to `example.env`** for the required environment variables for each component.
2.  **Create `.env` files** in the respective directories (`web-frontend`, `backend`, `desktop-app`) and populate them with your keys.
    *   **Web Frontend**: Requires `REACT_APP_SUPABASE_URL` and `REACT_APP_SUPABASE_ANON_KEY`.
    *   **Desktop App**: Requires Supabase credentials and API URL.
    *   **Backend**: Can be configured with `SECRET_KEY`, `DEBUG`, etc. (if supported).

---

## Installation & Setup

### 1. Backend Setup (Django)

The backend handles API requests, database interactions, and authentication.

1.  **Navigate to the project root:**
    ```bash
    cd chemical-equipment-visualizer
    ```

2.  **Create a virtual environment (Recommended):**
    ```bash
    # Windows
    python -m venv .venv
    .venv\Scripts\activate

    # macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: This `requirements.txt` in the root covers dependencies for both the backend and desktop app.*

4.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

5.  **Run Migrations:**
    ```bash
    python manage.py migrate
    ```

6.  **Create a Superuser (Optional, for admin access):**
    ```bash
    python manage.py createsuperuser
    ```

7.  **Start the Backend Server:**
    ```bash
    python manage.py runserver
    ```
    The backend API will be available at `http://localhost:8000/`.

---

### 2. Web Frontend Setup (React)

The web frontend provides a responsive interface for users.

1.  **Open a new terminal and navigate to the `web-frontend` directory:**
    ```bash
    cd chemical-equipment-visualizer/web-frontend
    ```

2.  **Install Node dependencies:**
    ```bash
    npm install
    ```

3.  **Start the Development Server:**
    ```bash
    npm start
    ```
    The application will automatically open in your browser at `http://localhost:3000/`.

---

### 3. Desktop App Setup (PyQt5)

The desktop application provides a native experience for Windows/Linux/macOS.

1.  **Ensure your virtual environment is activated** (from the Backend setup step).

2.  **Navigate to the desktop app directory:**
    ```bash
    cd chemical-equipment-visualizer/desktop-app
    ```

3.  **Install Desktop-specific dependencies (if not already installed):**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Desktop Application:**
    ```bash
    python main.py
    ```

---

## Features

-   **User Authentication**: Secure Login and Signup functionality.
-   **Data Upload**: Support for uploading CSV files containing equipment data.
-   **Interactive Visualization**: Dynamic charts (Scatter, Line, Bar) using Plotly and Chart.js.
-   **Outlier Detection**: Automated identification of data anomalies (z-score and IQR methods).
-   **PDF Reporting**: Generate detailed PDF reports of the analysis, either from the web or desktop app.
-   **History Tracking**: View past analyses and re-download reports.
-   **Consistent UI**: Semantic parity between Web and Desktop interfaces.

## Troubleshooting

-   **CORS Errors**: If the frontend cannot communicate with the backend, ensure `django-cors-headers` is configured correctly in `backend/core/settings.py` and that `CORS_ALLOWED_ORIGINS` includes `http://localhost:3000`.
-   **Database Issues**: If you encounter database errors, try removing `db.sqlite3` in the backend folder and running `python manage.py migrate` again to reset the database.
-   **PDF Generation**: Ensure `wkhtmltopdf` is installed if you are using `pdfkit` locally, though the project may be using `reportlab` or specific libraries included in the requirements.

## Contributors

-   [Your Name/Team Name]
