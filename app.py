
import os

from flask import Flask
from flask_migrate import Migrate
from flask_smorest import Api
from dotenv import load_dotenv

from repository.database import db
from db_models.payment import Payment
from routes.payment import payment_bp

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

app.config["API_TITLE"] = "Payment API"
app.config["API_VERSION"] = "v1"
app.config["OPENAPI_VERSION"] = "3.0.3"

app.config["OPENAPI_URL_PREFIX"] = "/"
app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
app.config["OPENAPI_SWAGGER_UI_URL"] = (
    "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
)

db.init_app(app)

migrate = Migrate(app, db)

api = Api(app)

api.register_blueprint(payment_bp)


if __name__ == '__main__':
    app.run(debug=True)
