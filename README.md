# Web application security

Part of the [SHADEX Research Portfolio](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio).

## Historical work

Earlier web and REST API testing notes and a web testing framework were recorded. A prior research report covered authorization, authentication and business logic; original report files have not been recovered.

## Publication status

Retrospective research summary prepared with AI assistance. The original implementation, reports and raw evidence are not included. Newly written recommendations are not evidence of completed tests.

## Documentation

- [Technical analysis and remediation](docs/RESEARCH.md)
- [CORS findings](docs/CORS-WHEN-IT-IS-A-FINDING.md)
- [Responsible disclosure](SECURITY.md)

## Reproducibility

- [Research protocol](docs/REPRODUCIBILITY.md)

- [New synthetic Python lab](labs/test_synthetic_lab.py)
- [Lab: CORS findings](labs/test_cors_policy.py)
- [CI workflow](.github/workflows/lab-tests.yml)

Run locally: `python -m unittest discover -s labs -p "test_*.py" -v`. This is a new AI-assisted educational example, not recovered historical code. Test outcomes remain unverified.
