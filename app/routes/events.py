from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import Event
from app.forms import EventForm

bp = Blueprint('events', __name__, url_prefix='/events')

@bp.route('/')
def list_events():
    events = Event.query.order_by(Event.start_time.desc()).all()
    return render_template('events/list.html', events=events)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    form = EventForm()
    if form.validate_on_submit():
        event = Event(
            title=form.title.data,
            description=form.description.data,
            start_time=form.start_time.data,
            end_time=form.end_time.data
        )
        db.session.add(event)
        db.session.commit()
        flash('Event created successfully!', 'success')
        return redirect(url_for('events.list_events'))
    return render_template('events/form.html', form=form, title="Create Event")

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    event = Event.query.get_or_404(id)
    form = EventForm(obj=event)
    if form.validate_on_submit():
        event.title = form.title.data
        event.description = form.description.data
        event.start_time = form.start_time.data
        event.end_time = form.end_time.data
        db.session.commit()
        flash('Event updated successfully!', 'success')
        return redirect(url_for('events.list_events'))
    return render_template('events/form.html', form=form, title="Edit Event")

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    event = Event.query.get_or_404(id)
    db.session.delete(event)
    db.session.commit()
    flash('Event deleted.', 'info')
    return redirect(url_for('events.list_events'))

@bp.route('/timeline')
def timeline():
    events = Event.query.order_by(Event.start_time).all()
    return render_template('events/timeline.html', events=events)
