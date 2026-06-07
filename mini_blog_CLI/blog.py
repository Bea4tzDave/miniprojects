import logging
from datetime import datetime  
import storage

logger = logging.getLogger(__name__) 




def format_input(user_input: str) -> str:
    formatted_input = user_input.strip()
    return formatted_input


def check_matches(matches: list) -> bool:
    if not matches:
        logger.warning("No post found with that title and author.")
        return False
    return True


def validate_user_input(input_value: str) -> str:
    while True:
        validated_input: str = format_input(input(f"Enter blog {input_value}: "))
        if validated_input:
            break
        else:
            logger.warning(f"No {input_value} found")
    return validated_input


def generate_id(posts: list) -> int:
    if not posts:
        return 1
    return max(post["id"] for post in posts) + 1

    
def find_posts_by_title_and_author(posts: list, title: str, author: str) -> list:
    return [
        post for post in posts
        if post["title"].lower() == title.lower()
        and post["author"].lower() == author.lower()
    ]


def display_numbered_menu(posts: list) -> None:
    print("\nMultiple posts found. Which one do you want to read?\n")
    for i, post in enumerate(posts, 1):  # starts at 1 for human-friendly numbering
        print(f"  {i}. [{post['id']}] '{post['title']}' by {post['author']}")


def prompt_user_choice(max_count: int) -> int:
    while True:
        try:
            choice = int(input(f"\nEnter a number (1 - {max_count}): "))
            if not 1 <= choice <= max_count:
                print(f"Please enter a number between 1 and {max_count}.")
            else:
                return choice
        except ValueError:
            print("That's not a valid number. Try again.")


def display_post(post: dict) -> None:
    print(f"\n{'=' * 40}")
    print(f"ID     : {post['id']}")
    print(f"Title  : {post['title']}")
    print(f"Author : {post['author']}")
    print(f"\n{post['content']}\n")
    print(f"{'=' * 40}\n")


def create_blog(posts: list) -> None:
    logger.debug("Asking user for blog contents.")
    title = validate_user_input("title")
    content = validate_user_input("content")
    author = validate_user_input("author")
    blog = {
        "id" : generate_id(posts=posts), 
        "title": title,
        "content": content, 
        "author": author, 
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    logger.info(f"✓ Blog created successfully. (ID: {blog['id']})")
    posts.append(blog)
    storage.save_posts(posts=posts)


def read_one_post(posts: list) -> None:
    keyword = validate_user_input("keyword").lower()
    matches = [
        post for post in posts
        if keyword in post["title"].lower()
        or keyword in post["content"].lower()
    ]

    if not check_matches(matches):
        logger.info("No posts found matching the keyword.")
        return

    if len(matches) == 1:
        # No ambiguity — go straight to reading
        display_post(matches[0])
        return

    # Multiple matches — let user pick
    display_numbered_menu(matches)
    choice = prompt_user_choice(len(matches))
    display_post(matches[choice - 1])


def read_all_posts(posts: list):
    if not posts:
        print("No posts yet.")
        return
    for post in posts:
        display_post(post)


def delete_all_posts(posts: list):
    logger.info("Attempting to delete all posts.")
    choice = input("Are you sure you want to delete all posts? (y/n): ").strip().lower()
    if choice != 'y':
        logger.info("Deletion cancelled.")
        return
    posts.clear() 
    storage.save_posts(posts=posts)
    logger.info("✓ All posts deleted successfully.")


def delete_one_post(posts: list):
    title  = input("Enter post title : ").strip()
    author = input("Enter author name: ").strip()

    matches = find_posts_by_title_and_author(posts, title, author)

    if not check_matches(matches):
        return

    if len(matches) == 1:
        post_to_delete = matches[0]
        posts.remove(post_to_delete)
        storage.save_posts(posts=posts)
        logger.info(f"✓ Post '{post_to_delete['title']}' by {post_to_delete['author']} deleted successfully.")
        return

    display_numbered_menu(matches)
    choice = prompt_user_choice(len(matches))
    post_to_delete = matches[choice - 1]
    posts.remove(post_to_delete)
    storage.save_posts(posts=posts)
    logger.info(f"✓ Post '{post_to_delete['title']}' by {post_to_delete['author']} deleted successfully.")


def search_posts(posts: list):
    logger.debug("Prompting user for search keyword.")
    keyword = validate_user_input("keyword").lower()
    matches = [
        post for post in posts
        if keyword in post["title"].lower()
        or keyword in post["content"].lower()
    ]
    if not matches:
        print("No posts found.")
        logger.info("No posts found matching the search keyword.")
        return
    for post in matches:
        display_post(post)



