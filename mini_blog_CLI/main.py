import logging
import blog

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("app.log"), 
        logging.StreamHandler()          
    ]
)

logger = logging.getLogger(__name__)  # __name__ = "main"


def main():
    logger.info("Starting application.")    
    blog.storage.check_and_authorize_usage_of_old_data()
    posts = blog.storage.load_posts()


    function_mapping = {
            "1": blog.create_blog,
            "2": blog.read_all_posts,
            "3": blog.read_one_post,
            "4": blog.delete_one_post,
            "5": blog.search_posts,
            "6": blog.delete_all_posts
        }

    while True:
        logger.debug("Displaying menu to user.")
        print(f"\n{'=' * 20} Mini Blog CLI {'=' * 20}\n")
        print("1. Create post")
        print("2. Read all posts")
        print("3. Read one post")
        print("4. Delete one post")
        print("5. Search posts")
        print("6. Delete all posts")
        print("7. Exit")


        choice = input("\nEnter choice: ").strip()

        logger.debug(f"User selected option: {choice}")

        if choice == "7":
            logger.info("Exiting application.")
            print("Goodbye!")
            exit()
        elif choice in function_mapping:
            function_mapping[choice](posts=posts)
        else:
            logger.warning("Invalid choice entered.")
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
