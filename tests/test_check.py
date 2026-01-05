from src.check import allowed


def test_at_cap_is_allowed():
    assert allowed(10)


def test_over_cap_is_refused():
    assert not allowed(25)
