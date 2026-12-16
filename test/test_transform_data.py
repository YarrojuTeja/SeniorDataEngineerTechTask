# Put your unit tests here
import pytest

from etl_pipeline.transform_data import (
    transform_users,
    transform_posts
)


@pytest.fixture
def sample_users():
    return [
        {
            "id": 1,
            "name": "Test User",
            "username": "testuser",
            "email": "test@example.com",
            "address": {
                "street": "Test Street",
                "city": "Hyderabad"
            },
            "phone": "123456789",
            "website": "example.com",
            "company": {
                "name": "Test Company"
            }
        }
    ]


@pytest.fixture
def sample_posts():
    return [
        {
            "userId": 1,
            "id": 1,
            "title": "Short Post",
            "body": "This is a short post."
        }
    ]


def test_transform_users(sample_users):
    users = transform_users(sample_users)

    assert len(users) == 1
    assert users[0]["user_id"] == 1
    assert users[0]["name"] == "Test User"

    # Nested JSON should remain intact.
    assert users[0]["address"]["city"] == "Hyderabad"
    assert users[0]["company"]["name"] == "Test Company"


def test_transform_posts_success(sample_posts, sample_users):
    posts = transform_posts(sample_posts, sample_users)

    assert len(posts) == 1
    assert posts[0]["post_id"] == 1
    assert posts[0]["user_id"] == 1
    assert posts[0]["user_name"] == "Test User"
    assert posts[0]["username"] == "testuser"
    assert posts[0]["email"] == "test@example.com"


def test_concise_post_status(sample_users):
    posts = [
        {
            "userId": 1,
            "id": 1,
            "title": "Test",
            "body": "A" * 150
        }
    ]

    result = transform_posts(posts, sample_users)

    assert result[0]["status"] == "concise"
    assert result[0]["body_length"] == 150


def test_lengthy_post_status(sample_users):
    posts = [
        {
            "userId": 1,
            "id": 2,
            "title": "Test",
            "body": "A" * 151
        }
    ]

    result = transform_posts(posts, sample_users)

    assert result[0]["status"] == "lengthy"
    assert result[0]["body_length"] == 151


def test_post_length_includes_title_and_space(
    sample_users
):
    posts = [
        {
            "userId": 1,
            "id": 3,
            "title": "Hello",
            "body": "World"
        }
    ]

    result = transform_posts(posts, sample_users)

    assert result[0]["post_length"] == 11


def test_missing_user_reference(sample_posts):
    invalid_users = []

    with pytest.raises(ValueError, match="No matching user"):
        transform_posts(sample_posts, invalid_users)


def test_duplicate_post_ids(sample_users):
    duplicate_posts = [
        {
            "userId": 1,
            "id": 1,
            "title": "Post 1",
            "body": "Body 1"
        },
        {
            "userId": 1,
            "id": 1,
            "title": "Post 2",
            "body": "Body 2"
        }
    ]

    with pytest.raises(ValueError, match="Duplicate post ID"):
        transform_posts(duplicate_posts, sample_users)


def test_duplicate_user_ids(sample_users):
    duplicate_users = sample_users + [sample_users[0]]

    with pytest.raises(ValueError, match="Duplicate user ID"):
        transform_posts([], duplicate_users)


def test_invalid_post_body_type(sample_users):
    posts = [
        {
            "userId": 1,
            "id": 1,
            "title": "Test",
            "body": 123
        }
    ]

    with pytest.raises(ValueError, match="must be strings"):
        transform_posts(posts, sample_users)


def test_empty_posts_and_users():
    assert transform_users([]) == []
    assert transform_posts([], []) == []
