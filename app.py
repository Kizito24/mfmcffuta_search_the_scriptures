from flask import Flask, render_template, request, jsonify
from flask_pymongo import PyMongo
from dotenv import load_dotenv
import random
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# MongoDB Setup
app.config["MONGO_URI"] = os.getenv("MONGO_URI")

if not app.config["MONGO_URI"]:
    raise RuntimeError("MONGO_URI is missing. Set it in your .env file.")

mongo = PyMongo(app)
db = mongo.cx["hub_assignments"]
assignments_col = db["assignments"]

GENERATION_NAME = "The True Worshippers Generation"

# Hubs
HUBS = [
    {
        "name": "Hub of Wisdom",
        "description": (
            "Welcome to the Hub of Wisdom Family 🙏🏼\n\n"
            "We are excited to have you on board! Our hub is dedicated to "
            "nurturing your spiritual growth and fostering a community of love, "
            "support, and encouragement.\n\n"
            "Our anchor scripture is Proverbs 4:7. We believe it will inspire "
            "and guide you. As you fellowship with your hub members, remember "
            "to share love, kindness, and respect 🙇🏾.\n"
            "God bless 🙏"
        ),
        "whatsapp": "https://chat.whatsapp.com/HBTRcdFoTU3E2jb1NLw4Q2?s=sh&p=i&iam=2",
        "theme": {"color": "info", "icon": "bi-lightbulb-fill"}
    },
    {
        "name": "Hub of Righteousness",
        "description": (
            "Welcome to the Hub of Righteousness Family 🙏🏼\n\n"
            "We are excited to have you on board! Our hub is dedicated to "
            "nurturing your spiritual growth and fostering a community of love, "
            "support, and encouragement.\n\n"
            "Our anchor scripture is Malachi 4:2. We believe it will inspire "
            "and guide you. As you fellowship with your hub members, remember "
            "to share love, kindness, and respect 🙇🏾.\n"
            "God bless 🙏"
        ),
        "whatsapp": "https://chat.whatsapp.com/KAnY5v7mcW164aL5lQpCB5?s=sh&p=i&iam=2",
        "theme": {"color": "success", "icon": "bi-shield-check"}
    },
    {
        "name": "Hub of Greatness",
        "description": (
            "Welcome to the Hub of Greatness Family 🙏🏼\n\n"
            "We are excited to have you on board! Our hub is dedicated to "
            "nurturing your spiritual growth and fostering a community of love, "
            "support, and encouragement.\n\n"
            "Our anchor scripture is Genesis 12:2. We believe it will inspire "
            "and guide you. As you fellowship with your hub members, remember "
            "to share love, kindness, and respect 🙇🏾.\n"
            "God bless 🙏"
        ),
        "whatsapp": "https://chat.whatsapp.com/LbEQG1jhgwUGWZUar4COLf?s=sh&p=i&iam=2",
        "theme": {"color": "warning", "icon": "bi-trophy-fill"}
    },
    {
        "name": "Hub of the Mighty",
        "description": (
            "Welcome to the Hub of the Mighty Family 🙏🏼\n\n"
            "We are excited to have you on board! Our hub is dedicated to "
            "nurturing your spiritual growth and fostering a community of love, "
            "support, and encouragement.\n\n"
            "Our anchor scripture is Judges 6:12. We believe it will inspire "
            "and guide you. As you fellowship with your hub members, remember "
            "to share love, kindness, and respect 🙇🏾.\n"
            "God bless 🙏"
        ),
        "whatsapp": "https://chat.whatsapp.com/BQhtaQ2NDZJFbdcuKhjrVv?s=sh&p=i&iam=2",
        "theme": {"color": "warning", "icon": "bi-lightning-fill"}
    },
    {
        "name": "The Overcomers Hub",
        "description": (
            "Welcome to the Overcomers Family 🙏🏼\n\n"
            "We are excited to have you on board! Our hub is dedicated to "
            "nurturing your spiritual growth and fostering a community of love, "
            "support, and encouragement.\n\n"
            "Our anchor scripture is 1 John 4:4. We believe it will inspire "
            "and guide you. As you fellowship with your hub members, remember "
            "to share love, kindness, and respect 🙇🏾.\n"
            "God bless 🙏"
        ),
        "whatsapp": "https://chat.whatsapp.com/F0DTJM82Q666Nv8jNmKmxz?s=sh&p=i&iam=2",
        "theme": {"color": "danger", "icon": "bi-award-fill"}
    }
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        generation_name=GENERATION_NAME
    )


@app.route("/assign", methods=["POST"])
def assign():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()

    if not name or not phone:
        return jsonify({
            "error": "Please provide both your name and phone number."
        }), 400

    # Normalize Nigerian phone numbers
    if phone.startswith("0"):
        phone = "+234" + phone[1:]

    elif phone.startswith("234") and not phone.startswith("+"):
        phone = "+" + phone

    elif not phone.startswith("+"):
        return jsonify({
            "error": "Please enter a valid phone number with country code."
        }), 400

    # Check if user has previously been assigned
    existing = assignments_col.find_one({"phone": phone})

    if existing:
        hub_name = existing.get("hub")

        hub = next(
            (h for h in HUBS if h["name"] == hub_name),
            None
        )

        if hub is None:
            return jsonify({
                "error": "Your saved hub is no longer available."
            }), 500

        message = "You have been previously assigned to this hub."

    else:
        hub = random.choice(HUBS)

        assignments_col.insert_one({
            "name": name.title(),
            "phone": phone,
            "hub": hub["name"]
        })

        message = "You have been successfully assigned to a hub!"

    return jsonify({
        "generation": GENERATION_NAME,
        "hub": hub["name"],
        "description": hub["description"],
        "whatsapp": hub["whatsapp"],
        "theme": hub["theme"],
        "message": message
    })


if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
