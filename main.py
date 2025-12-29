import os
from dotenv import load_dotenv
from login import WordPressAuth

def main():
    # Load environment variables
    load_dotenv()
    
    url = os.getenv("WORDPRESS_URL")
    user = os.getenv("WORDPRESS_USERNAME")
    pwd = os.getenv("WORDPRESS_PASSWORD")

    if not all([url, user, pwd]):
        print("Error: Missing credentials in .env file.")
        return

    # Initialize client
    wp = WordPressAuth(url)

    # Attempt Login
    print(f"Attempting to log in to {url}...")
    auth_result = wp.login(user, pwd)

    if auth_result is True:
        print("✅ Login successful!")
        
        # Demonstrate getting user data
        user_data = wp.get_current_user()
        print(f"Logged in as: {user_data.get('name')} (ID: {user_data.get('id')})")
        print(f"Role/Capabilities: {user_data.get('slug')}")

        # Check status
        if wp.is_authenticated():
            print("Session is active and valid.")

        # # Logout
        # wp.logout()
        # print("Logged out successfully.")
    else:
        print(f"❌ Login failed: {auth_result}")
def logout():
    # Logout
    url = os.getenv("WORDPRESS_URL")
    wp = WordPressAuth(url)
    wp.logout()
    print("Logged out successfully.")

if __name__ == "__main__":
    main()