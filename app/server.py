import re
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
app.secret_key = "restaurant-resa-demo"

DATE_PATTERN = re.compile(r"^\d{2}/\d{2}/\d{4}$")

reservations: list[dict] = []


def is_valid_date(text: str) -> bool:
    return bool(DATE_PATTERN.match(text.strip()))


@app.route("/", methods=["GET", "POST"])
def booking():
    error = None
    name = ""
    date = ""
    guests = "2"

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        date = request.form.get("date", "").strip()
        guests = request.form.get("guests", "2")

        if not name:
            error = "Le nom est obligatoire."
        elif not is_valid_date(date):
            error = "La date doit être au format JJ/MM/AAAA."
        else:
            reservations.append(
                {"name": name, "date": date, "guests": guests}
            )
            return redirect(f"/confirmed?name={name}&date={date}&guests={guests}")

    return render_template(
        "booking.html",
        error=error,
        name=name,
        date=date,
        guests=guests,
    )


@app.route("/confirmed")
def confirmed():
    name = request.args.get("name", "")
    date = request.args.get("date", "")
    guests = request.args.get("guests", "")
    if not name:
        return redirect("/")
    return render_template(
        "confirmed.html",
        name=name,
        date=date,
        guests=guests,
    )


@app.route("/reset", methods=["POST"])
def reset():
    reservations.clear()
    return "", 204


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5002)