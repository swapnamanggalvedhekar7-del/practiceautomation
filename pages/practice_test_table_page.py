import time
from logging import exception

from playwright.sync_api import expect

from utils.config import Config
config = Config()

class PracticeTestTablePage:
    def __init__(self, browser_page):
        self.page = browser_page
        self.language_java = browser_page.get_by_label(" Java")
        self.language_python = browser_page.get_by_label(" Python")
        self.language_any = browser_page.get_by_label(" Any")
        self.level_beginner = browser_page.get_by_label(" Beginner")
        self.level_Intermediate = browser_page.get_by_label(" Intermediate")
        self.level_Advanced = browser_page.get_by_label(" Advanced")
        self.Min_enrollments = browser_page.get_by_role("listbox", name="Minimum enrollments")
        self.dropdown_button = browser_page.locator(".dropdown-button")
        self.dropdown_menu_trigger = self.Min_enrollments.locator(".dropdown-menu")
        self.table = browser_page.locator("#courses_table tbody")
        self.rows = self.table.locator("tr")

    def launch_url(self):
        self.page.goto(config.baseurl)

    def verify_uncheck_check_language_java(self):
        if not self.language_java.is_checked():
            self.language_java.check()
            expect(self.language_java).to_be_checked()
        else:
            self.language_java.uncheck()
            expect(self.language_java).to_be_unchecked()

    def verify_uncheck_check_language_python(self):
        if not self.language_python.is_checked():
            self.language_python.check()
        else:
            self.language_python.uncheck()

    def verify_uncheck_check_language_any(self):
        if not self.language_any.is_checked():
            self.language_any.check()
        else:
            self.language_any.uncheck()

    def get_any_courses(self):
        all_rows = self.rows.all()
        all_courses_any = self.page.locator("td").nth(1).all_inner_text().strip()
        return all_courses_any

    def get_Java_courses(self):
        self.verify_uncheck_check_language_java()
        self.validate_table_present()
        all_rows = self.rows.all()
        for row in all_rows:
            all_courses_java = row.locator("td").nth(1).all_inner_texts()
            print(all_courses_java)
        return all_courses_java

    def get_python_courses(self):
        self.verify_uncheck_check_language_python()
        all_rows = self.rows.all()
        all_courses_python = self.page.locator("td").nth(1).all_inner_texts()
        return all_courses_python


    def get_languages(self):
        all_rows = self.rows.all()
        languages = []
        for row in all_rows:
            languages.append(row.locator("td").nth(2).inner_text().strip())
        return languages

    def verify_levels_selected(self):
        expect(self.level_beginner).to_be_checked()
        expect(self.level_Intermediate).to_be_checked()
        expect(self.level_Advanced).to_be_checked()

    def verify_uncheck_level_Beginner(self):
        self.level_beginner.check()

    def verify_uncheck_level_Intermediate(self):
        self.level_Intermediate.check()

    def verify_uncheck_level_Advanced(self):
        self.level_Advanced.check()

    def get_level_column_for_beginners(self):
        self.level_Intermediate.uncheck()
        self.level_Advanced.uncheck()
        self.validate_table_present()
        all_rows = self.rows.all()
        level_beginners = []
        for row in all_rows:
            level_beginners.append(row.locator("td").nth(3).inner_text().strip())
        return level_beginners

    def get_level_column_for_Intermediate(self):
        all_rows = self.rows.all()
        self.level_beginner.uncheck()
        self.level_Advanced.uncheck()
        level_Intermediate = []
        for row in all_rows:
            level_Intermediate.append(row.locator("td").nth(3).inner_text().strip())
        return level_Intermediate

    def get_level_column_for_Advanced(self):
        all_rows = self.rows.all()
        self.level_beginner.uncheck()
        self.level_Intermediate.uncheck()
        level_Advanced = []
        for row in all_rows:
            level_Advanced.append(row.locator("td").nth(3).inner_text().strip())
        return level_Advanced

    def verify_min_enrollments_dropdwon_present(self):
        expect(self.Min_enrollments).to_be_visible()

    def get_enrollments(self):
        self.dropdown_button.click()
        expect( self.Min_enrollments).to_be_visible()
        enrollments = self.Min_enrollments.locator("li").all_inner_texts()
        return enrollments


    def verify_dropdown_button_dropdwon_selectables(self):
        options = self.get_enrollments()
        for option in options:
            self.dropdown_button.click()
            self.Min_enrollments.get_by_text(option, exact=True).click()
            expect(self.dropdown_button).to_have_text(option)

    def validate_table_present(self):
        expect(self.table).to_be_visible()

    def verify_table_is_empty(self):
        expect(self.table).to_be_empty()

    def verify_incorrect_courses_are_visible(self):
        courses = self.get_any_courses()
        try:
            for course in courses:
                return course
        except:
            raise f"course not found"



