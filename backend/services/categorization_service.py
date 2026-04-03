from __future__ import annotations

from typing import Any

from services.gemini_service import categorize_expense_by_description
from services.sheets_service import SheetsService


def run_batch_categorization(options: dict[str, Any]) -> dict[str, Any]:
    """
    Le a planilha, encontra linhas com Categoria vazia, classifica via Gemini e grava na coluna Categoria.
    options: { "limit": int opcional }
    """
    limit = options.get("limit")

    sheets = SheetsService()
    pending = sheets.get_rows_without_category(limit=limit)

    if not pending:
        return {
            "message": "Nenhuma linha sem categoria encontrada.",
            "processed": 0,
            "rows": [],
        }

    updates: list[tuple[int, str]] = []
    details: list[dict[str, Any]] = []

    for item in pending:
        try:
            category = categorize_expense_by_description(item["description"])
        except Exception:
            category = "não identificado"

        if not category or not str(category).strip():
            category = "não identificado"

        updates.append((item["row"], category))
        details.append(
            {
                "row": item["row"],
                "id": item["expense_id"],
                "categoria": category,
            }
        )

    sheets.update_category_cells(updates)

    return {
        "message": "Categorizacao concluida.",
        "processed": len(details),
        "rows": details,
    }
