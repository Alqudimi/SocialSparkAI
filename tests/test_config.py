from backend.app.config import Settings


def test_cors_origins_are_normalized_and_explicit() -> None:
    settings = Settings(
        database_url="sqlite:///test.db",
        secret_key="test-secret",
        cors_origins=" https://app.example.com/, http://localhost:5173 ",
    )

    assert settings.get_cors_origins() == [
        "https://app.example.com",
        "http://localhost:5173",
    ]


def test_cors_origins_drop_empty_values_and_wildcard() -> None:
    settings = Settings(
        database_url="sqlite:///test.db",
        secret_key="test-secret",
        cors_origins="*, ,http://localhost:5173,",
    )

    assert settings.get_cors_origins() == ["http://localhost:5173"]


def test_cors_origins_default_to_local_frontend_hosts() -> None:
    settings = Settings(
        database_url="sqlite:///test.db",
        secret_key="test-secret",
    )

    assert settings.get_cors_origins() == [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
