from flask import Flask, render_template, redirect, url_for
from controllers.auth_controller import auth_controller
from controllers.user_controller import user_controller
from controllers.admin_controller import admin_controller
from controllers.complaint_controller import complaint_controller

app = Flask(__name__)
app.secret_key = "moinproject564321"

# Register blueprints
app.register_blueprint(auth_controller)
app.register_blueprint(user_controller)
app.register_blueprint(admin_controller)
app.register_blueprint(complaint_controller)

@app.route('/')
def home():
    return redirect(url_for('auth_controller.login'))

if __name__ == '__main__':
    app.run(debug=True)
