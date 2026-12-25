def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "seekhscape-api"}
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["content-security-policy"] == "default-src 'none'; frame-ancestors 'none'"


def test_public_config_has_no_secrets(client):
    response = client.get("/api/config/public")
    assert response.status_code == 200
    assert "key" not in response.text.lower()
    assert response.json()["conversation"]["openai"] == "not_configured"


def test_error_shape_and_limits(client):
    assert client.get("/api/nope").json()["error"]["code"] == "NOT_FOUND"
    assert client.post("/api/health").json()["error"]["code"] == "METHOD_NOT_ALLOWED"
    big = client.post("/api/health", content=b"x" * (70 * 1024), headers={"content-type": "application/json"})
    assert big.status_code == 413


def test_request_id_echo(client):
    assert client.get("/api/health", headers={"x-request-id": "abcd1234efgh"}).headers["x-request-id"] == "abcd1234efgh"


def test_docs_location(client):
    assert client.get("/api/openapi.json").status_code == 200
    docs = client.get("/api/docs")
    assert docs.status_code == 200
    assert "content-security-policy" not in docs.headers
