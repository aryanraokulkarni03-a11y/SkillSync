"""Keep tests independent of developer secrets, .env files and database state."""
import os
import secrets

import pytest

# Override dotenv and inherited environment values before importing the app.
os.environ.update(
    MONGODB_URI="",
    DEMO_EMAIL="",
    DEMO_PASSWORD="",
    SECRET_KEY=secrets.token_urlsafe(32),
)


@pytest.fixture(autouse=True)
def reset_demo_state():
    from app.main import connection_service, event_service, graph_service, session_service

    graph_service.build_graph([], [])
    event_service.events.clear()
    session_service.sessions.clear()
    connection_service.requests.clear()
