from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.complaint_model import ComplaintModel
from models.user_model import UserModel

admin_controller = Blueprint('admin_controller', __name__)

def admin_required():
    return 'user_id' in session and session.get('role') == 'admin'

# Admin dashboard (summary)
@admin_controller.route('/admin/dashboard')
def admin_dashboard():
    if not admin_required():
        flash("Admin login required", "warning")
        return redirect(url_for('auth_controller.login'))

    total = ComplaintModel.count_total_all()
    pending = ComplaintModel.count_pending_all()
    in_progress = ComplaintModel.count_in_progress_all()
    resolved = ComplaintModel.count_resolved_all()

    # recent 5 complaints for quick view
    recent = ComplaintModel.get_recent_all(limit=5)

    return render_template('admin_dashboard.html',
                           total=total, pending=pending,
                           in_progress=in_progress, resolved=resolved,
                           recent=recent)

# Admin: list + optional filtering
@admin_controller.route('/admin/complaints')
def admin_complaints():
    if not admin_required():
        flash("Admin login required", "warning")
        return redirect(url_for('auth_controller.login'))

    status = request.args.get('status')  # optional filter
    q = request.args.get('q')  # optional search (subject/user/email)
    complaints = ComplaintModel.get_all_complaints(status=status, search=q)
    return render_template('admin_complaints.html', complaints=complaints, status=status or '', q=q or '')

# Admin: complaint detail + update status form (POST)
@admin_controller.route('/admin/complaint/<int:cid>', methods=['GET', 'POST'])
def admin_complaint_detail(cid):
    if not admin_required():
        flash("Admin login required", "warning")
        return redirect(url_for('auth_controller.login'))

    # POST => update status / add admin remarks
    if request.method == 'POST':
        new_status = request.form.get('status')
        admin_remarks = request.form.get('admin_remarks') or None
        ComplaintModel.update_status(cid, new_status, admin_remarks)
        flash("Complaint updated", "success")
        return redirect(url_for('admin_controller.admin_complaints'))

    # GET => show detail (complaint + user info)
    complaint = ComplaintModel.get_by_id(cid)
    if not complaint:
        flash("Complaint not found", "warning")
        return redirect(url_for('admin_controller.admin_complaints'))

    user = UserModel.get_user_by_id(complaint['user_id'])
    return render_template('admin_complaint_detail.html', complaint=complaint, user=user)

# Admin: list users
@admin_controller.route('/admin/users')
def admin_users():
    if not admin_required():
        flash("Admin login required", "warning")
        return redirect(url_for('auth_controller.login'))

    users = UserModel.get_all_users()
    return render_template('admin_users.html', users=users)
