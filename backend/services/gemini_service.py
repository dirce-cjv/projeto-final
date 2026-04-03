from __future__ import annotations

from google import genai

from config import Config
from prompts.categorize_prompt import build_categorize_prompt

_client: genai.Client | None = None


def _get_client() -> genai.Client:
    global _client
    if not Config.GEMINI_API_KEY:
        raise ValueError("Defina GEMINI_API_KEY no arquivo .env.")
    if _client is None:
        _client = genai.Client(api_key=Config.GEMINI_API_KEY)
    return _client


def _normalize_category_text(raw: str) -> str:
    if not raw:
        return "não identificado"
    line = raw.strip().splitlines()[0].strip()
    line = line.strip('"').strip("'").strip("`").strip()
    return line if line else "não identificado"


def categorize_expense_by_description(description: str) -> str:
    """
    Envia apenas a Descricao ao Gemini e retorna somente o nome da categoria.
    Descricao vazia ou falha na API -> 'não identificado'.
    """
    text = (description or "").strip()
    if not text:
        return "não identificado"

    client = _get_client()

    prompt = build_categorize_prompt(text)

    try:
        response = client.models.generate_content(
            model=Config.GEMINI_MODEL,
            contents=prompt,
        )
    except Exception:
        return "não identificado"

    raw = (getattr(response, "text", None) or "").strip()
    if not raw:
        return "não identificado"

    return _normalize_category_text(raw)
