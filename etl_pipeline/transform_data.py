
# ************************************ USERS Transformations **********************************

def transform_users(users):

    if not isinstance(users, list):
        raise ValueError("Users input must be a list")

    transformed_users = []
    seen_user_ids = set()

    required_fields = [
        "id",
        "name",
        "username",
        "email",
        "address",
        "phone",
        "website",
        "company"
    ]

    for user in users:

        if not isinstance(user, dict):
            raise ValueError("Each user record must be a dictionary")

        missing_fields = [
            field for field in required_fields
            if field not in user
        ]

        if missing_fields:
            raise ValueError(
                f"User record is missing fields: {missing_fields}"
            )

        user_id = user["id"]

        if not isinstance(user_id, int) or isinstance(user_id, bool):
            raise ValueError("User ID must be an integer")

        if user_id in seen_user_ids:
            raise ValueError(f"Duplicate user ID found: {user_id}")

        seen_user_ids.add(user_id)

        if not isinstance(user["address"], dict):
            raise ValueError(
                f"Address must be a dictionary for user {user_id}"
            )

        if not isinstance(user["company"], dict):
            raise ValueError(
                f"Company must be a dictionary for user {user_id}"
            )

        transformed_user = {
            "user_id": user_id,
            "name": user["name"],
            "username": user["username"],
            "email": user["email"],
            "address": user["address"],
            "phone": user["phone"],
            "website": user["website"],
            "company": user["company"]
        }

        transformed_users.append(transformed_user)

    return transformed_users

# **************************** POST Transformations ***************************************

def transform_posts(posts, users):

    if not isinstance(posts, list):
        raise ValueError("Posts input must be a list")

    if not isinstance(users, list):
        raise ValueError("Users input must be a list")

    # Create a lookup dictionary using user ID.
    # This avoids repeatedly searching the users list.
    user_lookup = {}

    for user in users:

        if not isinstance(user, dict):
            raise ValueError("Each user record must be a dictionary")

        if "id" not in user:
            raise ValueError("User record is missing ID")

        user_id = user["id"]

        if not isinstance(user_id, int) or isinstance(user_id, bool):
            raise ValueError("User ID must be an integer")

        if user_id in user_lookup:
            raise ValueError(f"Duplicate user ID found: {user_id}")

        required_user_fields = [
            "name",
            "username",
            "email"
        ]

        missing_fields = [
            field for field in required_user_fields
            if field not in user
        ]

        if missing_fields:
            raise ValueError(
                f"User {user_id} is missing fields: {missing_fields}"
            )

        user_lookup[user_id] = user

    transformed_posts = []
    seen_post_ids = set()

    required_post_fields = [
        "userId",
        "id",
        "title",
        "body"
    ]

    for post in posts:

        if not isinstance(post, dict):
            raise ValueError("Each post record must be a dictionary")

        missing_fields = [
            field for field in required_post_fields
            if field not in post
        ]

        if missing_fields:
            raise ValueError(
                f"Post record is missing fields: {missing_fields}"
            )

        post_id = post["id"]
        user_id = post["userId"]
        title = post["title"]
        body = post["body"]

        if not isinstance(post_id, int) or isinstance(post_id, bool):
            raise ValueError("Post ID must be an integer")

        if post_id in seen_post_ids:
            raise ValueError(f"Duplicate post ID found: {post_id}")

        seen_post_ids.add(post_id)

        if not isinstance(user_id, int) or isinstance(user_id, bool):
            raise ValueError("Post userId must be an integer")

        if not isinstance(title, str) or not isinstance(body, str):
            raise ValueError(
                f"Post title and body must be strings: post {post_id}"
            )

        # Find the corresponding user.
        user = user_lookup.get(user_id)

        if user is None:
            raise ValueError(
                f"No matching user found for post ID {post_id}, "
                f"user ID {user_id}"
            )

        # Calculate post lengths.
        body_length = len(body)
        post_length = len(title) + 1 + body_length

        # Assign status based on body length.
        status = (
            "lengthy" if body_length > 150
            else "concise"
        )

        enriched_post = {
            "post_id": post_id,
            "user_id": user_id,
            "title": title,
            "body": body,
            "body_length": body_length,
            "post_length": post_length,
            "status": status,
            "user_name": user["name"],
            "username": user["username"],
            "email": user["email"]
        }

        transformed_posts.append(enriched_post)

    return transformed_posts
