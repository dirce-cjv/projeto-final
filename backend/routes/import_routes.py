from flask import Blueprint, jsonify, request

from services.excel_service import read_expenses_excel
from services.sheets_service import SheetsService

import_blueprint = Blueprint("import", __name__, url_prefix="/import")


@import_blueprint.post("/expenses")
def import_expenses():
    file = request.files.get("file")
    if file is None or file.filename == "":
        return jsonify({"error": "Arquivo Excel e obrigatorio."}), 400

    try:
        expenses = read_expenses_excel(file)
        sheets_service = SheetsService()

        last_id = sheets_service.get_last_id()
        rows_to_insert = []

        for index, expense in enumerate(expenses, start=1):
            rows_to_insert.append(
                [
                    str(last_id + index),
                    expense["Data"],
                    expense["Descricao"],
                    expense["Valor"],
                    "",
                ]
            )

        sheets_service.append_rows(rows_to_insert)

        return (
            jsonify(
                {
                    "message": "Importacao concluida com sucesso.",
                    "imported_rows": len(rows_to_insert),
                    "start_id": last_id + 1 if rows_to_insert else None,
                    "end_id": last_id + len(rows_to_insert) if rows_to_insert else None,
                }
            ),
            200,
        )
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except Exception as error:
        return jsonify({"error": f"Erro interno: {error}"}), 500
