import pytest

from utils import jsonreader
from utils.config import Config

#valid_data = jsonreader.readjson("crdentials.json")
invalid_data = jsonreader.readjson("invalid_credentials.json")
config = Config()
@pytest.mark.parametrize("username, password",[(config.PTA_USERNAME,config.PTA_PASSWORD)])
def test_valid_login(username, password,login_page):
    login_page.launch_loginurl()
    login_page.verify_username_present()
    login_page.verify_username_editable()
    login_page.verify_password_present()
    login_page.verify_password_editable()
    login_page.verify_enter_username(username)
    login_page.verify_enter_password(password)
    login_page.verify_submit_button()
    expected_url = "https://practicetestautomation.com/logged-in-successfully/"
    actual_url = login_page.get_current_url()
    assert actual_url == expected_url
    login_page.verify_log_out()

@pytest.mark.parametrize("test_data",invalid_data)
def test_invalid_login(test_data,login_page):
    login_page.launch_loginurl()
    login_page.verify_username_present()
    login_page.verify_username_editable()
    login_page.verify_password_present()
    login_page.verify_password_editable()
    login_page.verify_enter_username(test_data['Username'])
    login_page.verify_enter_password(test_data['Password'])
    login_page.verify_submit_button()
    assert login_page.get_error_message() == test_data['ErrorMessage']