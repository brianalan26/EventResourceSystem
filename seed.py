from app import create_app, db
from app.models import Event, Resource, EventResourceAllocation
from datetime import datetime, timedelta

app = create_app()

def seed():
    with app.app_context():
        print("Seeding database...")
        db.create_all()
        
        # Check if data exists
        if Resource.query.first():
            print("Database already has data. Skipping.")
            return

        # 1. Create Resources
        r1 = Resource(name="Conference Room A", type="Room")
        r2 = Resource(name="Conference Room B", type="Room")
        r3 = Resource(name="John Doe (Senior Dev)", type="Instructor")
        r4 = Resource(name="Projector X1", type="Equipment")
        
        db.session.add_all([r1, r2, r3, r4])
        db.session.commit()
        print("[OK] Added resources")

        # 2. Create Events
        # Event 1: Today 9am-11am
        now = datetime.now().replace(minute=0, second=0, microsecond=0)
        e1 = Event(
            title="Q3 Strategy Meeting",
            description="Talking about the new roadmap and KPIs for the quarter.",
            start_time=now + timedelta(hours=9),
            end_time=now + timedelta(hours=11)
        )
        
        # Event 2: Today 1pm-3pm
        e2 = Event(
            title="Team Lunch & Learn",
            description="Discussing the new architectural patterns.",
            start_time=now + timedelta(hours=13),
            end_time=now + timedelta(hours=15)
        )
        
        # Event 3: Tomorrow 10am-12pm
        e3 = Event(
            title="Client Demo",
            description="Showcasing the new features to the beta client.",
            start_time=now + timedelta(days=1, hours=10),
            end_time=now + timedelta(days=1, hours=12)
        )

        db.session.add_all([e1, e2, e3])
        db.session.commit()
        print("[OK] Added events")

        # 3. Allocations
        # Assign Room A to Strategy Meeting
        a1 = EventResourceAllocation(event_id=e1.id, resource_id=r1.id)
        # Assign John to Strategy Meeting
        a2 = EventResourceAllocation(event_id=e1.id, resource_id=r3.id)
        
        # Assign Room B to Lunch & Learn
        a3 = EventResourceAllocation(event_id=e2.id, resource_id=r2.id)
        
        db.session.add_all([a1, a2, a3])
        db.session.commit()
        print("[OK] Added allocations")
        
        print("Seeding complete! You can run the app now.")

if __name__ == "__main__":
    seed()
