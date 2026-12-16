import logging

from etl_pipeline.api_client import JSONPlaceholderClient
from etl_pipeline.transform_data import transform_users, transform_posts
from etl_pipeline.load_to_database import load_data


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    try:
        # Extract phase
        logger.info("ETL Job Started")

        client = JSONPlaceholderClient()

        raw_posts = client.fetch_posts()
        raw_users = client.fetch_users()

        logger.info(
            "Extraction completed: %d posts, %d users",
            len(raw_posts),
            len(raw_users)
        )

        # Transform phase
        users = transform_users(raw_users)
        posts = transform_posts(raw_posts, raw_users)

        logger.info(
            "Transformation completed: %d users, %d posts",
            len(users),
            len(posts)
        )

        # Load phase
        result = load_data(users, posts)

        logger.info("Database loading completed")
        logger.info("Users processed: %d", result["users_processed"])
        logger.info("Posts processed: %d", result["posts_processed"])

        logger.info("ETL Job Finished")

    except Exception:
        logger.exception("ETL pipeline failed")
        raise


if __name__ == "__main__":
    main()
