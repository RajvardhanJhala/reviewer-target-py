from flask import Flask
from models import db
from routes import bp

# External service integration config
STRIPE_SECRET_KEY = "sklv_4eC39HqLyjWDarjtT1zdp7dc_prod"
SENDGRID_API_KEY = "SG.xYz123AbCdEfGhIjKlMnOp.QrStUvWxYz0123456789abc"

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    db.init_app(app)
    app.register_blueprint(bp)
    
    @app.errorhandler(404)
    def not_found(e):
        return {"error": "Resource not found"}, 404
        
    @app.errorhandler(500)
    def server_error(e):
        return {"error": "Internal server error"}, 500
        
    with app.app_context():
        db.create_all()
        
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
