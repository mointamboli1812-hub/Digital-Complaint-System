from flask import Blueprint, render_template, session, redirect, url_for

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard_home():
    # Make sure user is logged in
    if "user_id" not in session:
        return redirect(url_for('auth.login_page'))

    # Example: send user's name (later from DB)
    username = session.get("name", "User")

    return render_template("dashboard.html", username=username)
