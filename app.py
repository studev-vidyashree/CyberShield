
import os

from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from detector.log_analyzer import analyze_logs
from reports.pdf_generator import generate_pdf_report


app = Flask(__name__)

LOG_FOLDER = "logs"
ALLOWED_EXTENSIONS = {"txt"}

os.makedirs(LOG_FOLDER, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")

@app.errorhandler(413)
def file_too_large(error):
    return render_template(
        "index.html",
        message="File too large. Maximum upload size is 2 MB."
    ), 413
@app.route("/health")
def health():
    return {
        "status": "online",
        "application": "CyberShield"
    }


@app.route("/upload", methods=["POST"])
def upload_file():
    
    if "log_file" not in request.files:
        return render_template(
            "index.html",
            message="No file selected."
        )

    file = request.files["log_file"]

    if file.filename == "":
        return render_template(
            "index.html",
            message="Please select a file."
        )

    if not allowed_file(file.filename):
        return render_template(
            "index.html",
            message="Only .txt files are allowed."
        )

    filename = secure_filename(file.filename)

    if not filename:
        return render_template(
            "index.html",
            message="Invalid filename."
        )

    
    file_path = os.path.join(LOG_FOLDER, filename)

    file.save(file_path)

    # Analyze the uploaded security log
    results = analyze_logs(file_path)
    if results["total_logs"] == 0:
           return render_template(
             "index.html",
            message="Empty log file. Please upload a valid security log."
        )

    generate_pdf_report(results)

    return render_template(
        "index.html",
        message="Log file uploaded and analyzed successfully!",
        results=results
    )

@app.route("/download-report")
def download_report():
    report_path = os.path.join(
        app.root_path, "reports", "security_report.pdf"
    )

    if not os.path.exists(report_path):
        return "Please analyze a log file first.", 404

    return send_file(report_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
