from flask import Flask
from flask_cors import CORS   # 👈 add this
from routes.scraper_routes import scrape_bp

app = Flask(__name__)
CORS(app)  

app.register_blueprint(scrape_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
