from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,PasswordField,IntegerField
from wtforms.validators import DataRequired,Email,Length


class MemberCreateAccountForm(FlaskForm):
  """Admin Dashboard to create members and add books to Database"""
  full_name = StringField("Full Name",validators=[DataRequired(message="strings should not exceed 100 characters"),Length(min=2,max=100)])
  email = StringField("Email",validators=[DataRequired(message="email should not exceed 20 characters"),Email(),Length(min=15,max=20)])
  phone = StringField("Phone",validators=[DataRequired(message="Phone numbers should not exceed 11 digits"),Length(min=7,max=11)])
  home_address = StringField("Home Address",validators=[DataRequired(message="Home address should not exceed 150 characters"),Length(min=2,max=100)])
  submit = SubmitField("Create Member")


class AddBookForm(FlaskForm):
  """Admin Add Books To Database"""
  book_title = StringField("Book Title",validators=[DataRequired(message="book title should not be more than 200 characters"),Length(min=10,max=200)])
  author = StringField("Book Author",validators=[DataRequired(message="author's name should not exceed 30 characters"),Length(min=10,max=30)])
  isbn = IntegerField("Book ISBN Number",validators=[DataRequired(message="book number should not exceed 35 digits"),Length(min=5,max=35)])
  category = StringField("Book Category",validators=[DataRequired(message="category's characters should not exceed 30"),Length(min=7,max=30)])
  publisher = StringField("Book Publisher",validators=[DataRequired(message="publisher name should not pass 25 characters"),Length(min=10,max=25)])
  publication_year = IntegerField("Book Publication Year",validators=[DataRequired(message="publication year should not exceed 4 digits"),Length(min=2,max=4)])
  edition = StringField("Book Edition",validators=[DataRequired(message="length of characters of book edition should not exceed 15"),Length(min=5,max=15)])
  language = StringField("Language Used",validators=[DataRequired(message="characters should not exceed 15"),Length(min=10,max=15)])
  no_of_pages = IntegerField("Number of pages",validators=[DataRequired(message="digits should not exceed 5"),Length(min=2,max=1000)])
  total_no_copies = IntegerField("Total Number of copies",validators=[DataRequired(message="digits should not 6"),Length(min=2,max=300)])
  shelf_location = StringField("Shelf Location",validators=[DataRequired(message="characters should not 15"),Length(min=3,max=15)])
  submit = SubmitField("Add Book")


class  AdminRegisterForm(FlaskForm):
  """Admin Registration Form"""
  username = StringField("Username",validators=[DataRequired(message="username should not be more than 10 characters"),Length(min=7,max=10)])
  password = PasswordField("Password",validators=[DataRequired(message="length of characters should not exceed 15"),Length(min=10,max=15)])
  confirm_password = PasswordField("Confirm Password",validators=[DataRequired(message="length of characters should not exceed 15"),Length(min=10,max=15)])
  submit = SubmitField("Register Admin")


class AdminLoginForm(FlaskForm):
  """Admin Login Form"""
  username = StringField("Username",validators=[DataRequired(message="username should not exceed 15 characters"),Length(min=6,max=15)])
  password = PasswordField("Password",validators=[DataRequired(message="password should not exceed 15 characters"),Length(min=7,max=15)])
  submit = SubmitField("Login Admin")


class BorrowBookForm(FlaskForm):
  """Admin Register Book a Member Borrowed"""
  member_id = StringField("Member ID",validators=[DataRequired(message="member id should not exceed 24 characters"),Length(min=2,max=24)])
  book_id = StringField("Book ID",validators=[DataRequired(message="book id should not exceed 24 characters"),Length(min=2,max=24)])
  borrow_date = StringField("Borrow Date",validators=[DataRequired(message="borrow date should not exceed 10 characters"),Length(min=2,max=10)])
  due_date = StringField("Due Date",validators=[DataRequired(message="due date should not exceed 10 characters"),Length(min=2,max=10)])
  submit = SubmitField("Register Book Borrowed")


class DeleteBookForm(FlaskForm):
  """Delete a Book"""
  book_id = StringField("Book ID",validators=[DataRequired(message="Enter book ID"),Length(min=2,max=24)])
  submit = SubmitField("Delete Book")


class memberLoginForm(FlaskForm):
  """Member Login Form"""
  email = StringField("Email",validators=[DataRequired(message="Enter correct email"),Email(),Length(min=15,max=20)])
  phone = StringField("Phone",validators=[DataRequired(message="Phone number must be 11 digits"),Length(min=7,max=11)])
  submit = SubmitField("Login Member")


class ReturnBookForm(FlaskForm):
  """Admin Register Book Returned by a Member Form"""
  borrow_id = StringField("Borrow ID",validators=[DataRequired(message="borrow id needed")])
  return_date = StringField("Return Date",validators=[DataRequired(message="return date needed")])
  submit = SubmitField("Submit Returned Book")


class SearchBookForm(FlaskForm):
  """Search a Book"""
  book_title = StringField("Book Title",validators=[DataRequired(message="book title needed")])
  author = StringField("Book Author",validators=[DataRequired(message="book author is required")])
  isbn = IntegerField("Book ISBN Number",validators=[DataRequired(message="book isbn number is required")])
  category = StringField("Book Category",validators=[DataRequired(message="book category needed")])
  submit = SubmitField("Search Book")


class UpdateBookForm(FlaskForm):
  """Update Book Form by Admin"""
  book_id = StringField("Book ID",validators=[DataRequired(message="book id needed"),Length(min=10,max=24)])
  book_title = StringField("Book Title",validators=[DataRequired(message="book title needed"),Length(min=10,max=200)])
  author = StringField("Book Author",validators=[DataRequired(message="book author is required"),Length(min=10,max=30)])
  isbn = IntegerField("Book ISBN Number",validators=[DataRequired(message="book ISBN number needed"),Length(min=5,max=35)])
  category = StringField("Book Category",validators=[DataRequired(message="book category is required"),Length(min=7,max=30)])
  publisher = StringField("Book Publisher",validators=[DataRequired(message="book publisher needed"),Length(min=10,max=25)])
  publication_year = StringField("Book Publication Year",validators=[DataRequired(message="Book publication year is required"),Length(min=2,max=4)])
  edition = StringField("Book Edition",validators=[DataRequired(message="book edition needed"),Length(min=5,max=15)])
  total_no_copies = IntegerField("Total Number of copies",validators=[DataRequired(message="total no of copies needed"),Length(min=1,max=300)])
  no_of_pages = IntegerField("Total Number of pages",validators=[DataRequired(message="total no of pages needed"),Length(min=100,max=1000)])
  submit = SubmitField("Update Book Information")