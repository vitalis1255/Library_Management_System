from flask import Flask,render_template,redirect,url_for,session,flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "libray_management_system_190877_by_wtforms"


@app.route("/")
def index():
  """This is Home Page"""
  return redirect("member_login")

@app.route("/book_details/<int:book_id>")
def book_details(book_id):
  """Book Details"""
  return render_template("book_details.html")



if __name__ == "__main__":
  app.run(debug=True)