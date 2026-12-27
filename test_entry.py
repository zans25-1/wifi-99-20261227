from main import LINE


def test_line_is_single_and_within_limit():
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 180


if __name__ == "__main__":
    test_line_is_single_and_within_limit()
    print(f"OK: one line, {len(LINE)} chars")
