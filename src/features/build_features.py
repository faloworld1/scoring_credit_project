# src/features/build_features.py
import pandas as pd
import numpy as np

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Ratios financiers clés (logique actuarielle/bancaire)
    df["ratio_dette_revenu"]     = df["AMT_CREDIT"] / (df["AMT_INCOME_TOTAL"] + 1)
    df["ratio_annuite_revenu"]   = df["AMT_ANNUITY"] / (df["AMT_INCOME_TOTAL"] + 1)
    df["ratio_credit_valeur"]    = df["AMT_CREDIT"] / (df["AMT_GOODS_PRICE"] + 1)
    df["revenu_par_membre"]      = df["AMT_INCOME_TOTAL"] / (df["CNT_FAM_MEMBERS"] + 1)

    # Ancienneté emploi (valeur négative dans le dataset)
    df["anciennete_emploi_abs"]  = df["DAYS_EMPLOYED"].apply(
        lambda x: abs(x) / 365 if x < 0 else np.nan
    )
    df["age_ans"]                = abs(df["DAYS_BIRTH"]) / 365

    # Flag anomalie (DAYS_EMPLOYED = 365243 = valeur aberrante)
    df["flag_emploi_anomalie"]   = (df["DAYS_EMPLOYED"] == 365243).astype(int)
    df["DAYS_EMPLOYED"]          = df["DAYS_EMPLOYED"].replace(365243, np.nan)

    # Interactions
    df["score_risque_composite"] = (
        df["ratio_dette_revenu"] * df["ratio_annuite_revenu"]
    )

    return df

def select_features(df: pd.DataFrame, target: str = "TARGET"):
    feature_cols = [c for c in df.columns if c not in [target, "SK_ID_CURR"]]
    X = df[feature_cols].select_dtypes(include=[float, int])
    y = df[target]
    return X, y