from flask import Flask, render_template, jsonify

app = Flask(__name__)

JOBS = [
    {
        "id": 1,
        "job_name": "Frontend Developer",
        "position": "Junior",
        "location": "Remote",
        "salary": "€30,000 - €40,000"
    },
    {
        "id": 2,
        "job_name": "Backend Developer",
        "position": "Mid-Level",
        "location": "Milan, Italy",
        "salary": "€40,000 - €55,000"
    },
    {
        "id": 3,
        "job_name": "Full Stack Developer",
        "position": "Senior",
        "location": "Turin, Italy",
        "salary": "€50,000 - €70,000"
    },
    {
        "id": 4,
        "job_name": "Data Analyst",
        "position": "Junior",
        "location": "Remote",
        "salary": "€28,000 - €38,000"
    },
    {
        "id": 5,
        "job_name": "DevOps Engineer",
        "position": "Mid-Level",
        "location": "Rome, Italy",
        "salary": "€45,000 - €60,000"
    }
]

@app.route("/")
def first():
    return render_template("home.html", jobs=JOBS)

@app.route("/api/jobs")
def list_jobs():
    return jsonify(JOBS);


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)