from flask import Blueprint, render_template, session, redirect, url_for
from models.complaint_model import ComplaintModel

user_controller = Blueprint('user_controller', __name__)

@user_controller.route('/user/dashboard', methods=['GET', 'POST'])
def user_dashboard():
    # Ensure user is logged in
    if 'user_id' not in session:
        return redirect(url_for('auth_controller.login'))

    # Redirect non-resident users to admin dashboard
    if session.get('role') != 'resident':
        return redirect('/admin/dashboard', methods=['GET', 'POST'])

    # Fetch user info
    user_id = session['user_id']
    username = session.get("name", "User")

    # Get complaint statistics
    total = ComplaintModel.count_total(user_id)
    pending = ComplaintModel.count_pending(user_id)
    resolved = ComplaintModel.count_resolved(user_id)
    inprogress = ComplaintModel.count_in_progress(user_id)

    # Debug prints
    print('Inside user dashboard')
    print('Total complaints:', total)
    print('Pending complaints:', pending)
    print('Resolved complaints:', resolved)
    print('Inprogress:', inprogress)

    # Render template with stats
    return render_template(
        'user_dashboard.html',
        name=username,
        total=total,
        pending=pending,
        resolved=resolved,
        in_progress=inprogress
    )
