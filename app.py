from pathlib import Path
from flask import Flask, render_template, request, url_for, session, flash, redirect
from cs50 import SQL

app = Flask(__name__)
app.secret_key = "dnjor12345"

Path("fit_track.db").touch(exist_ok=True)

db = SQL("sqlite:///fit_track.db")

db.execute("""
     CREATE TABLE IF NOT EXISTS users (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          name TEXT NOT NULL,
          weight REAL,
          height REAL,
          age INTGER,
          gender TEXT
          )
          """)

ACTIVITY_LEVELS = {
     "Sedentary":  1.2,
     "Light active": 1.375,
     "Moderatley active": 1.55,
     "very active": 1.725,
     "Extra active": 1.9
}

@app.route("/")
def home():
     return render_template("home.html")

@app.route("/calorie", methods=["GET","POST"])
def calorie():
     if request.method == "POST":
          name = request.form.get("name")
          weight = request.form.get("weight")
          height = request.form.get("height")
          age = request.form.get("age")
          gender = request.form.get("gender")
          activity = request.form.get("activity")


          if not all ([name, weight, height, age]):
               return render_template("calorie.html", error="All fields are required", act=ACTIVITY_LEVELS)
          
          try:
               weight = float(weight)
               height = float(height)
               age = int(age)
          except ValueError:
               return render_template("calorie.html", error="Invalid input types", act=ACTIVITY_LEVELS)

          if gender not in ["male","female"]:
               return render_template("calorie.html", error="Select your gender", act=ACTIVITY_LEVELS)

          if activity is None:
               return render_template("calorie.html", error="Determine your daily activiy", act=ACTIVITY_LEVELS)
          
          if gender == "male":
               bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
          else:
               bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
               
          name_db = db.execute("SELECT name FROM users WHERE name = ?", name)
          if len(name_db) > 0:
               return render_template("calorie.html", error="The name is alredy used", act=ACTIVITY_LEVELS)
          
          db.execute("INSERT INTO users (name, weight, height, age, gender) VALUES (?, ?, ?, ?, ?)", name, weight, height, age, gender )

          tdee = float(bmr) * float(activity)

          session["calorie_ready"] = True
          session["tdee"] = tdee
          session["name"] = name
          session["weight"] = weight
          session["height"] = height



          return render_template("calorie.html", tdee=tdee, name=name, act=ACTIVITY_LEVELS)

     return render_template("calorie.html", act=ACTIVITY_LEVELS)

@app.route("/plan", methods=["POST","GET"])
def plan():
     if not session.get("calorie_ready"):
          flash("YOU MUST COUNT YOU CALORIE FIRST")
          return redirect(url_for("calorie"))
      

     tdee = session.get("tdee")

     name = session.get("name")

     weight = session.get("weight")
     
     height = session.get("height")

     height = height / 100
     bmi = weight / (height ** 2)

     if bmi < 18.5:
          category = "underweight"
     elif bmi < 25:
          category = "normal"
     elif bmi < 30:                                        
          category = "overweight"


     return render_template("plan.html", category=category, tdee=tdee, name=name)


@app.route("/exercise")
def exercise():
    return render_template("exercise.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
