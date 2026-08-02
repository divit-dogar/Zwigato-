import logging

from fastapi.testclient import TestClient


def test_request_logging(
    client: TestClient,
    caplog,
) -> None:
    with caplog.at_level(logging.INFO):
        response = client.get("/openapi.json")

    assert response.status_code == 200

    messages = [
        record.getMessage()
        for record in caplog.records
    ]

    assert any(
        "Request started" in message
        for message in messages
    )

    assert any(
        "Request completed" in message
        for message in messages
    )