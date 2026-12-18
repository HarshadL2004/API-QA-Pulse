<h1 align="center">API QA Pulse</h1>

<p align="center">
  A local-first REST API testing framework for realistic, repeatable quality checks.
  <br>
  Built with FastAPI, pytest, requests, JSON Schema, and Allure.
</p>

<p align="center">
  <a href="https://github.com/d4tr3s14/api-testing-framework/actions/workflows/ci.yml">
    <img src="https://github.com/d4tr3s14/api-testing-framework/actions/workflows/ci.yml/badge.svg" alt="CI">
  </a>
  <img src="https://img.shields.io/badge/Python-3.10--3.13-3776AB?logo=python&logoColor=white" alt="Python 3.10 to 3.13">
  <img src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white" alt="pytest">
  <img src="https://img.shields.io/badge/contracts-JSON%20Schema-6F42C1" alt="JSON Schema contracts">
  <img src="https://img.shields.io/badge/reports-Allure-FF4D56?logo=allure&logoColor=white" alt="Allure reports">
</p>

<p align="center">
  <a href="https://d4tr3s14.github.io/api-testing-framework/">View the Allure report</a>
  &nbsp;&middot;&nbsp;
  <a href="docs/architecture.md">Explore the architecture</a>
  &nbsp;&middot;&nbsp;
  <a href="docs/GUIA.md">Read the Spanish getting-started guide</a>
</p>

---

## Contents

[Overview](#overview) &middot;
[Coverage](#what-it-tests) &middot;
[Architecture](#how-it-works) &middot;
[Quick start](#quick-start) &middot;
[API reference](#explore-the-api) &middot;
[Allure reports](#allure-reports) &middot;
[Project layout](#project-layout)

## Overview

**API QA Pulse** is a self-contained API testing project: it includes both a
FastAPI service (the system under test) and the pytest suite that exercises it.
Tests send real HTTP requests to a local server; no public API, database, or
external credentials are required.

The demo service models the fictional **Veridian** investment platform. Its
customers and balances are synthetic, deterministic, and stored in memory.

| 45 automated tests | Python 3.10-3.13 CI matrix | Local API with real HTTP |
|:---:|:---:|:---:|
| Functional, auth, boundary, and contract checks | Same suite runs across four Python versions | Fixtures start and stop the test server |

## What it tests

| Area | Examples |
|---|---|
| **Health and docs** | Health check and branded interactive API reference |
| **Authentication** | Token issuance, expiry, malformed credentials and authorization headers |
| **Customers** | Create/read, listing, segment filters, pagination, validation, and not-found cases |
| **Balances** | Retrieval, valid fund values, and share percentages totaling 100% |
| **API contracts** | Response payloads checked against JSON Schema |

The in-memory customer data and issued tokens reset between tests so each case
starts from a predictable state.

## How it works

```mermaid
flowchart LR
    P[pytest] --> F[conftest fixtures]
    F -->|start on a reserved local port| U[Uvicorn]
    T[tests] --> C[APIClient]
    C -->|HTTP requests| A[FastAPI service]
    A --> D[(Synthetic in-memory data)]
    T --> S[JSON Schema validator]
    T -. request and response evidence .-> R[Allure]
```

The session fixture starts Uvicorn and waits for `/health`. Tests then use the
shared `APIClient` to exercise the service over HTTP. Function-scoped fixtures
provide authentication and reset the in-memory state before each test. The
test server shuts down when pytest finishes.

## Quick start

### Requirements

- Python 3.10-3.13
- Git
- Optional: [Allure CLI](https://allurereport.org/docs/install/) to view reports locally

### 1. Get the project and install dependencies

```bash
git clone https://github.com/d4tr3s14/api-testing-framework.git
cd api-testing-framework
python -m venv .venv
```

Activate the virtual environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install the requirements:

```bash
python -m pip install -r requirements.txt
```

### 2. Run the tests

```bash
python -m pytest
```

The suite currently reports **45 passed**. It starts its own API server on a
free local port; you do not need to launch the API separately.

## Explore the API

To run the service manually:

```bash
python -m uvicorn app.main:app --reload
```

Open the branded Swagger UI at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
The OpenAPI document is available at
[http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json).

| Method | Endpoint | Purpose | Authentication |
|---|---|---|---|
| `GET` | `/health` | Service health check | Not required |
| `POST` | `/auth/token` | Issue a demo bearer token | Demo credentials |
| `GET` | `/api/v1/customers` | List, filter, and paginate customers | Bearer token |
| `GET` | `/api/v1/customers/{customer_id}` | Retrieve a customer | Bearer token |
| `POST` | `/api/v1/customers` | Create a customer | Bearer token |
| `GET` | `/api/v1/customers/{customer_id}/balances` | Retrieve customer balances | Bearer token |

Demo credentials for `POST /auth/token`:

```text
client_id:     veridian-demo
client_secret: demo-secret
```

These credentials and all API data are fictional and intended only for the
local demo.

## Allure reports

Each API request and response is attached to its Allure test result. To run
the suite and open the local report in one step:

```powershell
# Windows
.\scripts\run_demo.ps1
```

```bash
# macOS / Linux
./scripts/run_demo.sh
```

If Allure CLI is not installed, the scripts still run the tests and explain how
to install the optional report viewer. CI uploads Allure results for each
Python version; pushes to `main` or `master` also publish the report to GitHub
Pages.

## Project layout

```text
api-testing-framework/
├── app/
│   ├── main.py                 # FastAPI routes, auth, and Swagger UI setup
│   ├── data.py                 # Synthetic customers and balances
│   └── static/docs.css         # Responsive Swagger UI theme
├── tests/
│   ├── schemas/                # JSON Schema API contracts
│   ├── test_auth.py            # Authentication and token behavior
│   ├── test_balances.py        # Balance and business-rule checks
│   ├── test_contracts.py       # Response schema checks
│   ├── test_customers.py       # Customer workflows and validation
│   └── test_health.py          # Health and docs smoke checks
├── utils/
│   ├── api_client.py           # HTTP client and Allure attachments
│   └── schema_validator.py     # JSON Schema validation helper
├── .github/workflows/ci.yml    # Python matrix, tests, and report publishing
├── conftest.py                 # Server lifecycle and test fixtures
├── docs/                       # Architecture and Spanish guide
├── scripts/                    # Allure demo runners
├── pytest.ini
└── requirements.txt
```

## Technology

- **Python 3.10-3.13** — supported versions exercised by CI
- **pytest** and **requests** — test runner and real HTTP client
- **FastAPI** and **Uvicorn** — local system under test
- **JSON Schema** — response contract validation
- **Allure** — request/response evidence and test reports
- **GitHub Actions** — multi-version continuous integration

## Related project

API QA Pulse complements
[`data-quality-framework`](https://github.com/d4tr3s14/data-quality-framework),
which tests the same fictional Veridian platform at the data-warehouse layer.
Together, they demonstrate API-level and data-level quality checks.

## License

This project is released under the [MIT License](LICENSE).
