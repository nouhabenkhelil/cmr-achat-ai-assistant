from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_candidate_columns_route_returns_logical_columns() -> None:
    response = client.get("/api/purchases/mapping/candidate-columns")

    assert response.status_code == 200
    payload = response.json()
    names = [column["name"] for column in payload]
    assert "supplier_name" in names
    assert "order_date" in names


def test_feature_requirements_route_returns_mvp_features() -> None:
    response = client.get("/api/purchases/mapping/feature-requirements")

    assert response.status_code == 200
    payload = response.json()
    names = [feature["feature_name"] for feature in payload]
    assert "purchase_summary" in names
    assert "late_purchase_orders" in names


def test_mapping_analyze_route_returns_available_and_missing_features() -> None:
    response = client.post(
        "/api/purchases/mapping/analyze",
        json={"available_logical_columns": ["supplier_name", "total_amount"]},
    )

    assert response.status_code == 200
    payload = response.json()
    features = {feature["feature_name"]: feature for feature in payload["features"]}
    assert features["supplier_ranking_by_amount"]["is_available"] is True
    assert features["average_delivery_delay"]["is_available"] is False
    assert features["average_delivery_delay"]["missing_columns"] == [
        "delivery_date",
        "order_date",
    ]


def test_mapping_analyze_route_validates_payload() -> None:
    response = client.post(
        "/api/purchases/mapping/analyze",
        json={"available_logical_columns": "supplier_name"},
    )

    assert response.status_code == 422
