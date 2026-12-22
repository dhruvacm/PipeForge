"""PipeForge Flask web application for CI/CD pipeline demonstration."""

import os
from flask import Flask, jsonify, render_template

app = Flask(__name__)

APP_NAME = "PipeForge"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "Development")

PIPELINE_STAGES = [
    {
        "number": "01",
        "name": "Source Code",
        "description": "Write and update Flask application code and unit tests locally.",
        "status": "Completed",
        "state": "success",
    },
    {
        "number": "02",
        "name": "GitHub Repository",
        "description": "Commit changes and push branches to GitHub version control.",
        "status": "Tracked",
        "state": "success",
    },
    {
        "number": "03",
        "name": "Build",
        "description": "Install dependencies and run Python syntax and bytecode checks.",
        "status": "Automated",
        "state": "active",
    },
    {
        "number": "04",
        "name": "Automated Testing",
        "description": "Execute the Pytest suite via GitHub Actions on every push or PR.",
        "status": "Verified",
        "state": "success",
    },
    {
        "number": "05",
        "name": "Deployment",
        "description": "Serve production builds with Gunicorn on Render cloud hosting.",
        "status": "Ready",
        "state": "ready",
    },
]

TECH_STACK = [
    {"name": "Python", "role": "Runtime (3.13)", "category": "Language"},
    {"name": "Flask", "role": "Web & REST API", "category": "Framework"},
    {"name": "Git", "role": "Version Control", "category": "SCM"},
    {"name": "GitHub", "role": "Remote Repository", "category": "Platform"},
    {"name": "GitHub Actions", "role": "CI Automation", "category": "CI/CD"},
    {"name": "Pytest", "role": "Automated Testing", "category": "QA"},
    {"name": "Render", "role": "Cloud Deployment", "category": "Hosting"},
]


def _runtime_config() -> tuple[str, str]:
    """Return current application version and environment from env vars."""
    version = os.getenv("APP_VERSION", APP_VERSION)
    environment = os.getenv("ENVIRONMENT", ENVIRONMENT)
    return version, environment


@app.route("/")
def home():
    """Render the PipeForge DevOps dashboard homepage."""
    version, environment = _runtime_config()
    return render_template(
        "index.html",
        app_name=APP_NAME,
        subtitle="Automated Build and Deployment Pipeline",
        version=version,
        environment=environment,
        health_status="Healthy",
        pipeline_stages=PIPELINE_STAGES,
        tech_stack=TECH_STACK,
    )


@app.route("/health")
def health():
    """Return application health check JSON for monitoring and readiness probes."""
    version, _ = _runtime_config()
    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "version": version,
    }), 200


@app.route("/api/status")
def status():
    """Return runtime status, version, and environment metadata as JSON."""
    version, environment = _runtime_config()
    return jsonify({
        "application": APP_NAME,
        "version": version,
        "environment": environment,
        "status": "running",
        "message": "PipeForge application is operational",
    }), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
