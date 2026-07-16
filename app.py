from flask import Flask, render_template, request
import qrcode
import io
import base64

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    qr_image = None

    if request.method == "POST":
        link = request.form.get("link")

        if link:
            img = qrcode.make(link)

            buffer = io.BytesIO()
            img.save(buffer, format="PNG")
            buffer.seek(0)

            qr_image = base64.b64encode(buffer.getvalue()).decode()

    return render_template("index.html", qr_image=qr_image)


if __name__ == "__main__":
    app.run(debug=True)