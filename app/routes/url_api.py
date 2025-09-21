from flask import request, make_response, Blueprint, jsonify
from datetime import datetime

from ..models import UrlMapping
from ..extensions import db, cache
from ..services import generate_short_url

url_bp=Blueprint("urls",__name__, url_prefix="/url")

@url_bp.route("/shorten", Methods=["POST"])
def shorten_url():
    data=request.json
    short_url=generate_short_url(data.get["long_url"])
    expiration_date= datetime.fromisoformat(data.get("expiry_date").replace("Z", "+00:00")) if data.get("expiry_date") else None
    url=UrlMapping(short_url=short_url, long_url=data.get("long_url"), creation_date=datetime.utcnow(), expiration_date=expiration_date, user_id=data.get("user_id"), click_count=0)

    db.session.add(url)
    db.session.commit()

    cache.set(url.short_url, url.long_url, timeout=300)

    return jsonify({"short_url":url.short_url, "long_url":url.long_url, "expiry_date":url.expiration_date, "created_at":url.creation_date}), 201