# FastAPI Authentication API

A robust authentication API built with FastAPI, SQLAlchemy, and JWT for token-based security.

## Features
- User Registration (`/register`)
- User Login (`/login`) with JWT token generation
- Protected endpoint example (`/users/me`)
- Secure password hashing with bcrypt
- Persistent storage using SQLite

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-folder>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # On Windows
    .\venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** in the root directory and add your secret key:
    ```
    SECRET_KEY="your-super-secret-key-that-is-long-and-random"
    ```

## Running the Application

Once the setup is complete, run the server with Uvicorn:
```bash
uvicorn app.main:app --reload
