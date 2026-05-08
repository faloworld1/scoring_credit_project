# src/data/validation.py
import pandas as pd

EXPECTED_COLUMNS = ["SK_ID_CURR", "TARGET", "AMT_CREDIT", "AMT_INCOME_TOTAL"]
EXPECTED_TYPES   = {"TARGET": "int64", "AMT_CREDIT": "float64"}

def validate_schema(df: pd.DataFrame) -> bool:
    for col in EXPECTED_COLUMNS:
        assert col in df.columns, f"Colonne manquante : {col}"
    for col, dtype in EXPECTED_TYPES.items():
        assert str(df[col].dtype) == dtype, f"Type incorrect pour {col}"
    return True