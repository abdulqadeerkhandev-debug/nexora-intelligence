"""Tests that Nexora settings are controlled by environment variables."""

from config import Settings


def test_settings_read_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("NEXORA_ENVIRONMENT", "test")
    monkeypatch.setenv("NEXORA_DEBUG", "true")

    settings = Settings(_env_file=None)

    assert settings.environment == "test"
    assert settings.debug is True
