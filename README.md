# Sentinel Flow API

A FastAPI-based REST API project.

## Requirements

- Python 3.11+
- pip

## Setup

```bash
# Clone the repo
git clone <your-repo-url>
cd Sentinel-Flow-Test

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS / Linux

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
copy .env.example .env
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

API docs available at [http://localhost:8000/docs](http://localhost:8000/docs)

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check |
| GET | /items | List all items |
| POST | /items | Create an item |
| GET | /items/{id} | Get item by ID |
| DELETE | /items/{id} | Delete item |
