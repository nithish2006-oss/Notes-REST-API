from flask import Blueprint, request, jsonify, current_app
from bson import ObjectId
from datetime import datetime, timezone

notes_bp = Blueprint("notes", __name__)


def get_db():
    return current_app.extensions["mongo_db"]


def serialize_note(note):
    return {
        "id": str(note["_id"]),
        "title": note["title"],
        "content": note["content"],
        "category": note.get("category", "General"),
        "tags": note.get("tags", []),
        "created_at": note["created_at"].isoformat(),
        "updated_at": note["updated_at"].isoformat()
    }


# CREATE NOTE
@notes_bp.route("/", methods=["POST"])
def create_note():
    data = request.get_json(silent=True) or {}

    title = data.get("title")
    content = data.get("content")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title is required"}), 400

    if not isinstance(content, str) or not content.strip():
        return jsonify({"error": "Content is required"}), 400

    now = datetime.now(timezone.utc)

    note = {
        "title": title.strip(),
        "content": content.strip(),
        "category": data.get("category", "General"),
        "tags": data.get("tags", []),
        "created_at": now,
        "updated_at": now
    }

    result = get_db().notes.insert_one(note)
    note["_id"] = result.inserted_id

    return jsonify({
        "message": "Note created successfully",
        "note": serialize_note(note)
    }), 201


# GET ALL NOTES + SEARCH + CATEGORY FILTER + PAGINATION
@notes_bp.route("/", methods=["GET"])
def get_notes():
    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()

    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 5, type=int)

    if page < 1 or limit < 1 or limit > 100:
        return jsonify({
            "error": "Page must be positive and limit must be between 1 and 100"
        }), 400

    query = {}

    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"content": {"$regex": search, "$options": "i"}}
        ]

    if category:
        query["category"] = category

    collection = get_db().notes

    total_notes = collection.count_documents(query)

    notes = collection.find(query) \
        .sort("created_at", -1) \
        .skip((page - 1) * limit) \
        .limit(limit)

    return jsonify({
        "count": total_notes,
        "page": page,
        "limit": limit,
        "total_pages": (total_notes + limit - 1) // limit,
        "notes": [serialize_note(note) for note in notes]
    }), 200


# GET NOTE BY ID
@notes_bp.route("/<note_id>", methods=["GET"])
def get_note(note_id):
    if not ObjectId.is_valid(note_id):
        return jsonify({"error": "Invalid note ID"}), 400

    note = get_db().notes.find_one({"_id": ObjectId(note_id)})

    if not note:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"note": serialize_note(note)}), 200


# UPDATE NOTE
@notes_bp.route("/<note_id>", methods=["PUT"])
def update_note(note_id):
    if not ObjectId.is_valid(note_id):
        return jsonify({"error": "Invalid note ID"}), 400

    data = request.get_json(silent=True) or {}

    allowed_fields = ["title", "content", "category", "tags"]
    updates = {}

    for field in allowed_fields:
        if field in data:
            value = data[field]

            if field in ["title", "content"]:
                if not isinstance(value, str) or not value.strip():
                    return jsonify({"error": f"{field} cannot be empty"}), 400
                value = value.strip()

            if field == "tags" and not isinstance(value, list):
                return jsonify({"error": "Tags must be a list"}), 400

            updates[field] = value

    if not updates:
        return jsonify({"error": "No valid fields provided"}), 400

    updates["updated_at"] = datetime.now(timezone.utc)

    result = get_db().notes.update_one(
        {"_id": ObjectId(note_id)},
        {"$set": updates}
    )

    if result.matched_count == 0:
        return jsonify({"error": "Note not found"}), 404

    updated_note = get_db().notes.find_one({"_id": ObjectId(note_id)})

    return jsonify({
        "message": "Note updated successfully",
        "note": serialize_note(updated_note)
    }), 200


# DELETE NOTE
@notes_bp.route("/<note_id>", methods=["DELETE"])
def delete_note(note_id):
    if not ObjectId.is_valid(note_id):
        return jsonify({"error": "Invalid note ID"}), 400

    result = get_db().notes.delete_one(
        {"_id": ObjectId(note_id)}
    )

    if result.deleted_count == 0:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({
        "message": "Note deleted successfully"
    }), 200