# FastAPI Quick Start

## Requirements

- Python 3.9 or newer
- `pip`

## Set up a virtual environment

Run these commands from the project directory:

```bash
python -m venv .venv
```

Activate it using the command for your shell:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
.venv\Scripts\activate.bat
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
python -m pip install fastapi "uvicorn"
```

## Create and run the app

Create `main.py` in the project directory:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
	return {"message": "Hello, FastAPI!"}
```

Start the development server:

```bash
python -m uvicorn main:app --reload
```

Visit <http://127.0.0.1:8000> to use the app, or <http://127.0.0.1:8000/docs> for interactive API documentation. Stop the server with `Ctrl+C`; exit the virtual environment with `deactivate`.