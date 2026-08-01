from flask import Blueprint, request, session, jsonify
from server.config import db
from server.models import User, Note

routes = Blueprint("routes", __name__)

def get_current_user():

    user_id = session.get("user_id")

    if not user_id:
        return None

    return User.query.get(user_id)

@routes.post("/signup")
def signup():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    existing_user = User.query.filter_by(username=username).first()

    if existing_user:
        return jsonify({"error": "Username already exists"}), 400

    user = User(username=username)
    user.password = password

    db.session.add(user)
    db.session.commit()

    session["user_id"] = user.id

    return jsonify(user.to_dict()), 201

@routes.post("/login")
def login():

    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(
        username=username
    ).first()

    if user and user.authenticate(password):

        session["user_id"] = user.id

        return jsonify(
            user.to_dict()
        ), 200


    return jsonify(
        {
            "error": "Invalid username or password"
        }
    ), 401

@routes.get("/check_session")
def check_session():

    user_id = session.get("user_id")

    if user_id:

        user = User.query.get(user_id)

        return jsonify(
            user.to_dict()
        ), 200


    return jsonify(
        {
            "error": "Unauthorized"
        }
    ), 401

@routes.delete("/logout")
def logout():

    session.clear()

    return jsonify(
        {
            "message":"Logged out"
        }
    ), 200

@routes.get("/notes")
def get_notes():

    user = get_current_user()

    if not user:
        return {
            "error":"Unauthorized"
        },401


    page = request.args.get(
        "page",
        1,
        type=int
    )


    notes = Note.query.filter_by(
        user_id=user.id
    ).paginate(
        page=page,
        per_page=5
    )


    return jsonify(
        {
            "notes":[
                note.to_dict()
                for note in notes.items
            ],
            "page": notes.page,
            "pages": notes.pages,
            "total": notes.total
        }
    ),200


@routes.post("/notes")
def create_note():

    user = get_current_user()

    if not user:
        return {
            "error":"Unauthorized"
        },401


    data=request.get_json()


    note = Note(
        title=data["title"],
        content=data["content"],
        user_id=user.id
    )


    db.session.add(note)
    db.session.commit()


    return jsonify(
        note.to_dict()
    ),201

@routes.patch("/notes/<int:id>")
def update_note(id):

    user=get_current_user()

    if not user:
        return {
            "error":"Unauthorized"
        },401


    note=Note.query.get(id)


    if not note:
        return {
            "error":"Note not found"
        },404


    if note.user_id != user.id:
        return {
            "error":"Forbidden"
        },403


    data=request.get_json()


    note.title=data.get(
        "title",
        note.title
    )

    note.content=data.get(
        "content",
        note.content
    )


    db.session.commit()


    return jsonify(
        note.to_dict()
    ),200

@routes.delete("/notes/<int:id>")
def delete_note(id):

    user=get_current_user()

    if not user:
        return {
            "error":"Unauthorized"
        },401


    note=Note.query.get(id)


    if not note:
        return {
            "error":"Note not found"
        },404


    if note.user_id != user.id:
        return {
            "error":"Forbidden"
        },403


    db.session.delete(note)
    db.session.commit()


    return {
        "message":"Note deleted"
    },200
