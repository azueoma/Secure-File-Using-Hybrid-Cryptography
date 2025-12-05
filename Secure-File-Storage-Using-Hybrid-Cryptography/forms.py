# forms.py

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, EqualTo

# forms.py
from wtforms import SubmitField, FileField
from wtforms.validators import DataRequired
from flask_wtf.file import FileAllowed

# Define allowed extensions for upload
ALLOWED_EXTENSIONS = [
    'pem', 'txt', 'md',
    'pdf',
    'png', 'jpg', 'jpeg', 'gif', 'bmp',
    'docx', 'xlsx', 'pptx',
    'mp4', 'avi', 'mkv', 'mov',
    'zip', 'rar', '7z',
    'mp3', 'wav', 'aac',
    'csv', 'json', 'xml'
]

class UploadForm(FlaskForm):
    file = FileField('File', validators=[DataRequired()])
    submit = SubmitField('Upload')


class UploadKeyForm(FlaskForm):
    file = FileField('Select Key File', validators=[DataRequired()])
    submit = SubmitField('Upload Key')

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[
        InputRequired(message='Username required'),
        Length(min=4, max=25, message='Username must be between 4 and 25 characters')
    ])
    password = PasswordField('Password', validators=[
        InputRequired(message='Password required'),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        InputRequired(message='Please confirm your password'),
        EqualTo('password', message='Passwords must match')
    ])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[
        InputRequired(message='Username required')
    ])
    password = PasswordField('Password', validators=[
        InputRequired(message='Password required')
    ])
    submit = SubmitField('Login')
