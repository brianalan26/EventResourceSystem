from . import db
from datetime import datetime

class Resource(db.Model):
    __tablename__ = 'resources'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # 'Room', 'Instructor', 'Equipment'
    
    # Relationships
    allocations = db.relationship('EventResourceAllocation', backref='resource', lazy=True)

    def __repr__(self):
        return f'<Resource {self.name}>'

class Event(db.Model):
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    
    # Relationships
    allocations = db.relationship('EventResourceAllocation', backref='event', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Event {self.title}>'

class EventResourceAllocation(db.Model):
    __tablename__ = 'event_resource_allocations'
    
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('events.id'), nullable=False)
    resource_id = db.Column(db.Integer, db.ForeignKey('resources.id'), nullable=False)
    
    # Optional: We could store specific times for the allocation if it differs from the event, 
    # but per requirements, we allocate resources TO events, implying the full duration.
    # To keep it robust, we'll assume allocation matches event duration for now.

    def __repr__(self):
        return f'<Allocation Event:{self.event_id} Resource:{self.resource_id}>'
