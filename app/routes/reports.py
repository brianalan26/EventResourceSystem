from flask import Blueprint, render_template, request
from app import db
from app.models import Resource, Event, EventResourceAllocation
from app.forms import ReportForm
from sqlalchemy import func

bp = Blueprint('reports', __name__, url_prefix='/reports')

@bp.route('/', methods=['GET', 'POST'])
def index():
    report_data = []
    form = ReportForm()
    
    # Defaults or form data
    start_date = None
    end_date = None
    
    if form.validate_on_submit():
        start_date = form.start_date.data
        end_date = form.end_date.data
        
        resources = Resource.query.all()
        
        for r in resources:
            # Find allocations for this resource within the date range
            # We join Event to filter by time
            allocations = (db.session.query(EventResourceAllocation)
                           .join(Event)
                           .filter(EventResourceAllocation.resource_id == r.id)
                           .filter(Event.start_time >= start_date)
                           .filter(Event.end_time <= end_date)
                           .all())
            
            total_hours = 0
            booking_count = len(allocations)
            
            for alloc in allocations:
                duration = alloc.event.end_time - alloc.event.start_time
                total_hours += duration.total_seconds() / 3600
                
            report_data.append({
                'name': r.name,
                'type': r.type,
                'hours': round(total_hours, 2),
                'bookings': booking_count
            })
            
    return render_template('reports/view.html', form=form, report_data=report_data)
