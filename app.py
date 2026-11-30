from flask import Flask,render_template,redirect,url_for,session,flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "libray_management_system_190877_by_wtforms"


@app.route("/")
def index():
  """This is Home Page"""
  return redirect("member_login_form")

@app.route("/member-login",methods=['GET','POST'])
def member_login_form():
  """Member Login"""
  return render_template('member_login_form.html')

@app.route("/admin-register",methods=['GET','POST'])
def admin_register():
  """Admin Registration Page"""
  return render_template('admin_register.html')

@app.route("/admin-login",methods=['GET','POST'])
def admin_login():
  """Admin Login"""
  return render_template('admin_login.html')

@app.route("/admin-dashboard",methods=['GET','POST'])
def admin_dashboard():
  """Admin Dashboard"""
  return render_template('admin_dashboard.html')

@app.route("/view-registered-members")
def registered_members():
  """View Registered Members"""
  return render_template('registered_members.html')


@app.route("/book_details/<int:book_id>")
def book_details(book_id):
  """Book Details"""
  return render_template("book_details.html")

@app.route("/borrow-book",methods=['GET','POST'])
def borrow_form():
  """Borrow Book"""
  return render_template('borrow_form.html')

@app.route("/delete-book",methods=['GET','POST'])
def delete_book_form():
  """Delete a Book"""
  return render_template('delete_book_form.html')

@app.route("/member-view-borrowed-book")
def member_view_borrowed_book():
  """Member View Borrowed Book"""
  return render_template('member_view_borrowed_book.html')

@app.route("/return-book",methods=['GET','POST'])
def return_book_form():
  """Return Book"""
  return render_template('return_book_form.html')

@app.route("/search-book",methods=['GET','POST'])
def search_book_form():
  """Search Book"""
  return render_template('search_book_form.html')

@app.route("/update-book-form",methods=['GET','POST'])
def update_book_form():
  """Update Book"""
  return render_template('update_book_form.html')

@app.route("/view-all-books")
def view_all_books():
  """View all Books"""
  return render_template('view_all_books.html')



if __name__ == "__main__":
  app.run(debug=True)