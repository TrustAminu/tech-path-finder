import flet as ft

CAREERS = [

    "Backend Engineer",
    "Frontend Developer",
    "Full Stack Developer",
    "Mobile Developer",
    "Cybersecurity Analyst",
    "Cloud Engineer",
    "DevOps Engineer",
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "UI/UX Designer",
    "QA Engineer",
    "Game Developer",
    "Embedded Engineer",
    "Product Manager"
]


def build_careers_page(page):

    results = ft.Column()

    def search(e):

        value = search_box.value.lower()

        results.controls.clear()

        for career in CAREERS:

            if value in career.lower():

                results.controls.append(
                    ft.Text(
                        career,
                        size=18
                    )
                )

        page.update()

    search_box = ft.TextField(
        label="Search Career",
        on_change=search
    )

    return ft.Container(
        padding=20,
        content=ft.Column(
            [
                ft.Text(
                    "Career Explorer",
                    size=30,
                    weight=ft.FontWeight.BOLD
                ),

                search_box,

                results
            ]
        )
    )