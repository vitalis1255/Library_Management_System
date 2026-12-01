from flask_wtf import FlaskForm
from wtforms import SearchField,StringField,SubmitField,PasswordField
from wtforms.validators import DataRequired,Email,Length


class AdminDashboardForm(FlaskForm):
  """Admin Dashboard to create members and add books to Database"""