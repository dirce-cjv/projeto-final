from datetime import date, datetime

import pandas as pd


EXPECTED_COLUMNS = ["Data", "Descricao", "Valor"]
ALTERNATIVE_COLUMNS = ["Data", "Descrição", "Valor"]


def _to_serializable_date(value) -> str:
    if pd.isna(value):
        return ""

    if isinstance(value, pd.Timestamp):
        return value.strftime("%Y-%m-%d")

    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d")

    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")

    return str(value).strip()


def read_expenses_excel(file_storage) -> list[dict]:
    dataframe = pd.read_excel(file_storage)

    columns = list(dataframe.columns)
    if columns == ALTERNATIVE_COLUMNS:
        dataframe.columns = EXPECTED_COLUMNS
        columns = EXPECTED_COLUMNS

    if columns != EXPECTED_COLUMNS:
        raise ValueError("O Excel deve conter exatamente as colunas: Data, Descrição, Valor.")

    dataframe = dataframe.dropna(how="all")
    if dataframe.empty:
        raise ValueError("O arquivo Excel nao possui linhas para importacao.")

    expenses = []
    for _, row in dataframe.iterrows():
        expenses.append(
            {
                "Data": _to_serializable_date(row["Data"]),
                "Descricao": str(row["Descricao"]).strip() if not pd.isna(row["Descricao"]) else "",
                "Valor": "" if pd.isna(row["Valor"]) else str(row["Valor"]).strip(),
            }
        )

    return expenses
