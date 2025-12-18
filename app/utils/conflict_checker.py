from app.models import Event, EventResourceAllocation

def check_conflict(resource_id, start_time, end_time, exclude_event_id=None):
    """
    Checks if a resource is already allocated during the given time range.
    
    Args:
        resource_id (int): The ID of the resource to check.
        start_time (datetime): The start of the proposed allocation.
        end_time (datetime): The end of the proposed allocation.
        exclude_event_id (int, optional): Event ID to ignore (useful for editing an existing event).
        
    Returns:
        Event: The conflicting event object if a conflict exists, otherwise None.
    """
    
    # Query for allocations involving this resource
    query = EventResourceAllocation.query.filter_by(resource_id=resource_id)
    
    # Join with Event to check times
    query = query.join(Event)
    
    # Filter for time overlap
    # Overlap logic: (StartA < EndB) and (EndA > StartB)
    query = query.filter(
        Event.start_time < end_time,
        Event.end_time > start_time
    )
    
    if exclude_event_id:
        query = query.filter(Event.id != exclude_event_id)
        
    conflicting_allocation = query.first()
    
    if conflicting_allocation:
        return conflicting_allocation.event
        
    return None
