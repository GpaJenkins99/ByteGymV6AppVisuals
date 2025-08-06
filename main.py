import flet as ft
from views.home import home_view
from views.lessons import lessons_view, lesson_detail_view
from views.profile import profile_view
from views.practice import practice_view


# Central navigation handler
def route_handler(e: ft.RouteChangeEvent):
    page = e.page
    page.views.clear()

    if page.route == "/":
        home = home_view(page)
        if home:
            page.views.append(home)
    elif page.route == "/lessons":
        lessons = lessons_view(page)
        if lessons:
            page.views.append(lessons)
    elif page.route == "/practice":
        practice = practice_view(page)
        if practice:
            page.views.append(practice)
    elif page.route == "/profile":
        profile = profile_view(page)
        if profile:
            page.views.append(profile)
    elif page.route.startswith("/lesson/"):
        lesson_title = page.route[len("/lesson/"):]
        lesson_view = lesson_detail_view(page, lesson_title)
        if lesson_view:
            page.views.append(lesson_view)
    elif page.route == "/practice":
        practice = practice_view(page)
        if practice:
            page.views.append(practice)

    page.update()


def main(page: ft.Page):
    page.title = "ByteGym"
    page.window_width = 390
    page.window_height = 844
    page.theme_mode = ft.ThemeMode.LIGHT
    page.on_route_change = (route_handler)
    page.go("/")


ft.app(target=main)