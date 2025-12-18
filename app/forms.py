from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateTimeLocalField, SelectField, SubmitField
from wtforms.validators import DataRequired, ValidationError

class ResourceForm(FlaskForm):
    name = StringField('Resource Name', validators=[DataRequired()])
    type = SelectField('Type', choices=[
        ('Room', 'Room'), 
        ('Instructor', 'Instructor'), 
        ('Equipment', 'Equipment')
    ], validators=[DataRequired()])
    submit = SubmitField('Save Resource')

class EventForm(FlaskForm):
    title = StringField('Event Title', validators=[DataRequired()])
    description = TextAreaField('Description')
    start_time = DateTimeLocalField('Start Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    end_time = DateTimeLocalField('End Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    submit = SubmitField('Save Event')

    def validate_end_time(self, end_time):
        if self.start_time.data and end_time.data:
            if end_time.data <= self.start_time.data:
                raise ValidationError('End time must be after start time.')

class AllocationForm(FlaskForm):
    resource_id = SelectField('Resource', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Allocate Resource')

class ReportForm(FlaskForm):
    start_date = DateTimeLocalField('Start Date', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    end_date = DateTimeLocalField('End Date', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    submit = SubmitField('Generate Report')
