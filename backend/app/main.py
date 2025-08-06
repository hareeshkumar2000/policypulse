from fastapi import FastAPI, HTTPException
from uuid import uuid4
from app.rules_engine import apply_rules
from app.models import ScanRequest, ScanResult
from app.email_mock import fetch_emails
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Or ["*"] during local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
db = {}

@app.post("/scan", response_model=ScanResult)
def scan_text(request: ScanRequest):
    scan_id = str(uuid4())
    if request.text:
        content = request.text
    elif request.url:
        try:
            content = requests.get(request.url).text
        except:
            raise HTTPException(status_code=400, detail="Invalid URL")
    else:
        content = fetch_emails("default")

    flagged = apply_rules(content)
    db[scan_id] = flagged
    return {"scanId": scan_id, "flagged": flagged}

@app.get("/reports/{scan_id}", response_model=ScanResult)
def get_report(scan_id: str):
    if scan_id not in db:
        raise HTTPException(status_code=404, detail="Scan ID not found")
    return {"scanId": scan_id, "flagged": db[scan_id]}

@app.get("/emails/{inbox}")
def get_emails(inbox: str):
    return {"emails": fetch_emails(inbox)}