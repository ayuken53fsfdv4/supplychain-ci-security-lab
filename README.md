# Supply-chain security in CI — GitHub-native features demo

A small **synthetic sandbox** that exercises GitHub's built-in software supply-chain
security features end to end, and shows which are available on which plan/visibility.
Everything here is **synthetic** — no real application, no private data.

## Intentional (synthetic) weaknesses — planted so the scanners have something to find
- `requirements.txt` — old pinned dependencies with **known CVEs** (Dependabot / Grype detect these).
- `app/main.py` — deliberate **SAST sinks** (`subprocess(shell=True)`, `yaml.load`) for CodeQL.
- `scripts/make_model.py` — a **ModelScan detection fixture**: a pickle whose `__reduce__` calls
  `os.system` (payload is a harmless `echo`). Demonstrates unsafe-pickle detection.

## What each workflow / setting demonstrates
| File | Feature | Notes |
|---|---|---|
| `.github/dependabot.yml` | **Dependabot** (dependency CVE alerts + auto-update PRs) | GitHub-native |
| `.github/workflows/codeql.yml` | **CodeQL** static analysis (SAST) | private repos need GitHub Advanced Security |
| `.github/workflows/supply-chain.yml` | **SBOM (Syft → CycloneDX)** + dependency submission | machine-readable bill of materials |
| " | **Grype** vulnerability scan → SARIF | code-scanning UI needs Advanced Security on private |
| " | **ModelScan** on the pickle fixture | unsafe-serialization detection |
| " | **`actions/attest-build-provenance`** (SLSA provenance) | not available on user-owned private repos |
| " | **cosign** keyless signing (OIDC / Fulcio / Rekor) | Sigstore public infra, plan-independent |
| Repo **Ruleset** (set via API) | required status checks before merge | private repos need a paid plan |

## Purpose
A reproducible reference for **which supply-chain controls are free vs plan-gated** on GitHub,
and how the same controls compare to other CI platforms (e.g. Azure DevOps). See `RESULTS.md`
for the measured outcomes on this repository.

> Do not run `app/main.py` — the sinks are intentionally unsafe. This repo exists to be scanned, not executed.
