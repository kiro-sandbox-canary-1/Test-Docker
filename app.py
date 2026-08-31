"""A minimal Flask application used to learn Docker.

This module exposes a tiny web API with two endpoints:

* ``GET /health`` - a health check that reports service status.
* ``GET /greet/<name>`` - a friendly greeting endpoint.

The ``create_app`` factory makes the app easy to import and test with
pytest, and ``app`` is the WSGI object that the container serves.
"""

from flask import Flask, jsonify


def create_app() -> Flask:
    """Create and configure the Flask application.

    Using an application factory keeps the app importable from tests
    without starting a server, which is a common Flask best practice.
    """
    app = Flask(__name__)

    @app.get("/health")
    def health():
        """Return a simple health/status payload."""
        return jsonify(status="ok", service="test-docker")

    @app.get("/greet/<name>")
    def greet(name: str):
        """Return a greeting for the supplied name."""
        return jsonify(message=f"Hello, {name}!")

    return app


# Module-level app instance for WSGI servers and `flask run`.
app = create_app()


if __name__ == "__main__":
    # Bind to 0.0.0.0 so the app is reachable from outside the container.
    app.run(host="0.0.0.0", port=8000)
