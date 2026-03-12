import os

# --- STEP 1: SUPPRESS LOGGING ---
# These must be at the very top, before other imports
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' 
import absl.logging
absl.logging.set_verbosity(absl.logging.ERROR)

from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash, Response
from flask_sqlalchemy import SQLAlchemy  # Standard import method
from werkzeug.security import generate_password_hash, check_password_hash
from live_mode import generate_live
from video_mode import generate_video

app = Flask(__name__)
app.secret_key = 'your_fitness_secret_key' # Keep this secure

# --- STEP 2: DATABASE CONFIGURATION ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

# Create database tables automatically
with app.app_context():
    db.create_all()

# --- STEP 3: ROUTES ---

@app.route("/")
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("index.html", username=session.get('username'))

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Using a more standard hash method
        hashed_pw = generate_password_hash(password, method='scrypt')
        
        new_user = User(username=username, password=hashed_pw)
        try:
            db.session.add(new_user)
            db.session.commit()
            return redirect(url_for('login'))
        except Exception:
            return "Username already exists!"
            
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            return redirect(url_for('index'))
        else:
            return "Invalid credentials!"
            
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear() # Clears all session data safely
    return redirect(url_for('login'))

@app.route("/live_page")
def live_page():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("live.html")

@app.route("/live_feed")
def live_feed():
    if 'user_id' not in session:
        return jsonify({"status": "Unauthorized"}), 401
    return Response(generate_live(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route("/video_page", methods=["POST"])
def video_page():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if "video" not in request.files:
        return jsonify({"status": "No file uploaded"}), 400

    file = request.files["video"]
    if file:
        if not os.path.exists("sample_videos"):
            os.makedirs("sample_videos")
            
        video_path = os.path.join("sample_videos", "input.mp4")
        file.save(video_path)
        return render_template("video.html")
    return "No video uploaded", 400

@app.route("/video_feed")
def video_feed():
    if 'user_id' not in session:
        return jsonify({"status": "Unauthorized"}), 401
    return Response(generate_video(os.path.join("sample_videos", "input.mp4")), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(debug=True)