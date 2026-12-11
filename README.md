# Addition API

A small calculator API built with FastAPI. This branch implements addition only.

## Project structure

```text
app/
├── api/
│   └── routes/
│       └── addition.py    # HTTP endpoint
├── schemas/
│   └── addition.py        # Request and response models
├── services/
│   └── addition.py        # Addition logic
└── main.py                # FastAPI application
requirements.txt
```

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the endpoint in Swagger UI.

## Endpoint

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

Both inputs accept integers or decimals. Validation errors return FastAPI's standard `422` response.
