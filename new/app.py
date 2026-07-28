from flask import Flask, render_template, request, session
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
app.secret_key = "survey_secret_key"

EMAIL = "sardergreat@gmail.com"
PASSWORD = "knzd ypfm qrji ughg"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    session["q1"] = request.form.get("q1", "")
    session["q2"] = request.form.get("q2", "")

    return render_template("details.html")


@app.route("/finish", methods=["POST"])
def finish():
    session["name"] = request.form.get("name", "")
    session["age"] = request.form.get("age", "")
    session["gender"] = request.form.get("gender", "")

    return render_template("form.html")


@app.route("/complete", methods=["POST"])
def complete():

    # 20 questions
    questions = [
        ("subject", "subject"),
        ("reason", "reason"),
        ("age", "age"),
        ("phone", "phone"),
        ("Insta", "Insta"),
        ("Facebook", "Facebook"),
        ("person", "person"),
        ("name of fav perso", "name of fav person"),
        ("best moment", "best moment"),
        ("love", "love"),
        ("maste..bated or squir..d", "maste..bated or squir..d"),
        ("video lover", "video lover"),
        ("ex", "ex"),
        ("name of ex", "name of ex"),
        ("ever fu..ed or get fu..ed", "ever fu..ed or get fu..ed"),
        ("name", "name"),
        ("want right now", "want right now"),
        ("work", "work"),
        ("q19wanted and why", "q19wanted and why"),
        ("Qbad specialities", "bad specialities")
    ]

    body = """
NEW SURVEY RESPONSE
====================

PAGE 1
======

Question 1:
{}

Question 2:
{}


PAGE 2
======

Name:
{}

Age:
{}

Gender:
{}


PAGE 3 - FINAL 20 QUESTIONS
============================
""".format(
        session.get("q1", ""),
        session.get("q2", ""),
        session.get("name", ""),
        session.get("age", ""),
        session.get("gender", "")
    )

    # Add all 20 answers
    for question, field in questions:
        answer = request.form.get(field, "")
        body += f"\n{question}:\n{answer}\n"


    msg = EmailMessage()
    msg["Subject"] = "New Survey Response"
    msg["From"] = EMAIL
    msg["To"] = EMAIL
    msg.set_content(body)


    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL, PASSWORD)
            smtp.send_message(msg)

        return """
        <h1 style="
            text-align:center;
            margin-top:100px;
            font-family:Arial;
        ">
            Thank You! ✅ 

            read your ICT book again 
        </h1>

        <p style="
            text-align:center;
            font-family:Arial;
        ">
            Your survey has been submitted successfully.
        </p>
        """

    except Exception as e:
        return f"""
        <h2>Email Error</h2>
        <pre>{e}</pre>
        """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)