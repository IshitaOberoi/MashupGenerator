from flask import Flask, render_template, request
import zipfile
import importlib
import smtplib
from email.message import EmailMessage

mashup = importlib.import_module("102317272")
download_and_process = mashup.download_and_process

app = Flask(__name__)


def send_email(receiver, file_path):
    sender = "YOUR_EMAIL@gmail.com"
    password = "YOUR_APP_PASSWORD"

    msg = EmailMessage()
    msg["Subject"] = "Your Mashup File"
    msg["From"] = sender
    msg["To"] = receiver
    msg.set_content("Mashup attached.")

    with open(file_path, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="zip", filename="mashup.zip")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        singer = request.form["singer"]
        n = int(request.form["videos"])
        duration = int(request.form["duration"])
        email = request.form["email"]

        output = "mashup.mp3"
        download_and_process(singer, n, duration, output)

        zip_name = "mashup.zip"
        with zipfile.ZipFile(zip_name, "w") as z:
            z.write(output)

        send_email(email, zip_name)

        return "Mashup sent to email!"

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
