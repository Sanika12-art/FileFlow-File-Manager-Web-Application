from flask import Flask, render_template, request, send_from_directory, redirect
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/files")
def files_page():
    files = os.listdir(UPLOAD_FOLDER)
    return render_template("files.html", files=files)


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]

    if file.filename != "":
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))

    return redirect("/files")


@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)


@app.route("/delete/<filename>")
def delete_file(filename):
    os.remove(os.path.join(UPLOAD_FOLDER, filename))
    return redirect("/files")


if __name__ == "__main__":
    app.run(debug=True)