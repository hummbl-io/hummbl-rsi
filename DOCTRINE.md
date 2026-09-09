# DOCTRINE.md — hummbl-rsi

**Status:** v0.1
**Steward:** HUMMBL Research Institute

## 1. Thesis

hummbl-rsi is recursive self-improvement research. HUMMBL RSI (Recursive Self-Improvement) research. Source code, examples, and tests for safe RSI methodology. The core bet is that recursive self-improvement research should be built with stdlib-only, dependency-free, and embeddable principles where applicable, following the HUMMBL governance framework.

## 2. Conceptual vocabulary

- **hummbl-rsi** — recursive self-improvement research
- **Technology** — Python 3.11+, pytest
- **Modules** — src/, examples/, tests/

## 3. Design principles

1. **Stdlib-only where applicable.** The codebase runs on Python 3.11+ with no third-party runtime deps where applicable, so it is auditable and supply-chain-safe.
2. **Proven before shipped.** Features are extracted only after surviving production or research validation.
3. **Receipt-evidenced.** Governance actions produce KRINEIA receipts for auditability.
4. **Fast-fail, never hang.** The system degrades gracefully rather than blocking indefinitely.
5. **Compliance-mappable.** Governed actions map to standard compliance frameworks where applicable.

## 4. Boundaries

hummbl-rsi provides recursive self-improvement research capabilities. It does not define governance runtime logic (that is hummbl-governance), mental model operators (that is hummbl-research), or fleet orchestration (that is hummbl-production).

## 5. Open questions

- How should the system scale as the HUMMBL fleet grows?
- What integration points with other HUMMBL repos are needed?
- How can compliance mapping stay current as frameworks evolve?
