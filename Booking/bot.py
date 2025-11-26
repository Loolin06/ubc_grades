import Booking.constants as constants
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import selenium.common.exceptions as exceptions
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select


class Bot(webdriver.Chrome):
    def __init__(self):
        chrome_options = Options()
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        super().__init__(chrome_options)

    def load_page(self):
        self.set_page_load_timeout(10)
        try:
            self.get(constants.BASE_URL)
        except exceptions.TimeoutException:
            self.execute_script("window.close();")

    def select_session(self, term_code: str):
        drop_element = self.find_element(By.ID, "sessionSelect")
        select = Select(drop_element)

        select.select_by_visible_text(term_code)

    # check if course exist
    def if_course_exists(self, course_code: str) -> bool:
        textbox = self.find_element(By.ID, "searchInput")
        textbox.clear()
        textbox.send_keys(course_code)
        if int(self.find_element(By.ID, "totalCourses").get_attribute("innerHTML")) == 0:
            return False
        return True

    # retrieves information about each course that is satisfied by the keyword
    def get_courses(self) -> list:
        course_list = []
        option = self.find_element(By.ID, "itemsPerPage")
        self.execute_script("arguments[0].scrollIntoView(true);", option)
        drop_down = Select(option)
        drop_down.select_by_visible_text("Show all")
        table = self.find_element(By.ID, "courseTable")
        courses = table.find_element(By.TAG_NAME, "tbody").find_elements(By.TAG_NAME, "tr")

        for course in courses:
            course_info = []

            texts = course.find_elements(By.TAG_NAME, "td")
            texts[0].click()

            WebDriverWait(self, 10).until(
                EC.visibility_of_element_located((By.ID, "courseCode"))
            )

            course_info.append(self.find_element(By.ID, "courseCode").get_attribute("innerText"))
            course_info.append(self.find_element(By.ID, "courseName").get_attribute("innerText"))

            self.find_element(By.ID, "courseDetailsToggle").click()

            WebDriverWait(self, 10).until(
                EC.visibility_of_element_located(
                    (By.CLASS_NAME, "stats-grid"))
            )
            stats_grid = self.find_element(By.CLASS_NAME, "stats-grid")
            stats = stats_grid.find_elements(By.CLASS_NAME, "stats-box")

            for stat in stats:
                course_info.append(stat.find_element(By.TAG_NAME, "p").get_attribute("innerHTML"))

            WebDriverWait(self, 10).until(
                EC.visibility_of_element_located(
                    (By.ID, "prerequisites"))
            )

            course_info.append(self.find_element(By.ID, "prerequisites").find_element(By.TAG_NAME, "p").get_attribute("innerText"))
            course_info.append(self.find_element(By.ID, "corequisites").find_element(By.TAG_NAME, "p").get_attribute("innerText"))

            course_list.append(course_info)
            self.back()

        return course_list












