from app.services.column_mapping_service import (
    analyze_feature_availability,
    get_candidate_logical_columns,
    get_feature_requirements,
)


def _feature(response, feature_name: str):
    return next(feature for feature in response.features if feature.feature_name == feature_name)


def test_candidate_columns_are_logical_concepts() -> None:
    columns = get_candidate_logical_columns()
    names = [column.name for column in columns]

    assert "supplier_name" in names
    assert "purchase_order_id" in names
    assert "total_amount" in names
    assert len(names) == len(set(names))


def test_feature_requirements_include_expected_mvp_features() -> None:
    requirements = get_feature_requirements()
    feature_names = [requirement.feature_name for requirement in requirements]

    assert "total_purchase_amount" in feature_names
    assert "average_delivery_delay" in feature_names
    assert "late_purchase_orders" in feature_names


def test_amount_features_accept_total_amount() -> None:
    response = analyze_feature_availability(["supplier_name", "total_amount"])

    total_amount = _feature(response, "total_purchase_amount")
    supplier_ranking = _feature(response, "supplier_ranking_by_amount")

    assert total_amount.is_available is True
    assert total_amount.satisfied_by == ["total_amount"]
    assert supplier_ranking.is_available is True
    assert supplier_ranking.missing_columns == []


def test_amount_features_accept_unit_price_and_quantity_ordered() -> None:
    response = analyze_feature_availability(["unit_price", "quantity_ordered"])

    total_amount = _feature(response, "total_purchase_amount")

    assert total_amount.is_available is True
    assert total_amount.satisfied_by == ["unit_price", "quantity_ordered"]


def test_delivery_delay_features_require_order_and_delivery_dates() -> None:
    response = analyze_feature_availability(["order_date"])

    average_delay = _feature(response, "average_delivery_delay")

    assert average_delay.is_available is False
    assert average_delay.missing_columns == ["delivery_date"]


def test_impossible_feature_returns_missing_logical_columns() -> None:
    response = analyze_feature_availability(["supplier_name"])

    order_count = _feature(response, "supplier_ranking_by_order_count")

    assert order_count.is_available is False
    assert order_count.missing_columns == ["purchase_order_id"]
