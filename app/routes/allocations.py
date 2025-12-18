from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import Event, Resource, EventResourceAllocation
from app.forms import AllocationForm
from app.utils.conflict_checker import check_conflict

bp = Blueprint('allocations', __name__, url_prefix='/allocations')

@bp.route('/manage/<int:event_id>', methods=['GET', 'POST'])
def manage(event_id):
    event = Event.query.get_or_404(event_id)
    form = AllocationForm()
    
    # Populate the choices dynamically with ALL resources
    form.resource_id.choices = [(r.id, f"{r.name} ({r.type})") for r in Resource.query.all()]
    
    if form.validate_on_submit():
        resource_id = form.resource_id.data
        
        # 1. Check if we already have this specific resource allocated to this event
        existing = EventResourceAllocation.query.filter_by(event_id=event.id, resource_id=resource_id).first()
        if existing:
            flash('This resource is already assigned to this event.', 'warning')
            return redirect(url_for('allocations.manage', event_id=event.id))
            
        # 2. Check for conflicts
        conflict_event = check_conflict(resource_id, event.start_time, event.end_time, exclude_event_id=event.id)
        
        if conflict_event:
            # Soft Validation / Error Message
            flash(f"Conflict detected! Resource is already booked for '{conflict_event.title}' during this time.", 'danger')
        else:
            # No conflict, proceed
            allocation = EventResourceAllocation(event_id=event.id, resource_id=resource_id)
            db.session.add(allocation)
            db.session.commit()
            flash('Resource allocated successfully.', 'success')
            return redirect(url_for('allocations.manage', event_id=event.id))
            
    # Get current allocations
    current_allocations = event.allocations
    
    return render_template('allocations/manage.html', event=event, form=form, allocations=current_allocations)

@bp.route('/remove/<int:allocation_id>', methods=['POST'])
def remove(allocation_id):
    allocation = EventResourceAllocation.query.get_or_404(allocation_id)
    event_id = allocation.event_id
    db.session.delete(allocation)
    db.session.commit()
    flash('Allocation removed.', 'info')
    return redirect(url_for('allocations.manage', event_id=event_id))
