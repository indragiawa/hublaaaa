from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, DateField, SelectField
from wtforms.validators import DataRequired, Length, Optional

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(1,80)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class MemberForm(FlaskForm):
    name = StringField('Nama', validators=[DataRequired(), Length(1,120)])
    nis = StringField('NIS', validators=[Optional(), Length(0,50)])
    grade = StringField('Kelas', validators=[Optional(), Length(0,20)])
    role = StringField('Jabatan', validators=[Optional(), Length(0,100)])
    phone = StringField('Telepon', validators=[Optional(), Length(0,30)])
    submit = SubmitField('Simpan')

class ActivityForm(FlaskForm):
    title = StringField('Judul Kegiatan', validators=[DataRequired(), Length(1,200)])
    description = TextAreaField('Deskripsi', validators=[Optional()])
    date = DateField('Tanggal', format='%Y-%m-%d', validators=[Optional()])
    location = StringField('Lokasi', validators=[Optional(), Length(0,200)])
    submit = SubmitField('Simpan')

class LetterForm(FlaskForm):
    letter_no = StringField('Nomor Surat', validators=[Optional(), Length(0,120)])
    subject = StringField('Perihal', validators=[DataRequired(), Length(1,200)])
    type = SelectField('Tipe', choices=[('masuk','Masuk'),('keluar','Keluar')], validators=[Optional()])
    date = DateField('Tanggal', format='%Y-%m-%d', validators=[Optional()])
    notes = TextAreaField('Catatan', validators=[Optional()])
    submit = SubmitField('Simpan')
