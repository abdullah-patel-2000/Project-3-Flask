# app.py 🌶️ — STEP 2

from flask import Flask   
from flask import render_template         

app = Flask(__name__)                # make our website app

@app.route("/")                      # when someone opens the home page "/"...
def home():                          # ...run this job called home
    name1 = "Umair"
    age = "14"
    foods = ["apple","orange","mango","strawberry","pears","grapes"]
    s = len(foods)
    return render_template("index2.html",name=name1,age=age,foods = foods,size = s)   # ...and send this text to the browser


@app.route("/abc")
def abc():
    return "it is abc page...."



app.run(debug=True)                  # start the website
