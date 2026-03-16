from app.schemas import LegalDocumentExtraction, LegalClause
from typing import Dict, List
import os
import openai
import json

openai.api_key = os.getenv("OPENAI_API_KEY")

def run_ai_legal_extraction(text: str) -> Dict:
    prompt = f"""You are a legal document parser. Extract structured data from the text below.
Return JSON with:
- parties: list of all parties
- dates: list of all dates mentioned (YYYY-MM-DD)
- clauses: list of objects with 'title' and 'content'

Text:
{text}
"""
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    result_text = response.choices[0].message.content.strip()
    try:
        data = json.loads(result_text)
    except json.JSONDecodeError:
        data = {"parties": [], "dates": [], "clauses": []}
    return data

def extract_legal_data(text: str) -> Dict:
    raw_result = run_ai_legal_extraction(text)
    clauses: List[LegalClause] = [
        LegalClause(**c) for c in raw_result.get("clauses", []) if "title" in c and "content" in c
    ]
    extraction = LegalDocumentExtraction(
        parties=raw_result.get("parties", []),
        dates=raw_result.get("dates", []),
        clauses=clauses
    )
    return extraction.dict()