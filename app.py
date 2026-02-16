import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
import pdfplumber
import pytesseract
from PIL import Image


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------------------- Configuration --------------------
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.secret_key = "supersecretkey"  # Required for flash messages

# Create upload folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -------------------- Helper Functions --------------------

def allowed_file(filename):
    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_pdf_text(file_path):
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        text = f"Error extracting PDF: {str(e)}"
    return text


def extract_image_text(file_path):
    text = ""
    try:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
    except Exception as e:
        text = f"Error extracting text from image: {str(e)}"
    return text


def analyze_content(text):
    suggestions = []

    if len(text.split()) < 50:
        suggestions.append("Add more detailed content (minimum 50 words recommended).")

    if "#" not in text:
        suggestions.append("Add relevant hashtags to increase visibility.")

    if "?" not in text:
        suggestions.append("Ask a question to boost audience interaction.")

    if not any(word in text.lower() for word in ["buy", "follow", "comment", "share", "subscribe"]):
        suggestions.append("Include a clear call-to-action (e.g., follow, comment, share).")

    if len(text) > 300 and "\n" not in text:
        suggestions.append("Break long paragraphs into shorter lines for better readability.")

    return suggestions

# -------------------- Routes --------------------

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":

        if "file" not in request.files:
            flash("No file selected.")
            return redirect(request.url)

        file = request.files["file"]

        if file.filename == "":
            flash("No file selected.")
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(file_path)

            # Determine file type
            if filename.lower().endswith(".pdf"):
                extracted_text = extract_pdf_text(file_path)
            else:
                extracted_text = extract_image_text(file_path)

            suggestions = analyze_content(extracted_text)

            return render_template(
                "result.html",
                text=extracted_text,
                suggestions=suggestions
            )
        else:
            flash("Unsupported file type. Please upload PDF or Image.")
            return redirect(request.url)

    return render_template("index.html")


# -------------------- Run Server --------------------

if __name__ == "__main__":
    app.run(debug=True)