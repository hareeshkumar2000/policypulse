# PolicyPulse

Internal Policy Compliance Checker using Python + FastAPI

## Features

- Rule-based scanning (regex patterns)
- Scans plain text, URLs, or mock email inboxes
- Flagged results viewable via API

## Run the backend

```bash
cd backend
pip install -r ../requirements.txt
uvicorn app.main:app --reload
```

## API Endpoints

- POST /scan → Submit text or URL
- GET /reports/{scanId} → View flagged results
- GET /emails/{inbox} → Fetch sample emails