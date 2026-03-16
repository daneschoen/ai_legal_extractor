from pydantic import BaseModel
from typing import List

class LegalClause(BaseModel):
    title: str
    content: str

class LegalDocumentExtraction(BaseModel):
    parties: List[str]
    dates: List[str]
    clauses: List[LegalClause]