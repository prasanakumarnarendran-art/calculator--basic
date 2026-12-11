# Calculator API

A small calculator API built with FastAPI. It supports addition and subtraction.

## Project structure

```text
app/
├── api/
│   └── routes/
│       ├── addition.py       # Addition HTTP endpoint
│       └── subtraction.py    # Subtraction HTTP endpoint
├── schemas/
│   ├── addition.py           # Addition request and response models
│   └── subtraction.py        # Subtraction request and response models
├── services/
│   ├── addition.py           # Addition logic
│   └── subtraction.py        # Subtraction logic
└── main.py                   # FastAPI application
requirements.txt
tests/
└── test_addition.py
```

## Run locally

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Using `python -m uvicorn` runs Uvicorn from the active Python environment without relying on the `uvicorn` command being on `PATH`.

Open `http://127.0.0.1:8000/docs` to try the endpoints in Swagger UI.

Run the test suite with:

```bash
python -m unittest discover -s tests
```

## Addition endpoint

`POST /api/v1/addition`

Request body:

```json
{
  "first_number": 12,
  "second_number": 8
}
```

Response:

```json
{
  "result": 20
}
```

## Subtraction endpoint

`POST /api/v1/subtraction`

Request body:

```json
{
  "first_number": 12,
  "second_number": 8
}
```

Response:

```json
{
  "result": 4
}
```

Both inputs accept integers or decimals. Validation errors return FastAPI's standard `422` response.
