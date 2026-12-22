import config


def test_levels_has_basic_and_advanced():
    assert "基礎" in config.LEVELS
    assert "進階" in config.LEVELS