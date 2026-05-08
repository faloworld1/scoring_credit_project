# src/data/ingestion.py
import pandas as pd
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def load_raw_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    logger.info(f"Données chargées : {df.shape}")
    return df

def load_and_merge(data_dir: Path) -> pd.DataFrame:
    app       = pd.read_csv(data_dir / "application_train.csv")
    bureau    = pd.read_csv(data_dir / "bureau.csv")
    prev_app  = pd.read_csv(data_dir / "previous_application.csv")

    # Agrégations bureau
    bureau_agg = bureau.groupby("SK_ID_CURR").agg(
        nb_credits=("SK_ID_BUREAU", "count"),
        dette_totale=("AMT_CREDIT_SUM", "sum"),
        dette_active=("AMT_CREDIT_SUM_DEBT", "sum"),
    ).reset_index()

    df = app.merge(bureau_agg, on="SK_ID_CURR", how="left")
    return df