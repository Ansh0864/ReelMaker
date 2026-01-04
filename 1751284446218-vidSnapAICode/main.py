from flask import Flask, render_template, request
import uuid
from werkzeug.utils import secure_filename
import os

# Configuration
UPLOAD_FOLDER = 'user_uploads'
REELS_FOLDER = os.path.join('static', 'reels')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure required directories exist on startup
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REELS_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    myid = uuid.uuid1()
    if request.method == "POST":
        print(request.files.keys())
        rec_id = request.form.get("uuid")
        desc = request.form.get("text")
        input_files = []
        
        # Ensure the specific upload directory for this ID exists
        target_dir = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)

        for key, value in request.files.items():
            print(key, value)
            # Upload the file
            file = request.files[key]
            if file:
                filename = secure_filename(file.filename)
                file.save(os.path.join(target_dir, filename))
                input_files.append(file.filename)
                print(file.filename)
            
            # Capture the description and save it to a file
            with open(os.path.join(target_dir, "desc.txt"), "w") as f:
                f.write(desc)
                
        for fl in input_files:
            with open(os.path.join(target_dir, "input.txt"), "a") as f:
                f.write(f"file '{fl}'\nduration 1\n")

    return render_template("create.html", myid=myid)

@app.route("/gallery")
def gallery():
    # Check if the folder exists to prevent FileNotFoundError
    if os.path.exists(REELS_FOLDER):
        reels = os.listdir(REELS_FOLDER)
    else:
        reels = []
        
    print(reels)
    return render_template("gallery.html", reels=reels)

if __name__ == "__main__":
    app.run(debug=True)