"""
API Test Suite — Job Listings Endpoint
Target: Local Flask mock server (self-contained, no external network required)

Covers:
  - Status codes
  - Response schema validation
  - Filtering and pagination
  - Edge cases: invalid IDs, missing resources, boundary values
  - CRUD: POST, PUT, PATCH, DELETE
  - Response headers and performance
"""
import pytest
import time


# ── Smoke ─────────────────────────────────────────────────────────────────────

@pytest.mark.smoke
@pytest.mark.api
def test_get_all_jobs_returns_200(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts")
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"


@pytest.mark.smoke
@pytest.mark.api
def test_get_all_jobs_returns_list(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts")
    data = resp.json()
    assert isinstance(data, list) and len(data) > 0


# ── Schema validation ─────────────────────────────────────────────────────────

@pytest.mark.api
@pytest.mark.regression
def test_job_schema_has_required_fields(api_client):
    jobs = api_client.get(f"{api_client.base_url}/posts").json()
    required = {"id", "title", "body", "userId"}
    for job in jobs[:5]:
        missing = required - job.keys()
        assert not missing, f"Job {job.get('id')} missing: {missing}"


@pytest.mark.api
def test_job_id_is_integer(api_client):
    job = api_client.get(f"{api_client.base_url}/posts/1").json()
    assert isinstance(job["id"], int)


@pytest.mark.api
def test_job_title_is_non_empty_string(api_client):
    job = api_client.get(f"{api_client.base_url}/posts/1").json()
    assert isinstance(job["title"], str) and len(job["title"].strip()) > 0


# ── Single resource retrieval ─────────────────────────────────────────────────

@pytest.mark.smoke
@pytest.mark.api
def test_get_single_job_returns_correct_id(api_client):
    job_id = 5
    resp = api_client.get(f"{api_client.base_url}/posts/{job_id}")
    assert resp.status_code == 200
    assert resp.json()["id"] == job_id


@pytest.mark.api
@pytest.mark.regression
def test_get_nonexistent_job_returns_404(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts/99999")
    assert resp.status_code == 404, \
        f"Expected 404 for missing resource, got {resp.status_code}"


@pytest.mark.api
def test_get_job_with_string_id_returns_error(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts/abc")
    assert resp.status_code in (400, 404), \
        f"String ID should not return 200, got {resp.status_code}"


# ── Filtering / pagination ────────────────────────────────────────────────────

@pytest.mark.api
@pytest.mark.regression
def test_filter_jobs_by_user(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts", params={"userId": 1})
    jobs = resp.json()
    assert len(jobs) > 0, "Should return jobs for userId=1"
    assert all(j["userId"] == 1 for j in jobs), "All jobs should belong to userId=1"


@pytest.mark.api
def test_pagination_limit(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts", params={"_limit": 5})
    assert len(resp.json()) == 5


@pytest.mark.api
def test_pagination_start(api_client):
    all_jobs = api_client.get(f"{api_client.base_url}/posts", params={"_limit": 10}).json()
    page2    = api_client.get(f"{api_client.base_url}/posts", params={"_start": 5, "_limit": 5}).json()
    assert page2[0]["id"] == all_jobs[5]["id"], "_start offset should be correct"


# ── Create ────────────────────────────────────────────────────────────────────

@pytest.mark.api
@pytest.mark.regression
def test_create_job_returns_201(api_client):
    payload = {"title": "QA Engineer", "body": "Testing all the things", "userId": 1}
    resp = api_client.post(f"{api_client.base_url}/posts", json=payload)
    assert resp.status_code == 201


@pytest.mark.api
def test_create_job_returns_assigned_id(api_client):
    payload = {"title": "Senior QA", "body": "Automation focus", "userId": 2}
    resp = api_client.post(f"{api_client.base_url}/posts", json=payload)
    assert "id" in resp.json()


@pytest.mark.api
def test_create_job_reflects_payload(api_client):
    payload = {"title": "Test Lead", "body": "Lead QA efforts", "userId": 3}
    data = api_client.post(f"{api_client.base_url}/posts", json=payload).json()
    assert data["title"] == payload["title"]
    assert data["body"]  == payload["body"]


# ── Update ────────────────────────────────────────────────────────────────────

@pytest.mark.api
@pytest.mark.regression
def test_update_job_returns_200(api_client):
    payload = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
    resp = api_client.put(f"{api_client.base_url}/posts/1", json=payload)
    assert resp.status_code == 200


@pytest.mark.api
def test_partial_update_returns_200(api_client):
    resp = api_client.patch(f"{api_client.base_url}/posts/1", json={"title": "Patched"})
    assert resp.status_code == 200
    assert resp.json()["title"] == "Patched"


# ── Delete ────────────────────────────────────────────────────────────────────

@pytest.mark.api
@pytest.mark.regression
def test_delete_job_returns_200(api_client):
    resp = api_client.delete(f"{api_client.base_url}/posts/1")
    assert resp.status_code == 200


# ── Headers & performance ─────────────────────────────────────────────────────

@pytest.mark.api
def test_response_content_type_is_json(api_client):
    resp = api_client.get(f"{api_client.base_url}/posts/1")
    assert "application/json" in resp.headers.get("Content-Type", "")


@pytest.mark.api
def test_response_time_under_1_second(api_client):
    start = time.time()
    api_client.get(f"{api_client.base_url}/posts")
    elapsed = time.time() - start
    assert elapsed < 1.0, f"Response took {elapsed:.3f}s"
