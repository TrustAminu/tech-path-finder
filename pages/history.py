import flet as ft
import json


def build_history_page(page):

    try:
        with open(
            "data/history.json",
            "r"
        ) as f:

            history = json.load(f)

    except:
        history = []

    controls = []

    for item in reversed(history):

        controls.append(
            ft.ListTile(
                title=ft.Text(
                    item.get(
                        "career",
                        ""
                    )
                ),
                subtitle=ft.Text(
                    item.get(
                        "user",
                        ""
                    )
                )
            )
        )

    return ft.Container(
        padding=20,
        content=ft.Column(
            [
                ft.Text(
                    "Quiz History",
                    size=30,
                    weight=ft.FontWeight.BOLD
                ),

                *controls
            ]
        )
    )