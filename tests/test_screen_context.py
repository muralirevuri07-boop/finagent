from agents.copilot.synthesiser import _build_user_message


def test_screen_data_reaches_the_prompt():
    message = _build_user_message("Why?", "AAPL", "", "", '{"signal": "INSUFFICIENT DATA"}')
    assert "INSUFFICIENT DATA" in message


def test_empty_screen_is_stated():
    assert "Nothing has been analysed" in _build_user_message("Why?", "AAPL", "", "")
