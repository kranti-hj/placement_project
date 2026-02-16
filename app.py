from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        cgpa = float(request.form["cgpa"])
        internships = int(request.form["internships"])
        skills = int(request.form["skills"])
        communication = int(request.form["communication"])

        score = (cgpa * 2) + internships + skills + communication

        if score >= 25:
            result = "Placed"
        else:
            result = "Not Placed"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(port=8000, debug=True)
 