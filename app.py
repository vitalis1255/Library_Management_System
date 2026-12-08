from flask import Flask,render_template,redirect,url_for,session,flash
from forms import MemberCreateAccountForm,AdminLoginForm,AdminRegisterForm,AddBookForm,BorrowBookForm,DeleteBookForm,memberLoginForm,ReturnBookForm,SearchBookForm,UpdateBookForm
from datetime import datetime

app = Flask(__name__)
app.secret_key = "libray_management_system_190877_by_wtforms"


@app.route("/")
def index():
  """This is Home Page"""
  return redirect(url_for('member_login_form'))



@app.route('/member_login',methods=['GET','POST'])
def member_login_form():
  """Member Login"""
  form = memberLoginForm()#form is the backend form
  return render_template('member_login_form.html',form=form)

@app.route("/logout")
def logout():
  """Logout Session"""




@app.route("/admin_dashboard_portal")
def admin_dashboard_portal_view():
  """Admin Dashboard Portal"""
  return render_template('admin_dashboard.html')


@app.route("/admin_register_member",methods=['GET','POST'])
def admin_register():
  """Admin Registration Page"""
  admin_form = AdminRegisterForm()
  return render_template('admin_register.html',admin_form=admin_form)



@app.route("/admin_login_admin",methods=['GET','POST'])
def admin_login():
  """Admin Login"""
  form_admin = AdminLoginForm()
  return render_template('admin_login.html',form_admin=form_admin)



@app.route("/admin_add_book",methods=['GET','POST'])
def admin_add_books():
  """Admin Add Books"""
  add_book_form = AddBookForm()
  return render_template('admin_add_book_form.html',add_book_form=add_book_form)




@app.route("/admin_notification_portal")
def admin_notification():
  """Admin Notification Portal"""
  return render_template('admin_notification.html')




@app.route("/member_create_account_portal",methods=['GET','POST'])
def member_create_account():
  """Member Create Account"""
  member_form = MemberCreateAccountForm()
  return render_template('member_create_account_form.html',member_form=member_form)




@app.route("/view_registered_members")
def registered_members():
  """View Registered Members"""
  return render_template('registered_members.html')




@app.route("/book_details/<int:book_id>")
def book_details(book_id):
  """Book Details"""
  return render_template("book_details.html")




@app.route("/borrow_book",methods=['GET','POST'])
def borrow_form():
  """Borrow Book"""
  form = BorrowBookForm()
  return render_template('borrow_form.html',form=form)




@app.route("/delete_book",methods=['GET','POST'])
def delete_book_form():
  """Delete a Book"""
  form = DeleteBookForm()
  return render_template('delete_book_form.html',form=form)



@app.route("/member_view_borrowed_book_u")
def member_view_borrowed_book():
  """Member View Borrowed Book"""
  return render_template('member_view_borrowed_book.html')




@app.route("/return_book",methods=['GET','POST'])
def return_book_form():
  """Return Book"""
  form = ReturnBookForm()
  return render_template('return_book_form.html',form=form)





@app.route("/search_book",methods=['GET','POST'])
def search_book_form():
  """Search Book"""
  search_form = SearchBookForm()
  return render_template('search_book_form.html',search_form=search_form)





@app.route("/update_book",methods=['GET','POST'])
def update_book_form():
  """Update Book"""
  update_form = UpdateBookForm()
  return render_template('update_book_form.html',update_form=update_form)





@app.route("/view_all_books_available")
def view_all_books():
  """View all Books"""
  return render_template('view_all_books.html')





@app.route("/help_users")
def help():
  """Help Library Users"""
  return render_template('help.html')




if __name__ == "__main__":
  app.run(debug=True)