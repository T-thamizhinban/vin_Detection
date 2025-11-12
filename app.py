from flask import Flask, render_template, request
from PIL import Image
import pytesseract
import os

app = Flask(__name__)

# Folder to save uploaded images
UPLOAD_FOLDER = 'static'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Path to tesseract executable (change if installed elsewhere)
pytesseract.pytesseract.tesseract_cmd = r"C:/Users/tamil/AppData/Local/Programs/Tesseract-OCR/tesseract.exe"

# ✅ Add this route decorator
@app.route('/', methods=['GET', 'POST'])
def index():
    extracted_text = ""
    image_url = ""

    if request.method == 'POST':
        if 'image' in request.files:
            image_file = request.files['image']
            if image_file.filename != '':
                # Save image to static folder
                image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_file.filename)
                image_file.save(image_path)

                # Extract text using pytesseract
                text = pytesseract.image_to_string(Image.open(image_path))
                extracted_text = text
                image_url = image_path

    return render_template('index.html', extracted_text=extracted_text, image_url=image_url)

if __name__ == '__main__':
    app.run(debug=True)
