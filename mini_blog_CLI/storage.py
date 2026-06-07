import json
from pathlib import Path
import logging


logger = logging.getLogger(__name__)

DB_FILE = Path("posts.json")

def load_posts() -> list:
    logger.info("Loading post")
    if not DB_FILE.exists():
        logger.warning("DB_FILE does not exist")
        logger.info("Returning empty list as posts")
        return []
    with open(DB_FILE, "r") as f:
        posts = json.load(f)
        logger.info("Successfully loaded all posts")
    return posts

def save_posts(posts: list) -> None:
    logger.info("Saving posts")
    with open(DB_FILE, "w") as f:
        json.dump(posts, f, indent=2)
    logger.info("Successfully saved posts")

def check_and_authorize_usage_of_old_data() -> None:
    if DB_FILE.exists():
        logger.warning("Existing data found in posts.json")
        while True:
            user_input = input("Existing data found. Do you want to load it? (y/n): ").strip().lower()
            if user_input == "y":
                logger.info("User chose to load existing data.")
                return
            elif user_input == "n":
                logger.info("User chose not to load existing data. Deleting old data.")
                DB_FILE.unlink()  # delete the file
                return
            else:
                logger.warning("Invalid input received when asking about existing data.")
                print("Invalid input. Please enter 'y' or 'n'.")