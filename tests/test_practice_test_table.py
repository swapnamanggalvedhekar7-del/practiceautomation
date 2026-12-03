from playwright.sync_api import expect


def test_tc_01_validate_filter_java(browser_page,table_page):
    table_page.launch_url()
    assert "https://practicetestautomation.com/practice-test-table/" in browser_page.url
    try:
        #languages = table_page.get_languages()

        courses = table_page.get_Java_courses()
        assert any("Selenium" in course for course in courses)

    except Exception:
        raise AssertionError("Language filter not applied")

def test_tc_02_validate_level_filter_beginner_only(browser_page,table_page):
    table_page.launch_url()
    table_page.verify_levels_selected()
    try:
        levels = table_page.get_level_column_for_beginners()
        assert any(level == "Beginner" for level in levels)
    except Exception:
        raise AssertionError("level not found")

# def test_tc_o3_Min_enrollments_more_than_10000(browser_page,table_page):
#     table_page.launch_url()
#     table_page.verify_min_enrollments_dropdwon_present()
#     enrollments = table_page.get_enrollments()
#     for enrollment in enrollments:
#         if enrollment=="10,000+":
#             enrollment.click()