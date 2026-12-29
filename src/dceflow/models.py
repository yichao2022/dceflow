"""Choice model fits. ponytail: delegates to xlogit; never re-implement estimators."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from xlogit import MultinomialLogit


@dataclass
class Fit:
    coefficients: dict[str, float]
    loglikelihood: float


def shared_logit(df: pd.DataFrame, vars: list[str]) -> Fit:
    """One coefficient per variable (conditional-logit form). An ASC dummy that
    is nonzero only on the opt-out row acts as an alternative-specific constant.
    Verified 2026-12-28: reproduces JPAM Wuhan Table 2 CL column to 3 decimals."""
    m = MultinomialLogit()
    m.fit(X=df[vars].to_numpy(float), y=df["Choice"].to_numpy(int),
          varnames=vars, alts=pd.Categorical(df[df.attrs["alt_id"]]).codes,
          ids=df[df.attrs["set_id"]].to_numpy(), fit_intercept=False, verbose=0)
    return Fit(coefficients=dict(zip(m.coeff_names, m.coeff_)),
               loglikelihood=float(m.loglikelihood))
