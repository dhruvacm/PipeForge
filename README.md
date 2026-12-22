# PipeForge – Automated Build and Deployment Pipeline

**PipeForge** is a lightweight DevOps CI/CD demonstration web application built with **Python**, **Flask**, **Pytest**, **GitHub Actions**, and **Render** (served with **Gunicorn**). It showcases how automated testing, syntax/build verification, and cloud deployment eliminate repetitive manual release steps.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Problem Statement](#problem-statement)
3. [Objectives](#objectives)
4. [Features](#features)
5. [System Architecture](#system-architecture)
6. [Technology Stack](#technology-stack)
7. [Project Folder Structure](#project-folder-structure)
8. [Local Setup (Windows PowerShell)](#local-setup-windows-powershell)
9. [Running the Flask Application](#running-the-flask-application)
10. [Running Automated Tests (Pytest)](#running-automated-tests-pytest)
11. [Git and GitHub Workflow](#git-and-github-workflow)
12. [GitHub Actions CI Workflow Explained](#github-actions-ci-workflow-explained)
13. [Deploying to Render](#deploying-to-render)
14. [API Endpoint Documentation](#api-endpoint-documentation)
15. [Future Enhancements](#future-enhancements)

---

## Project Overview

In modern software engineering, manually copying files, installing packages by hand, and forgetting to run tests before releasing updates causes downtime and human error. **PipeForge** demonstrates a clean, Docker-free CI/CD workflow:

1. A developer updates code locally and verifies it with Pytest.
2. Changes are committed with Git and pushed to GitHub.
3. **GitHub Actions** automatically checks out the repository, sets up Python 3.13, installs dependencies, runs syntax/build verification, and executes the Pytest test suite.
4. Once CI passes, **Render** deploys the Flask application using Gunicorn.

---

## Problem Statement

Manual build, test, and deployment processes are slow, inconsistent across developer machines, and prone to human mistakes—such as deploying untested code, missing dependencies, or forgetting configuration steps. Teams need a repeatable, automated pipeline that validates every code change before it reaches production.

---

## Objectives

- Build a functional Flask web application with a responsive DevOps status dashboard and JSON monitoring endpoints.
- Automate endpoint and configuration testing using **Pytest** and Flask's built-in test client.
- Implement a **GitHub Actions** Continuous Integration (CI) pipeline triggered on pushes and pull requests to `main`.
- Prepare production-ready hosting configuration (`Procfile`, `requirements.txt`, `PORT` and environment variable support) for **Render** without requiring Docker or WSL.

---

## Features

- **Modern DevOps Dashboard (`/`)**: Dark navy-and-blue responsive interface showing application version, environment, health state, 5-stage CI/CD pipeline visualization, technology stack, and an interactive live endpoint probe.
- **Health Check Endpoint (`/health`)**: Machine-readable JSON probe returning service health and version.
- **Status API Endpoint (`/api/status`)**: JSON telemetry reporting application name, version, active environment, operational status, and status message.
- **Environment-Driven Configuration**: Supports `APP_VERSION`, `ENVIRONMENT`, and `PORT` environment variables.
- **Automated Test Suite**: 8 Pytest test cases covering HTML rendering, HTTP status codes, JSON payloads, and runtime environment overrides.
- **GitHub Actions CI**: Automated Python 3.13 syntax checks, Flask app import verification, and Pytest execution on every push or pull request to `main`.

---

## System Architecture

```text
+-------------------+       git push        +-----------------------+
|   Developer PC    | --------------------> |   GitHub Repository   |
| (Python + Flask)  |                       |     (main branch)     |
+-------------------+                       +-----------+-----------+
                                                        |
                                                        | triggers
                                                        v
                                            +-----------------------+
                                            |    GitHub Actions     |
                                            | 1. Checkout code      |
                                            | 2. Setup Python 3.13  |
                                            | 3. Install deps       |
                                            | 4. Syntax/build check |
                                            | 5. Run Pytest suite   |
                                            +-----------+-----------+
                                                        |
                                                        | CI passes
                                                        v
                                            +-----------------------+
                                            |  Render Web Service   |
                                            |  Gunicorn WSGI Server |
                                            |  (Procfile / PORT)    |
                                            +-----------------------+
```

---

## Technology Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.13 | Core backend and test scripting language |
| **Web Framework** | Flask 3.1.3 | Routing, Jinja2 templates, and JSON REST endpoints |
| **WSGI Server** | Gunicorn 27.0.1 | Production HTTP server for Render deployment |
| **Testing** | Pytest 9.2.0 | Automated functional and API endpoint tests |
| **Version Control** | Git & GitHub | Source tracking and remote repository hosting |
| **CI Automation** | GitHub Actions | Automated build, syntax check, and test pipeline |
| **Cloud Hosting** | Render | Managed PaaS hosting connected to GitHub |

---

## Project Folder Structure

```text
PipeForge/
│
├── app.py                     # Flask application routes and runtime configuration
├── requirements.txt           # Pinned Python dependencies
├── Procfile                   # Gunicorn startup command for Render
├── README.md                  # Project documentation
├── .gitignore                 # Excludes venv, caches, secrets, and IDE files
│
├── templates/
│   └── index.html             # Responsive DevOps dashboard template
│
├── static/
│   └── style.css              # Dark navy/blue dashboard stylesheet
│
├── tests/
│   └── test_app.py            # Automated Pytest suite
│
└── .github/
    └── workflows/
        └── ci-cd.yml          # GitHub Actions CI workflow (and CD hook template)
```

---

## Local Setup (Windows PowerShell)

1. Open **PowerShell** and navigate to the project directory:
   ```powershell
   cd C:\Users\clmah\Projects\PipeForge
   ```

2. Create a virtual environment (skip this step if `venv\` already exists):
   ```powershell
   python -m venv venv
   ```

3. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   > **Note:** If PowerShell blocks script execution, allow scripts for the current session:
   > ```powershell
   > Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
   > .\venv\Scripts\Activate.ps1
   > ```

4. Install dependencies (if not already installed):
   ```powershell
   python -m pip install -r requirements.txt
   ```

---

## Running the Flask Application

With the virtual environment activated:

```powershell
python app.py
```

By default, the app starts on `http://127.0.0.1:5000` (listening on `0.0.0.0:5000`).

You can customize the version, environment, or port using PowerShell environment variables:

```powershell
$env:APP_VERSION = "1.0.0"
$env:ENVIRONMENT = "Development"
$env:PORT = "5000"
python app.py
```

Open your browser to:
- Dashboard: `http://127.0.0.1:5000/`
- Health Check: `http://127.0.0.1:5000/health`
- API Status: `http://127.0.0.1:5000/api/status`

---

## Running Automated Tests (Pytest)

Run the full test suite with verbose output:

```powershell
pytest -v
```

Perform the same syntax/build verification used in CI:

```powershell
python -m compileall -q app.py tests
```

---

## Git and GitHub Workflow

1. Initialize Git (if not already initialized) and verify ignored files:
   ```powershell
   git init
   git branch -M main
   git status
   ```
   Confirm `venv/` is **not** listed in `git status`.

2. Stage and commit your code:
   ```powershell
   git add .
   git commit -m "Build PipeForge Flask app, tests, CI workflow, and Render config"
   ```

3. Connect to your GitHub repository and push:
   ```powershell
   git remote add origin https://github.com/<your-username>/PipeForge.git
   git push -u origin main
   ```

---

## GitHub Actions CI Workflow Explained

The workflow file [`.github/workflows/ci-cd.yml`](.github/workflows/ci-cd.yml) runs automatically on every `push` or `pull_request` targeting `main`:

1. **Checkout repository (`actions/checkout@v4`)**: Downloads the latest repository commit onto the Ubuntu runner.
2. **Set up Python 3.13 (`actions/setup-python@v5`)**: Installs Python 3.13 and caches pip packages.
3. **Install dependencies**: Runs `pip install -r requirements.txt`.
4. **Syntax and build verification**: Runs `python -m compileall -q app.py tests` and imports `app` to verify there are no syntax or module errors.
5. **Automated testing**: Runs `pytest -v` to validate all routes and JSON contracts.
6. **Status reporting**: Prints clear pass/fail output in the GitHub Actions run summary.

An optional commented `deploy-to-render` job is also prepared in `ci-cd.yml` so you can trigger Render deployments via a GitHub Secret (`RENDER_DEPLOY_HOOK_URL`) after Render is configured.

---

## Deploying to Render

1. Create a free account at [render.com](https://render.com) and sign in with GitHub.
2. Click **New +** -> **Web Service** and connect your `PipeForge` GitHub repository.
3. Configure the service settings:
   - **Runtime**: `Python 3`
   - **Branch**: `main`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT` (also defined in `Procfile`)
4. Add environment variables in Render (**Environment** tab):
   - `APP_VERSION` = `1.0.0`
   - `ENVIRONMENT` = `Production`
5. Click **Create Web Service** and wait for the live URL (e.g., `https://pipeforge.onrender.com`).
6. *(Optional)* To trigger deployments only after GitHub Actions CI passes:
   - In Render, disable Auto-Deploy or copy the **Deploy Hook URL** from **Settings**.
   - In GitHub, go to **Settings -> Secrets and variables -> Actions -> New repository secret**, name it `RENDER_DEPLOY_HOOK_URL`, and paste the URL.
   - Uncomment the `deploy-to-render` job in `.github/workflows/ci-cd.yml` and push to `main`.

---

## API Endpoint Documentation

### `GET /`
Renders the PipeForge HTML dashboard displaying the project overview, version, environment, health status, 5-stage pipeline visualization, technology stack, and live endpoint probe.

### `GET /health`
Returns health status for uptime monitors and load balancers.

**Response (`200 OK`):**
```json
{
  "status": "healthy",
  "application": "PipeForge",
  "version": "1.0.0"
}
```

### `GET /api/status`
Returns detailed application runtime status and environment metadata.

**Response (`200 OK`):**
```json
{
  "application": "PipeForge",
  "version": "1.0.0",
  "environment": "Development",
  "status": "running",
  "message": "PipeForge application is operational"
}
```

---

## Future Enhancements

- Add linting and formatting checks (`flake8` or `ruff`) to the GitHub Actions CI pipeline.
- Store and display recent GitHub Actions build history via the GitHub REST API.
- Add staging and production multi-environment promotion gates.
- Integrate automated code coverage reporting with `pytest-cov`.
