"""Reproduce published JPAM Table 2 from the canonical analysis dataset.

Skipped unless DCEFLOW_JPAM_DATA points at the private row-level CSV
(human-subject data is never committed; golden JSON carries the benchmarks).
"""

import json
import os
from pathlib import Path

import pytest

from dceflow.io import load_long
from dceflow.models import shared_logit

GOLDEN = Path(__file__).parent / "golden" / "jpam_wuhan.json"
DATA = os.environ.get("DCEFLOW_JPAM_DATA", "")
SHARED = ["WaitTime_std", "VaccineEfficacy_std", "SideEffects_std",
          "CashIncentives_std", "VaccineOrigin", "ASC_optout"]

COEF_TOL = 0.002  # achieved match is 3-decimal exact; no slack beyond rounding


@pytest.fixture(scope="module")
def golden():
    return json.loads(GOLDEN.read_text())


@pytest.fixture(scope="module")
def fit():
    if not DATA or not Path(DATA).exists():
        pytest.skip("private JPAM data not present")
    return shared_logit(load_long(DATA), SHARED)


def test_dataset_shape(golden):
    if not DATA or not Path(DATA).exists():
        pytest.skip("private JPAM data not present")
    df = load_long(DATA)
    assert len(df) == golden["dataset"]["rows"]
    assert df[df.attrs["set_id"]].nunique() == golden["dataset"]["choice_sets"]


def test_published_cl_coefficients_reproduced(golden, fit):
    # matches the paper's "Conditional Logit" column (ASC included in the fit
    # even though the published table shows '---' for it)
    for k, want in golden["models"]["conditional_logit"]["coefficients"].items():
        assert fit.coefficients[k] == pytest.approx(want, abs=COEF_TOL), k


# loglikelihood and the paper's "Multinomial Logit" column are deliberately NOT
# asserted: golden JSON documents an unresolved ~4x LL scale factor and a
# non-reproducing MNL column; pending owner decision (see reproduction_status).
