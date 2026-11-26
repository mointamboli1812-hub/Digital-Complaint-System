from flask import Blueprint, render_template, request, redirect, flash, session
from models.complaint_model import ComplaintModel

complaint_controller = Blueprint('complaint_controller', __name__)

# Login check
def login_required():
    return 'user_id' in session


# ------------------------------
# SUBMIT COMPLAINT PAGE
# ------------------------------
@complaint_controller.route('/complaint', methods=['GET', 'POST'])
def complaint():
    if not login_required():
        flash("Please login first!", "warning")
        return redirect('/login')

    if request.method == 'POST':
        subject = request.form.get('subject')
        description = request.form.get('description')
        category = request.form.get('category')
        user_id = session['user_id']

        if not subject or not description or not category:
            flash("All fields are required!", "danger")
            return redirect('/complaint')

        ComplaintModel.create_complaint(user_id, subject, description, category)
        flash("Complaint submitted successfully!", "success")
        return redirect('/my-complaints')

    return render_template('complaint.html')


# ------------------------------
# MY COMPLAINTS PAGE
# ------------------------------
@complaint_controller.route('/my-complaints')
def my_complaints():
    if not login_required():
        flash("Please login first!", "warning")
        return redirect('/login')

    user_id = session['user_id']
    complaints = ComplaintModel.get_complaints_by_user(user_id)

    return render_template('my_complaints.html', complaints=complaints)
