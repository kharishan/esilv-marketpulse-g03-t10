import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
)


def test_align_series_keeps_common_dates():
    inst = [{"date": "2026-09-01", "close": 100}, {"date": "2026-09-02", "close": 101}]
    bench = [{"date": "2026-09-02", "close": 50}]
    aligned_inst, aligned_bench = align_series(inst, bench)
    assert [r["date"] for r in aligned_inst] == ["2026-09-02"]
    assert [r["date"] for r in aligned_bench] == ["2026-09-02"]


def test_period_return_known_value():
    prices = [{"close": 250.0}, {"close": 266.2}]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_base_100_single_row():
    result = calculate_base_100([{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}])
    assert result[0]["value"] == 100.0


def test_period_return_empty_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])


def test_average_close():
    prices = [{"close": 100.0}, {"close": 110.0}]
    assert calculate_average_close(prices) == 105.0


def test_average_close_empty_raises():
    with pytest.raises(ValueError):
        calculate_average_close([])
