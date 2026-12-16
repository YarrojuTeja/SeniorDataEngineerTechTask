import requests
from etl_pipeline.config import POSTS_API_URL, USERS_API_URL


class APIClientError(Exception):
    # Custom exception for API extraction failures
    pass


class JSONPlaceholderClient:
    # Client to extract posts and users from JSONPlaceholder API.

    def __init__(self, timeout=30, session=None):
        self.timeout = timeout
        self.session = session or requests.Session()

    def _fetch_data(self, url, entity_name, required_fields):
        # Fetch data from an API endpoint and validate the response.

        try:
            response = self.session.get(
                url,
                timeout=self.timeout
            )

            # Raise an exception for HTTP errors
            response.raise_for_status()

            # Convert JSON response into Python objects
            data = response.json()

        except requests.RequestException as exc:
            raise APIClientError(
                f"Failed to fetch {entity_name}: {exc}"
            ) from exc

        except ValueError as exc:
            raise APIClientError(
                f"Invalid JSON response received for {entity_name}"
            ) from exc

        # Validate the overall response structure
        if not isinstance(data, list):
            raise APIClientError(
                f"Expected a list of records for {entity_name}"
            )

        # Validate individual records
        for index, record in enumerate(data):
            if not isinstance(record, dict):
                raise APIClientError(
                    f"Invalid record at position {index} in {entity_name}"
                )

            missing_fields = [
                field
                for field in required_fields
                if field not in record
            ]

            if missing_fields:
                raise APIClientError(
                    f"Missing fields {missing_fields} "
                    f"in {entity_name} record at position {index}"
                )

        return data

    def fetch_posts(self):
        # Extract all posts from the posts endpoint.

        return self._fetch_data(
            url=POSTS_API_URL,
            entity_name="posts",
            required_fields=["userId", "id", "title", "body"]
        )

    def fetch_users(self):

        # Extract all users from the users endpoint.

        return self._fetch_data(
            url=USERS_API_URL,
            entity_name="users",
            required_fields=[
                "id",
                "name",
                "username",
                "email",
                "address",
                "phone",
                "website",
                "company"
            ]
        )