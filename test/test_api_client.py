# Put your unit tests here

import pytest
import requests

from unittest.mock import Mock

from etl_pipeline.api_client import (
    JSONPlaceholderClient,
    APIClientError
)


@pytest.fixture
def mock_session():
    # Create a mock HTTP session.
    return Mock()


@pytest.fixture
def api_client(mock_session):
    # Create API client using the mock session.
    return JSONPlaceholderClient(
        timeout=30,
        session=mock_session
    )


def test_fetch_posts_success(api_client, mock_session):
    # Verify successful extraction of posts.

    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "userId": 1,
            "id": 1,
            "title": "Test post",
            "body": "Sample post body"
        }
    ]

    mock_session.get.return_value = mock_response

    posts = api_client.fetch_posts()

    assert len(posts) == 1
    assert posts[0]["id"] == 1
    assert posts[0]["userId"] == 1

    mock_session.get.assert_called_once()


def test_fetch_users_success(api_client, mock_session):
    # Verify successful extraction of users.

    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "id": 1,
            "name": "Test User",
            "username": "testuser",
            "email": "test@example.com",
            "address": {"city": "Hyderabad"},
            "phone": "123456789",
            "website": "example.com",
            "company": {"name": "Test Company"}
        }
    ]

    mock_session.get.return_value = mock_response

    users = api_client.fetch_users()

    assert len(users) == 1
    assert users[0]["id"] == 1
    assert users[0]["name"] == "Test User"


def test_api_http_error(api_client, mock_session):
    # Verify handling of HTTP errors.

    mock_response = Mock()

    mock_response.raise_for_status.side_effect = (
        requests.HTTPError("500 Server Error")
    )

    mock_session.get.return_value = mock_response

    with pytest.raises(APIClientError):
        api_client.fetch_posts()


def test_invalid_json_response(api_client, mock_session):
    # Verify handling of invalid JSON.

    mock_response = Mock()

    mock_response.json.side_effect = ValueError(
        "Invalid JSON"
    )

    mock_session.get.return_value = mock_response

    with pytest.raises(APIClientError):
        api_client.fetch_posts()


def test_invalid_response_structure(api_client, mock_session):
    # Verify that API response must be a list.

    mock_response = Mock()

    mock_response.json.return_value = {
        "message": "Invalid response"
    }

    mock_session.get.return_value = mock_response

    with pytest.raises(APIClientError):
        api_client.fetch_posts()


def test_missing_required_fields(api_client, mock_session):
    # Verify validation of mandatory post fields.

    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "userId": 1,
            "id": 1,
            "title": "Test post"
            # Body field is missing
        }
    ]

    mock_session.get.return_value = mock_response

    with pytest.raises(APIClientError):
        api_client.fetch_posts()


def test_invalid_record_type(api_client, mock_session):
    # Verify handling of non-dictionary records.

    mock_response = Mock()
    mock_response.json.return_value = ["invalid record"]

    mock_session.get.return_value = mock_response

    with pytest.raises(APIClientError):
        api_client.fetch_posts()
