from server.app import app
from server.config import db
from server.models import User, Note


with app.app_context():

    print("Clearing database...")

    Note.query.delete()
    User.query.delete()


    print("Creating users...")

    user1 = User(
        username="Grace"
    )
    user1.password = "password123"


    user2 = User(
        username="John"
    )
    user2.password = "password123"


    db.session.add_all(
        [
            user1,
            user2
        ]
    )

    db.session.commit()


    print("Creating notes...")


    note1 = Note(
        title="Flask Learning",
        content="Study authentication and SQLAlchemy",
        user_id=user1.id
    )


    note2 = Note(
        title="Database Revision",
        content="Review migrations and relationships",
        user_id=user1.id
    )


    note3 = Note(
        title="Shopping List",
        content="Buy groceries",
        user_id=user2.id
    )


    db.session.add_all(
        [
            note1,
            note2,
            note3
        ]
    )


    db.session.commit()


    print("Database seeded successfully!")