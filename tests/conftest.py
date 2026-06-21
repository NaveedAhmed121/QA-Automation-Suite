"""
Shared fixtures for the QA Automation Suite.
Local Flask mock server so API tests run without any external network.
"""
import threading
import time
import pytest
import requests
from flask import Flask, jsonify, request as flask_request
from playwright.sync_api import sync_playwright

JOBS = [
    {"id": i, "userId": (i % 5) + 1, "title": f"Job Title {i}", "body": f"Description for job {i}"}
    for i in range(1, 21)
]

def create_mock_app():
    app = Flask(__name__)
    app.config["TESTING"] = True

    @app.get("/posts")
    def get_posts():
        data = JOBS.copy()
        user_id = flask_request.args.get("userId", type=int)
        if user_id:
            data = [j for j in data if j["userId"] == user_id]
        start = flask_request.args.get("_start", type=int, default=0)
        limit = flask_request.args.get("_limit", type=int)
        data = data[start:]
        if limit:
            data = data[:limit]
        return jsonify(data)

    @app.get("/posts/<job_id>")
    def get_post(job_id):
        if not job_id.isdigit():
            return jsonify({"error": "Invalid ID"}), 400
        job = next((j for j in JOBS if j["id"] == int(job_id)), None)
        if not job:
            return jsonify({}), 404
        return jsonify(job)

    @app.post("/posts")
    def create_post():
        body = flask_request.get_json()
        new_job = {**body, "id": max(j["id"] for j in JOBS) + 1}
        return jsonify(new_job), 201

    @app.put("/posts/<int:job_id>")
    def update_post(job_id):
        body = flask_request.get_json()
        return jsonify({**body, "id": job_id})

    @app.route("/posts/<int:job_id>", methods=["PATCH"])
    def patch_post(job_id):
        body = flask_request.get_json()
        job = next((j for j in JOBS if j["id"] == job_id), {})
        return jsonify({**job, **body})

    @app.delete("/posts/<int:job_id>")
    def delete_post(job_id):
        return jsonify({}), 200

    return app


@pytest.fixture(scope="session")
def mock_server():
    app = create_mock_app()
    t = threading.Thread(
        target=lambda: app.run(port=5055, use_reloader=False, threaded=True),
        daemon=True,
    )
    t.start()
    for _ in range(20):
        try:
            requests.get("http://localhost:5055/posts", timeout=1)
            break
        except Exception:
            time.sleep(0.2)
    yield "http://localhost:5055"


@pytest.fixture(scope="session")
def api_client(mock_server):
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    session.base_url = mock_server
    yield session
    session.close()


@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        yield context
        context.close()
        browser.close()


@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()
