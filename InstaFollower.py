import os

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class InstaFollower:
    def __init__(self):
        self.chrome_options = Options()
        self.chrome_options.add_experimental_option("detach", True)
        self.user_data_dir = os.path.join(os.getcwd(), "chromeProfile")
        self.chrome_options.add_argument(f"--user-data-dir={self.user_data_dir}")
        self.driver = webdriver.Chrome(options=self.chrome_options)
        self.wait = WebDriverWait(self.driver, 20)
        self.login_completed = False

    def login(self, url, username, password):
        self.driver.get(url)
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='email']"))).send_keys(username)
            pass_input = self.driver.find_element(By.XPATH, "//input[@name='pass']")
            pass_input.send_keys(password)
            pass_input.send_keys(Keys.RETURN)
            captcha_finished = input("Done with the CAPTCHA process? enter 'yes' if the process is complete: ").lower()
            if captcha_finished == "yes":
                print("Instagram Login Completed!")
                self.login_completed = True
        except TimeoutException:
            print("Error: something went wrong with the login process!")




    def find_follower(self):
        pass

    def follow(self):
        pass