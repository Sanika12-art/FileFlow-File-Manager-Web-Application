import os
from flask import Flask, render_template, request, redirect, send_from_directory, flash

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.secret_key = "123"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["file"]

    if file.filename == "":
        flash("No file selected")
        return redirect("/")

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    flash("File uploaded")

    return redirect("/files")


@app.route("/files")
def files():

    file_list = []

    for f in os.listdir(UPLOAD_FOLDER):

        path = os.path.join(UPLOAD_FOLDER, f)

        size = os.path.getsize(path)

        if size < 1024:
            size = str(size) + " B"
        elif size < 1024 * 1024:
            size = str(round(size / 1024, 2)) + " KB"
        else:
            size = str(round(size / (1024 * 1024), 2)) + " MB"

        file_list.append((f, size))

    return render_template("files.html", files=file_list)


@app.route("/download/<name>")
def download(name):
    return send_from_directory(UPLOAD_FOLDER, name, as_attachment=True)


@app.route("/delete/<name>")
def delete(name):

    os.remove(os.path.join(UPLOAD_FOLDER, name))

    flash("File deleted")

    return redirect("/files")


app.run(debug=True)