import flet as ft
import json

from pages.report import generate_report


def build_results_page(
    page,
    app_state,
    go_home
):

    username = app_state["username"]

    results = app_state["career_results"]

    best_match = app_state["best_match"]

    with open(
        "data/careers.json",
        "r"
    ) as f:

        careers = json.load(f)

    career = careers.get(
        best_match,
        {}
    )

    required_skills = career.get(
        "skills",
        []
    )

    known_skills = []

    skills_field = ft.TextField(
        label="Skills you already know (comma separated)"
    )

    gap_text = ft.Text()

    def analyze_gap(e):

        nonlocal known_skills

        known_skills = [
            x.strip()
            for x in skills_field.value.split(",")
            if x.strip()
        ]

        missing = [
            skill
            for skill in required_skills
            if skill not in known_skills
        ]

        gap_text.value = (
            "Missing Skills:\n\n"
            + "\n".join(missing)
        )

        page.update()

    def export_pdf(e):

        generate_report(
            username,
            best_match,
            f"{username}_report.pdf"
        )

        gap_text.value = (
            f"PDF saved as "
            f"{username}_report.pdf"
        )

        page.update()

    chart = []

    total = max(
        1,
        sum(results.values())
    )

    for career_name, score in results.items():

        pct = round(
            score /
            total *
            100
        )

        chart.append(
            ft.Text(
                f"{career_name}: {pct}%"
            )
        )

        chart.append(
            ft.ProgressBar(
                value=pct / 100
            )
        )

    return ft.Container(
        padding=20,
        content=ft.Column(
            [
                ft.Text(
                    "Assessment Results",
                    size=30
                ),

                ft.Text(
                    f"Hello {username}"
                ),

                ft.Text(
                    f"Best Match: {best_match}"
                ),

                ft.Text(
                    career.get(
                        "description",
                        ""
                    )
                ),

                *chart,

                ft.Divider(),

                skills_field,

                ft.ElevatedButton(
                    "Analyze Skill Gap",
                    on_click=analyze_gap
                ),

                gap_text,

                ft.ElevatedButton(
                    "Export PDF Report",
                    on_click=export_pdf
                ),

                ft.ElevatedButton(
                    "Home",
                    on_click=lambda e: go_home()
                )
            ]
        )
    )