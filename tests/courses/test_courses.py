import allure
import pytest
from allure_commons.types import Severity

from pages.courses.courses_list_page import CoursesListPage
from pages.courses.create_course_page import CreateCoursePage
from tools.allure.epics import AllureEpic
from tools.allure.features import AllureFeature
from tools.allure.stories import AllureStory
from tools.allure.tags import AllureTag

COURSES_URL = (
    "https://nikita-filonov.github.io/"
    "qa-automation-engineer-ui-course/#/courses"
)
CREATE_COURSE_URL = (
    "https://nikita-filonov.github.io/"
    "qa-automation-engineer-ui-course/#/courses/create"
)


@pytest.mark.courses
@pytest.mark.regression
@allure.tag(AllureTag.REGRESSION, AllureTag.COURSES)
@allure.epic(AllureEpic.LMS)
@allure.feature(AllureFeature.COURSES)
@allure.story(AllureStory.COURSES)
@allure.parent_suite(AllureEpic.LMS)
@allure.suite(AllureFeature.COURSES)
@allure.sub_suite(AllureStory.COURSES)
class TestCourses:
    @allure.title("Check displaying of empty courses list")
    @allure.severity(Severity.NORMAL)
    def test_empty_courses_list(self, courses_list_page: CoursesListPage):
        courses_list_page.visit(COURSES_URL)

        # Проверяем верхнюю панель и боковое меню
        courses_list_page.navbar.check_visible("username")
        courses_list_page.sidebar.check_visible()

        # Проверяем заголовок, кнопку создания курса и пустой список курсов
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.check_visible_empty_view()

    @allure.title("Create course")
    @allure.severity(Severity.CRITICAL)
    def test_create_course(
            self,
            courses_list_page: CoursesListPage,
            create_course_page: CreateCoursePage
    ):
        toolbar_view = create_course_page.create_course_toolbar_view

        create_course_page.visit(CREATE_COURSE_URL)

        # Проверяем верхнюю панель, панель управления и блок без картинки
        create_course_page.navbar.check_visible("username")
        toolbar_view.check_visible()
        create_course_page.image_upload_widget.check_visible(
            is_image_uploaded=False
        )

        # Проверяем форму со значениями по умолчанию
        create_course_page.create_course_form.check_visible(
            title="",
            estimated_time="",
            description="",
            max_score="0",
            min_score="0"
        )

        # Проверяем панель управления заданиями и пустой блок заданий
        create_course_page.create_course_exercises_toolbar_view.check_visible()
        create_course_page.check_visible_exercises_empty_view()

        # Загружаем картинку и проверяем, что она загружена
        create_course_page.image_upload_widget.upload_preview_image(
            "./testdata/files/image.png"
        )
        create_course_page.image_upload_widget.check_visible(
            is_image_uploaded=True
        )

        # Заполняем форму и создаем курс
        create_course_page.create_course_form.fill(
            title="Playwright",
            estimated_time="2 weeks",
            description="Playwright",
            max_score="100",
            min_score="10"
        )
        toolbar_view.check_visible(
            is_create_course_disabled=False
        )
        toolbar_view.click_create_course_button()

        # Проверяем созданный курс на странице со списком курсов
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.course_view.check_visible(
            index=0,
            title="Playwright",
            max_score="100",
            min_score="10",
            estimated_time="2 weeks"
        )

    @allure.title("Edit course")
    @allure.severity(Severity.CRITICAL)
    def test_edit_course(
            self,
            courses_list_page: CoursesListPage,
            create_course_page: CreateCoursePage
    ):
        toolbar_view = create_course_page.create_course_toolbar_view

        create_course_page.visit(CREATE_COURSE_URL)

        # Заполняем форму, загружаем картинку и создаем курс
        create_course_page.create_course_form.fill(
            title="Playwright",
            estimated_time="2 weeks",
            description="Playwright",
            max_score="100",
            min_score="10"
        )
        create_course_page.image_upload_widget.upload_preview_image(
            "./testdata/files/image.png"
        )
        create_course_page.image_upload_widget.check_visible(
            is_image_uploaded=True
        )
        toolbar_view.click_create_course_button()

        # Проверяем карточку созданного курса
        courses_list_page.course_view.check_visible(
            index=0,
            title="Playwright",
            max_score="100",
            min_score="10",
            estimated_time="2 weeks"
        )

        # Открываем редактирование и проверяем, что форма заполнена
        courses_list_page.course_view.menu.click_edit(index=0)
        create_course_page.create_course_form.check_visible(
            title="Playwright",
            estimated_time="2 weeks",
            description="Playwright",
            max_score="100",
            min_score="10"
        )

        # Изменяем все поля и сохраняем изменения
        create_course_page.create_course_form.fill(
            title="Pytest",
            estimated_time="3 weeks",
            description="Pytest",
            max_score="200",
            min_score="20"
        )
        toolbar_view.click_create_course_button()

        # Проверяем карточку с обновленными данными
        courses_list_page.course_view.check_visible(
            index=0,
            title="Pytest",
            max_score="200",
            min_score="20",
            estimated_time="3 weeks"
        )

        # Описания на карточке нет, поэтому проверяем его в форме курса
        courses_list_page.course_view.menu.click_edit(index=0)
        create_course_page.create_course_form.check_visible(
            title="Pytest",
            estimated_time="3 weeks",
            description="Pytest",
            max_score="200",
            min_score="20"
        )
