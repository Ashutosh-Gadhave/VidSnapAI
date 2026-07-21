import os
import uuid

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

load_dotenv()

UPLOAD_FOLDER = "user_uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024


def is_allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create", methods=["GET", "POST"])
def create():
    myid = uuid.uuid1()
    if request.method == "POST":
        rec_id = request.form.get("uuid") or str(myid)
        desc = (request.form.get("text") or "").strip()
        upload_folder = app.config.get("UPLOAD_FOLDER", UPLOAD_FOLDER) or UPLOAD_FOLDER
        target_dir = os.path.join(upload_folder, rec_id)
        os.makedirs(target_dir, exist_ok=True)
        input_files = []

        for _, file_storage in request.files.items():
            if not file_storage or not file_storage.filename:
                continue
            if not is_allowed_file(file_storage.filename):
                flash("Only JPG, JPEG, and PNG files are allowed.", "danger")
                return redirect(url_for("create"))

            filename = secure_filename(file_storage.filename)
            file_storage.save(os.path.join(target_dir, filename))
            input_files.append(filename)

        if not input_files:
            flash("Please upload at least one image.", "danger")
            return redirect(url_for("create"))

        if not desc:
            flash("Please enter narration text.", "danger")
            return redirect(url_for("create"))

        with open(os.path.join(target_dir, "desc.txt"), "w", encoding="utf-8") as f:
            f.write(desc)

        for fl in input_files:
            with open(os.path.join(target_dir, "input.txt"), "a", encoding="utf-8") as f:
                f.write(f"file '{fl}'\nduration 1\n")

        flash("Reel created successfully and is now being processed.", "success")
        return redirect(url_for("gallery"))

    return render_template("create.html", myid=myid)


@app.route("/gallery")
def gallery():
    if os.path.exists("static/reels"):
        reel_files = [
            name for name in os.listdir("static/reels")
            if os.path.isfile(os.path.join("static/reels", name))
        ]
        reels = sorted(
            reel_files,
            key=lambda name: os.path.getmtime(os.path.join("static/reels", name)),
            reverse=True,
        )
    else:
        reels = []
    return render_template("gallery.html", reels=reels)


if __name__ == "__main__":
    app.run(debug=True)