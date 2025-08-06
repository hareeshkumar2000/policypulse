from pydantic import BaseModel
from typing import List

class ScanRequest(BaseModel):
    text: str = None
    url: str = None

class FlaggedLine(BaseModel):
    line: str
    line_number: int
    rule_id: str
    description: str

class ScanResult(BaseModel):
    scanId: str
    flagged: List[FlaggedLine]