import flet as ft


def build_landing_page(
    page,
    app_state,
    navigate_to_quiz
):

    name_field = ft.TextField(
        label="Your Name",
        width=400
    )

    languages = ft.Dropdown(
        label="Favorite Language",
        width=400,
        options=[
            ft.dropdown.Option("Python"),
            ft.dropdown.Option("JavaScript"),
            ft.dropdown.Option("Java"),
            ft.dropdown.Option("C#"),
            ft.dropdown.Option("Go"),
            ft.dropdown.Option("C++"),
            ft.dropdown.Option("Rust"),
            ft.dropdown.Option("PHP")
        ]
    )

    def start(e):

        if not name_field.value:
            return

        app_state["username"] = name_field.value
        page.favorite_language = languages.value or ""

        navigate_to_quiz()

    return ft.Container(
        padding=30,
        content=ft.Column(
            controls=[
                ft.Text(
                    "Tech Path Finder",
                    size=40,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    "Discover your ideal tech career."
                ),

                name_field,

                languages,

                ft.ElevatedButton(
                    "Start Assessment",
                    on_click=start
                )
            ]
        )
    )