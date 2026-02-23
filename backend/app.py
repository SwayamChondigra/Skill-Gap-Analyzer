from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import json

from resume_parser import extract_skills_from_resume
from skill_matcher import analyze_skills
from roadmap import generate_roadmap

app = Flask(__name__)
CORS(app)

# Folder to store uploaded resumes
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load job skills data
with open("job_skills.json", "r") as f:
    JOB_SKILLS = json.load(f)


@app.route("/", methods=["GET"])
def home():
    return "Backend is running 🚀 Use /analyze with POST request."


@app.route("/analyze", methods=["GET", "POST"])
def analyze_resume():
    if request.method == "GET":
        return "Use POST request with resume file"

    # Validation
    if "resume" not in request.files:
        return jsonify({"error": "Resume file missing"}), 400

    if "job" not in request.form:
        return jsonify({"error": "Job role missing"}), 400

    resume_file = request.files["resume"]
    job_role = request.form["job"]

    if job_role not in JOB_SKILLS:
        return jsonify({"error": "Invalid job role"}), 400

    # Save resume
    file_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
    resume_file.save(file_path)

    # Extract skills from resume
    user_skills = extract_skills_from_resume(file_path)

    # Get job skill structure (main + optional)
    job_skill_data = JOB_SKILLS[job_role]

    # Analyze skills with weighted logic
    analysis = analyze_skills(user_skills, job_skill_data)

    # Generate roadmap (priority to missing main skills)
    missing_skills = analysis["missing_main"] + analysis["missing_optional"]
    roadmap = generate_roadmap(missing_skills)

    # Final response
    return jsonify({
        "job_role": job_role,
        "user_skills": user_skills,

        "matched_main_skills": analysis["matched_main"],
        "matched_optional_skills": analysis["matched_optional"],

        "missing_main_skills": analysis["missing_main"],
        "missing_optional_skills": analysis["missing_optional"],

        "qualification_percentage": analysis["percentage"],
        "roadmap": roadmap
    })


if __name__ == "__main__":
    app.run(debug=True)
