import flet as ft

from pages.landing import build_landing_page
from pages.quiz import build_quiz_page
from pages.results import build_results_page
from pages.history import build_history_page
from pages.careers import build_careers_page
from pages.coach import build_coach_page


def main(page: ft.Page):
    page.title = "Tech Path Finder"
    page.window_width = 1200
    page.window_height = 800
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO

    app_state = {
        "username": "",
        "favorite_language": "",
        "career_results": {},
        "best_match": ""
    }

    content = ft.Container(expand=True)

    def toggle_theme(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK

        page.update()

    def show_landing():
        content.content = build_landing_page(
            page=page,
            app_state=app_state,
            navigate_to_quiz=show_quiz
        )
        page.update()

    def show_quiz():
        content.content = build_quiz_page(
            page=page,
            app_state=app_state,
            show_results=show_results
        )
        page.update()

    def show_results():
        content.content = build_results_page(
            page=page,
            app_state=app_state,
            go_home=show_landing
        )
        page.update()

    def show_history():
        content.content = build_history_page(
            page=page
        )
        page.update()

    def show_careers():
        content.content = build_careers_page(
            page=page
        )
        page.update()

    def show_coach():
        content.content = build_coach_page(
            page=page
        )
        page.update()

    navigation = ft.Row(
        controls=[
            ft.ElevatedButton(
                "Home",
                on_click=lambda e: show_landing()
            ),
            ft.ElevatedButton(
                "Careers",
                on_click=lambda e: show_careers()
            ),
            ft.ElevatedButton(
                "History",
                on_click=lambda e: show_history()
            ),
            ft.ElevatedButton(
                "Career Coach",
                on_click=lambda e: show_coach()
            ),
            ft.IconButton(
                icon=ft.Icons.DARK_MODE,
                on_click=toggle_theme
            )
        ]
    )

    page.add(
        ft.Column(
            controls=[
                navigation,
                content
            ],
            expand=True
        )
    )

    show_landing()


ft.run(main)