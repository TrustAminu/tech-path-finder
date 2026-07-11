import flet as ft


def build_coach_page(page):

    prompt = ft.TextField(
        label="Ask Career Coach"
    )

    answer = ft.Text()

    def respond(e):

        text = prompt.value.lower()

        if "python" in text:

            answer.value = (
                "Python is heavily used in Backend Development, "
                "Data Science, Cybersecurity and Automation."
            )

        elif "design" in text:

            answer.value = (
                "UI/UX Design and Frontend Development may fit."
            )

        elif "security" in text:

            answer.value = (
                "Cybersecurity Analyst is worth exploring."
            )

        elif "data" in text:

            answer.value = (
                "Data Analytics or Data Science may be suitable."
            )

        else:

            answer.value = (
                "Explore your interests and complete the assessment."
            )

        page.update()

    return ft.Container(
        padding=20,
        content=ft.Column(
            [
                ft.Text(
                    "Career Coach",
                    size=30,
                    weight=ft.FontWeight.BOLD
                ),

                prompt,

                ft.ElevatedButton(
                    "Ask",
                    on_click=respond
                ),

                answer
            ]
        )
    )