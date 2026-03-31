# MagicBricks Clone

A full-stack web application designed to simulate the property search features of MagicBricks for locations like Bangalore and Mumbai. This project features a React frontend and a FastAPI backend, utilizing an SQLite database to store property listings.

## Project Structure

This repository is split into two main directories:
- `backend/`: Contains the FastAPI application and SQLite database.
- `frontend/`: Contains the React.js web application.

## Prerequisites

- [Python 3.8+](https://www.python.org/downloads/)
- [Node.js & npm](https://nodejs.org/en/download/)

---

## Backend Setup

The backend handles the API requests and database management. It is built using Python, FastAPI, and utilizes SQLite for data storage.

### 1. Navigate to the backend directory
```bash
cd backend
```

### 2. Create and activate a Virtual Environment (Optional but recommended)
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```
**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Requirements
```bash
pip install -r requirements.txt
```
*(Note: Ensure you have your dependencies like `fastapi` and `uvicorn` installed.)*

### 4. Run the Backend Server
```bash
uvicorn main:app --reload
```
The backend API will typically run at `http://127.0.0.1:8000`. You can access the interactive Swagger API documentation at `http://127.0.0.1:8000/docs`.

---

## Frontend Setup

The frontend provides the user interface for searching and filtering properties. It is built using React.

### 1. Navigate to the frontend directory
```bash
cd frontend
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Run the Frontend Development Server
```bash
npm start
```
*(Note: If the project was bootstrapped with Vite, you may need to run `npm run dev` instead)*

The frontend application will normally automatically open in your default browser at `http://localhost:3000` (or `http://localhost:5173` for Vite).

---

## Usage

1. **Start the backend server:** Open a terminal, navigate to the `backend` folder, and start the Uvicorn server.
2. **Start the frontend application:** Open a second terminal, navigate to the `frontend` folder, and start the React development server.
3. Access the web app via your browser and start searching for properties!

## Note

Ensure that your frontend `.env` or configurations are pointing to the correct backend API URL (`http://127.0.0.1:8000`) for seamless communication between the two layers.
