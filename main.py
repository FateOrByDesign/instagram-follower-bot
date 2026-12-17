from dotenv import load_dotenv
import os

from InstaFollower import InstaFollower

load_dotenv()
SIMILAR_ACCOUNT = os.getenv("SIMILAR_ACCOUNT")
USERNAME = os.getenv("USER_NAME")
PASSWORD = os.getenv("PASSWORD")
URL = os.getenv("BASE_URL")

def main():
    if not SIMILAR_ACCOUNT: raise ValueError("Error: Something went wrong with loading the SIMILAR_ACCOUNT!")
    if not USERNAME: raise ValueError("Error: Something went wrong with loading the USERNAME!")
    if not PASSWORD: raise ValueError("Error: Something went wrong with loading the PASSWORD!")
    if not URL: raise ValueError("Error: Something went wrong with loading the URL!")

    instabot = InstaFollower()
    # with instagram captcha check you can't automate the login process you have to do it manually
    instabot.login(url=URL, username=USERNAME, password=PASSWORD)
    instabot.find_follower()
    instabot.follow()

if __name__ == "__main__":
    main()

