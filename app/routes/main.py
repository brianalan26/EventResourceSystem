from flask import Blueprint, render_template
from app.models import Event, Resource, EventResourceAllocation
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/')
def dashboard():
    # Calculate summary stats
    total_events = Event.query.count()
    total_resources = Resource.query.count()
    
    # Upcoming events (next 7 days)
    now = datetime.now()
    upcoming_events = Event.query.filter(Event.start_time >= now).order_by(Event.start_time).limit(5).all()
    
    # Calculate simple utilization metric or conflicts prevented (mocked for now as we track live)
    total_allocations = EventResourceAllocation.query.count()
    
    return render_template('dashboard.html', 
                         total_events=total_events,
                         total_resources=total_resources,
                         total_allocations=total_allocations,
                         upcoming_events=upcoming_events)
