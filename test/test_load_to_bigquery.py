# Put your unit tests here
import pytest

from unittest.mock import MagicMock

from etl_pipeline.load_to_database import (
    load_data,
    USER_UPSERT_QUERY,
    POST_UPSERT_QUERY
)


@pytest.fixture
def mock_engine():
    engine = MagicMock()
    connection = MagicMock()

    engine.begin.return_value.__enter__.return_value = connection

    return engine, connection


@pytest.fixture
def sample_users():
    return [
        {
            "user_id": 1,
            "name": "Test User",
            "username": "testuser",
            "email": "test@example.com",
            "address": {"city": "Hyderabad"},
            "phone": "123456789",
            "website": "example.com",
            "company": {"name": "Test Company"}
        }
    ]


@pytest.fixture
def sample_posts():
    return [
        {
            "post_id": 1,
            "user_id": 1,
            "title": "Test Post",
            "body": "Sample body",
            "body_length": 11,
            "post_length": 21,
            "status": "concise",
            "user_name": "Test User",
            "username": "testuser",
            "email": "test@example.com"
        }
    ]


def test_successful_database_load(
    mock_engine,
    sample_users,
    sample_posts
):
    engine, connection = mock_engine

    result = load_data(
        sample_users,
        sample_posts,
        engine=engine
    )

    assert result["users_processed"] == 1
    assert result["posts_processed"] == 1

    assert connection.execute.call_count == 2


def test_users_loaded_before_posts(
    mock_engine,
    sample_users,
    sample_posts
):
    engine, connection = mock_engine

    load_data(sample_users, sample_posts, engine=engine)

    calls = connection.execute.call_args_list

    assert calls[0].args[0] == USER_UPSERT_QUERY
    assert calls[1].args[0] == POST_UPSERT_QUERY


def test_nested_json_serialization(
    mock_engine,
    sample_users
):
    engine, connection = mock_engine

    load_data(sample_users, [], engine=engine)

    user_records = connection.execute.call_args.args[1]

    assert user_records[0]["address"] == '{"city": "Hyderabad"}'
    assert user_records[0]["company"] == '{"name": "Test Company"}'


def test_empty_data_raises_error(mock_engine):
    engine, connection = mock_engine

    with pytest.raises(ValueError, match="No data"):
        load_data([], [], engine=engine)

    engine.begin.assert_not_called()


def test_database_failure_propagates(
    mock_engine,
    sample_users,
    sample_posts
):
    engine, connection = mock_engine

    connection.execute.side_effect = RuntimeError(
        "Database connection failed"
    )

    with pytest.raises(RuntimeError, match="Database connection failed"):
        load_data(sample_users, sample_posts, engine=engine)

    # Verify the transaction context received the exception.
    exit_args = engine.begin.return_value.__exit__.call_args

    assert exit_args.args[0] is RuntimeError
