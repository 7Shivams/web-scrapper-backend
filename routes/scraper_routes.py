from flask import Blueprint, jsonify
from controllers.scrapeController import scrape_data

scrape_bp = Blueprint("scrape", __name__)

@scrape_bp.route("/scrape", methods=["GET"])
def scrape():
    data = scrape_data()
    return jsonify(data)
