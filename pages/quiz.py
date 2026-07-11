import json
import flet as ft


def build_quiz_page(
    page,
    app_state,
    show_results
):

    with open("data/questions.json", "r") as f:
        questions = json.load(f)

    scores = {}

    current = 0

    question_text = ft.Text(size=24)

    choices = ft.RadioGroup(
        content=ft.Column()
    )

    progress = ft.ProgressBar(
        width=700,
        value=0
    )

    content = ft.Column()

    def load_question():

        q = questions[current]

        question_text.value = q["question"]

        choices.content.controls.clear()

        for answer in q["answers"]:

            choices.content.controls.append(
                ft.Radio(
                    value=answer,
                    label=answer
                )
            )

        progress.value = current / len(questions)

        page.update()

    def next_question(e):

        nonlocal current

        if not choices.value:
            return

        q = questions[current]

        career = q["answers"][choices.value]

        scores[career] = scores.get(
            career,
            0
        ) + 1

        current += 1

        if current >= len(questions):

            app_state["career_results"] = scores

            best_match = max(
                scores,
                key=scores.get
            )

            app_state["best_match"] = best_match

            show_results()

            return

        choices.value = None

        load_question()

    load_question()

    return ft.Container(
        padding=20,
        content=ft.Column(
            [
                progress,
                question_text,
                choices,
                ft.ElevatedButton(
                    "Next",
                    on_click=next_question
                )
            ]
        )
    )