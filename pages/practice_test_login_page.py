from playwright.sync_api import expect

from utils.config import Config

config = Config()
class Loginpage:
    def __init__(self,browser_page):
        self.page = browser_page
        self.username = browser_page.get_by_label("Username")
        self.password = browser_page.get_by_label("Password")
        self.submit_button = browser_page.get_by_role("button",name="Submit")
        self.error_message = browser_page.locator("#error")
        self.logged_in = browser_page.locator("h1").filter(has_text="Logged In Successfully")
        self.logout_button =browser_page.get_by_role("link", name="Log out")

    def launch_loginurl(self):
        self.page.goto(config.baseurllogin)

    def get_current_url(self):
        return self.page.url

    def verify_username_present(self):
        expect(self.username).to_be_visible()

    def verify_username_editable(self):
        expect(self.username).to_be_editable()

    def verify_password_present(self):
        expect(self.password).to_be_visible()

    def verify_password_editable(self):
        expect(self.password).to_be_editable()

    def verify_submit_button_enabled(self):
        expect(self.submit_button).to_be_enabled()

    def verify_submit_button(self):
        self.submit_button.click()

    def get_error_message(self):
        return self.error_message.inner_text()

    def verify_enter_username(self, username):
        self.username.fill(username)

    def verify_enter_password(self, password):
        self.password.fill(password)

    def verify_log_out(self):
        expect(self.logout_button).to_be_visible()


