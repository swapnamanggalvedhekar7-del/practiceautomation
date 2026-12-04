from threading import active_count

from playwright.sync_api import expect

from conftest import table_page


def test_tc_01_validate_filter_java(browser_page,table_page):
    table_page.launch_url()
    assert "https://practicetestautomation.com/practice-test-table/" in browser_page.url
    try:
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

def test_tc_o3_Min_enrollments_more_than_10000(browser_page,table_page):
    table_page.launch_url()
    table_page.verify_min_enrollments_dropdwon_present()
    table_page.verify_10000_from_min_enrollment()
    enrollments = table_page.get_enrollments()
    assert len(enrollments) > 0, "No records found after filter"
    for enrollment in enrollments:
        assert int(enrollment.replace(",",""))>10000,f"Enrollment {enrollment} is less than 10000"

def test_tc_04_Combined_filters_Python_Beginner_morethan10000(browser_page,table_page):
    table_page.launch_url()
    table_page.get_python_courses()
    table_page.verify_min_enrollments_dropdwon_present()
    table_page.verify_10000_from_min_enrollment()
    table_page.verify_uncheck_level_Intermediate()
    table_page.verify_uncheck_level_Advanced()
    python_beginner_enrollments = table_page.get_enrollments()

    assert len(python_beginner_enrollments) > 0, "No records found after filter"
    for enrollment in python_beginner_enrollments:
        assert int(enrollment.replace(",", "")) > 10000, f"Enrollment {enrollment} is less than 10000"

def test_tc_05_No_results_state(browser_page,table_page):
    table_page.launch_url()
    table_page.get_python_courses()
    table_page.verify_min_enrollments_dropdwon_present()
    table_page.verify_10000_from_min_enrollment()
    table_page.verify_uncheck_level_Beginner()
    table_page.verify_uncheck_level_Advanced()
    python_intermediate_enrollments = table_page.get_enrollments()
    assert len(python_intermediate_enrollments) > 0, "No records found after filter"
    table_page.verify_no_matching_records_message()

def test_tc_06_Reset_button_visibility_and_behavior(browser_page,table_page):
    table_page.launch_url()
    table_page.verify_uncheck_check_language_java()
    table_page.verify_reset_button_present()
    table_page.verify_reset_button_clickable()
    table_page.verify_uncheck_check_language_java()
    table_page.verify_levels_selected()
    table_page.verify_default_min_enrollments_is_any()
    expected_count = 6
    active_count = table_page.verify_bydefault_row_count()
    assert active_count == expected_count, f"Expected {expected_count} rows, but got {active_count}"

def test_tc_07_SortbyEnrollments_ascending_numeric(browser_page,table_page):
    table_page.launch_url()
    table_page.verify_sort_by_enrollments()
    enrollments = table_page.get_enrollments()
    assert int(enrollments[0]) < int(enrollments[-1]), f"Enrollment {enrollments[0]} is less than enrollments[-1]"


def test_tc_08_SortbyCourseName_alphabetical(table_page):
    table_page.launch_url()
    actual_courses = table_page.get_any_courses()
    expected_courses = sorted(actual_courses)
    assert expected_courses == actual_courses,(
        f"Courses are not sorted A-Z.\n"
        f"Actual: {actual_courses}\n"
        f"Expected: {expected_courses}"
    )