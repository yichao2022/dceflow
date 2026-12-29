# dceflow

A **verified** Python pipeline from raw discrete choice experiment (DCE) survey exports
to cost-effectiveness analysis (CEA) inputs.

Not another estimator wrapper. Estimation is delegated to
[xlogit](https://github.com/xlogit/xlogit) / [Apollo](https://apollochoicemodelling.com/);
dceflow owns the parts where errors hide and agents hallucinate:

1. **Canonical schema** — parse messy Qualtrics/REDCap wide exports into a
   validated analysis dataset (design matrix join, level decoding, opt-out coding).
2. **Model ladder** — MNL → mixed logit → latent class, with AIC/BIC comparison,
   draws-convergence checks, WTP-space error-ratio diagnostics, class-size stability.
3. **Golden-value verification** — reproduce published coefficient tables as
   regression tests; the pipeline fails CI if estimates drift.
4. **DCE → CEA** — WTP distributions mapped to cost-effectiveness inputs
   (QALY weights, discounting, ICER-ready tables).
5. Agent-callable: deterministic function API, MCP wrapper (planned).

## Status

Scaffolding. Roadmap in `CHANGELOG.md`.

## Install (after first PyPI release)

```bash
pip install dceflow
```

## License

MIT © 2026 Yichao Jin
