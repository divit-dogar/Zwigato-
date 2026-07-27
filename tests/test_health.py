from fastapi.testclient import TestClient


def test_swagger_docs_available(
    client: TestClient,
) -> None:
    response = client.get("/docs")

    assert response.status_code == 200


def test_openapi_schema_available(
    client: TestClient,
) -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200

    body = response.json()

    assert "openapi" in body
    assert "paths" in body