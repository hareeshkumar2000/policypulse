import json

def fetch_emails(inbox: str) -> str:
    with open("app/data/sample_emails.json") as f:
        emails = json.load(f)
    return "\n".join(email["body"] for email in emails.get(inbox, []))