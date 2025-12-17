from flask import Flask
from config import Config

from routes.public_routes import bp as home_page


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(home_page, url_prefix='/')

    return app

# if __name__ == "__main__":
#    app = create_app()
#    app.run(debug=False)
