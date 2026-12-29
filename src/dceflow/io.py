"""Load long-format DCE exports and validate the invariants analysis depends on.

Supports the canonical JPAM analysis file (lowercase chid/alt, A/B/C) and
indexed variants (idx.chid/Alt, 1/2/3).
"""

from __future__ import annotations

import pandas as pd

STD_VARS = ["WaitTime_std", "VaccineEfficacy_std", "CashIncentives_std"]


def load_long(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    if "chid" in df.columns:
        set_id, alt_id = "chid", "alt"
    elif "idx.chid" in df.columns:
        set_id, alt_id = "idx.chid", "Alt"
    else:
        raise ValueError("no choice-id column (chid / idx.chid)")
    need = STD_VARS + ["Choice", "SideEffects", "VaccineOrigin", "ASC_optout",
                       "WaitTime", "VaccineEfficacy", "CashIncentives"]
    missing = [c for c in need if c not in df.columns]
    if missing:
        raise ValueError(f"missing required columns: {missing}")
    if "SideEffects_std" not in df.columns:
        df["SideEffects_std"] = (df["SideEffects"] - df["SideEffects"].mean()) / df["SideEffects"].std()
    per_set = df.groupby(set_id)["Choice"].sum()
    bad = per_set[per_set != 1]
    if len(bad):
        raise ValueError(f"{len(bad)} choice sets without exactly one chosen alternative")
    opt = df[df["ASC_optout"] == 1]
    if not (opt[["WaitTime", "VaccineEfficacy", "CashIncentives"]] == 0).all().all():
        raise ValueError("opt-out rows must have zeroed raw attributes")
    df.attrs["set_id"], df.attrs["alt_id"] = set_id, alt_id
    return df
