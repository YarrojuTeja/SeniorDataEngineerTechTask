import json
import logging

from sqlalchemy import create_engine, text

from etl_pipeline.config import get_database_url


logger = logging.getLogger(__name__)


# Insert or update user records.
USER_UPSERT_QUERY = text("""
    INSERT INTO public.teja_users (
        user_id,
        name,
        username,
        email,
        address,
        phone,
        website,
        company
    )
    VALUES (
        :user_id,
        :name,
        :username,
        :email,
        CAST(:address AS JSONB),
        :phone,
        :website,
        CAST(:company AS JSONB)
    )
    ON CONFLICT (user_id)
    DO UPDATE SET
        name = EXCLUDED.name,
        username = EXCLUDED.username,
        email = EXCLUDED.email,
        address = EXCLUDED.address,
        phone = EXCLUDED.phone,
        website = EXCLUDED.website,
        company = EXCLUDED.company
""")


# Insert or update enriched post records.
POST_UPSERT_QUERY = text("""
    INSERT INTO public.teja_posts (
        post_id,
        user_id,
        title,
        body,
        body_length,
        post_length,
        status,
        user_name,
        username,
        email
    )
    VALUES (
        :post_id,
        :user_id,
        :title,
        :body,
        :body_length,
        :post_length,
        :status,
        :user_name,
        :username,
        :email
    )
    ON CONFLICT (post_id)
    DO UPDATE SET
        user_id = EXCLUDED.user_id,
        title = EXCLUDED.title,
        body = EXCLUDED.body,
        body_length = EXCLUDED.body_length,
        post_length = EXCLUDED.post_length,
        status = EXCLUDED.status,
        user_name = EXCLUDED.user_name,
        username = EXCLUDED.username,
        email = EXCLUDED.email
""")


def load_data(users, posts, engine=None):

    if not isinstance(users, list) or not isinstance(posts, list):
        raise ValueError("Users and posts must be lists")

    if not users and not posts:
        raise ValueError("No data available for loading")

    created_engine = engine is None

    if created_engine:
        engine = create_engine(
            get_database_url(),
            pool_pre_ping=True
        )

    try:
        logger.info("Starting database loading")

        # Convert nested dictionaries into JSON strings.
        user_records = [
            {
                **user,
                "address": json.dumps(user["address"]),
                "company": json.dumps(user["company"])
            }
            for user in users
        ]

        # Transaction automatically commits on success
        # and rolls back on failure.
        with engine.begin() as connection:

            # Step 1: Load users
            if user_records:
                connection.execute(
                    USER_UPSERT_QUERY,
                    user_records
                )

                logger.info(
                    "Processed %d user records",
                    len(user_records)
                )

            # Step 2: Load enriched posts
            if posts:
                connection.execute(
                    POST_UPSERT_QUERY,
                    posts
                )

                logger.info(
                    "Processed %d post records",
                    len(posts)
                )

        logger.info("Database loading completed successfully")

        return {
            "users_processed": len(user_records),
            "posts_processed": len(posts)
        }

    except Exception:
        logger.exception("Database loading failed")
        raise

    finally:
        # Do not dispose an engine supplied by the caller.
        if created_engine:
            engine.dispose()
