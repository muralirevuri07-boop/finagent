from agents.financial_agent import previous_close
from agents.report_agent import verdict
from agents.signal_scorer import compute_signal_score

PRICE = {"current_price": "$260", "52w_high": "$280", "52w_low": "$170", "change_percent": "-4%"}
BULL = {"sentiment": "Bullish", "score": 0.85}
DAY = 86400


def test_previous_close_is_yesterday_not_start_of_range():
    ts = [1 * DAY, 2 * DAY, 3 * DAY]
    assert previous_close(ts, [100, 110, 121], 3 * DAY + 60) == 110


def test_previous_close_skips_weekend_and_gaps():
    assert previous_close([1 * DAY, 2 * DAY], [100, None], 5 * DAY) == 100
    assert previous_close([], [], 5 * DAY) is None


def test_no_verdict_without_valuation():
    result = compute_signal_score(BULL, {"available": False}, {**PRICE, "pe_ratio": "N/A"})
    assert result["score"] is None
    assert verdict(result["label"]) == "INSUFFICIENT DATA"


def test_no_verdict_without_price():
    result = compute_signal_score(BULL, {"available": True, "upside_base": "+40%"}, {})
    assert result["label"] == "INSUFFICIENT DATA"


def test_day_change_counts():
    data = {**PRICE, "pe_ratio": 22}
    down = compute_signal_score(BULL, {}, data)["score"]
    up = compute_signal_score(BULL, {}, {**data, "change_percent": "3%"})["score"]
    assert up > down


def test_strong_labels_map_to_plain_verdicts():
    assert verdict("STRONG BUY") == "BUY"
    assert verdict("STRONG SELL") == "SELL"
