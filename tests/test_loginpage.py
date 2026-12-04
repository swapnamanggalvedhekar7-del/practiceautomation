import pytest

from utils import jsonreader

valid_data = jsonreader.readjson("crdentials.json")
invalid_data = jsonreader.readjson("invalid_credentials.json")

@pytest.mark.parametrize("test_data",valid_data)
def test_valid_login(test_data,login_page):
    login_page.launch_loginurl()
    login_page.verify_username_present()
    login_page.verify_username_editable()
    login_page.verify_password_present()
    login_page.verify_password_editable()
    login_page.verify_enter_username(test_data['Username'])
    login_page.verify_enter_password(test_data['Password'])
    login_page.verify_submit_button()
    expectedurl = "https://practicetestautomation.com/logged-in-successfully/"
    actualurl = login_page.get_current_url()
    assert actualurl == expectedurl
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