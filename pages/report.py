from reportlab.pdfgen import canvas


def generate_report(
    username,
    career,
    filename
):

    pdf = canvas.Canvas(
        filename
    )

    pdf.setTitle(
        "Career Report"
    )

    pdf.drawString(
        100,
        800,
        f"Career Assessment Report"
    )

    pdf.drawString(
        100,
        770,
        f"User: {username}"
    )

    pdf.drawString(
        100,
        740,
        f"Recommended Career: {career}"
    )

    pdf.save()

    return filename