from flask import Flask, render_template, request, send_from_directory, redirect, flash
import os

app = Flask(__name__)
app.secret_key = "secret"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/files")
def files_page():
    files = []

    for f in os.listdir(UPLOAD_FOLDER):
        path = os.path.join(UPLOAD_FOLDER, f)
        size = os.path.getsize(path)
        files.append((f, size))

    return render_template("files.html", files=files)


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]

    if file.filename != "":
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
        flash("File uploaded successfully")

    return redirect("/files")


@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)


@app.route("/delete/<filename>")
def delete_file(filename):
    os.remove(os.path.join(UPLOAD_FOLDER, filename))
    flash("File deleted")
    return redirect("/files")


if __name__ == "__main__":
    app.run(debug=True)