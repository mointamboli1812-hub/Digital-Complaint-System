from config import get_db

class ComplaintModel:

    @staticmethod
    def create_complaint(user_id, subject, description, category):
        """
        Create a new complaint for the given user.
        Default status is 'pending'.
        """
        db = get_db()
        cursor = db.cursor()
        query = """
            INSERT INTO complaints (user_id, subject, description, category, status)
            VALUES (%s, %s, %s, %s, 'pending')
        """
        cursor.execute(query, (user_id, subject, description, category))
        db.commit()
        cursor.close()
        return True

    @staticmethod
    def get_complaints_by_user(user_id):
        """
        Get all complaints submitted by a user, ordered by newest first.
        """
        db = get_db()
        cursor = db.cursor(dictionary=True)
        query = "SELECT * FROM complaints WHERE user_id = %s ORDER BY complaint_id DESC"
        cursor.execute(query, (user_id,))
        rows = cursor.fetchall()
        cursor.close()
        return rows

    @staticmethod
    def count_total(user_id):
        """
        Count all complaints submitted by the user.
        """
        db = get_db()
        cursor = db.cursor()
        query = "SELECT COUNT(*) FROM complaints WHERE user_id = %s"
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()[0]
        cursor.close()
        return result

    @staticmethod
    def count_pending(user_id):
        """
        Count all complaints with status 'pending' for the user.
        """
        db = get_db()
        cursor = db.cursor()
        query = "SELECT COUNT(*) FROM complaints WHERE user_id = %s AND status='pending'"
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()[0]
        cursor.close()
        return result 

    @staticmethod
    def count_resolved(user_id):
        """
        Count all complaints with status 'resolved' for the user.
        """
        db = get_db()
        cursor = db.cursor()
        query = "SELECT COUNT(*) FROM complaints WHERE user_id = %s AND status='resolved'"
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()[0]
        cursor.close()
        return result 

    @staticmethod
    def count_in_progress(user_id):
        """
        Optional: count complaints with status 'in_progress'
        if you want 3 slices in the chart.
        """
        db = get_db()
        cursor = db.cursor()
        query = "SELECT COUNT(*) FROM complaints WHERE user_id = %s AND status='in_progress'"
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()[0]
        cursor.close()
        return result 

    def get_all_complaints(status=None, search=None):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        base = "SELECT c.*, u.name AS user_name, u.email AS user_email FROM complaints c LEFT JOIN users u ON c.user_id = u.user_id"
        conditions = []
        params = []
        if status:
            conditions.append("c.status = %s")
            params.append(status)
        if search:
            conditions.append("(c.subject LIKE %s OR c.description LIKE %s OR u.email LIKE %s OR u.name LIKE %s)")
            s = f"%{search}%"
            params.extend([s, s, s, s])
        where = (" WHERE " + " AND ".join(conditions)) if conditions else ""
        order = " ORDER BY c.created_at DESC"
        query = base + where + order
        cursor.execute(query, tuple(params))
        rows = cursor.fetchall()
        cursor.close()
        return rows

    @staticmethod
    def get_by_id(complaint_id):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        query = "SELECT c.*, u.name AS user_name, u.email AS user_email FROM complaints c LEFT JOIN users u ON c.user_id = u.user_id WHERE c.complaint_id = %s"
        cursor.execute(query, (complaint_id,))
        row = cursor.fetchone()
        cursor.close()
        return row

    @staticmethod
    def update_status(complaint_id, status, admin_remarks=None):
        db = get_db()
        cursor = db.cursor()
        query = "UPDATE complaints SET status=%s, admin_remarks=%s, updated_at=NOW() WHERE complaint_id=%s"
        cursor.execute(query, (status, admin_remarks, complaint_id))
        db.commit()
        cursor.close()
        return True

    # admin-wide counts (all users)
    @staticmethod
    def count_total_all():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT COUNT(*) FROM complaints")
        r = cursor.fetchone()[0] or 0
        cursor.close()
        return r

    @staticmethod
    def count_pending_all():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='pending'")
        r = cursor.fetchone()[0] or 0
        cursor.close()
        return r

    @staticmethod
    def count_in_progress_all():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='in_progress'")
        r = cursor.fetchone()[0] or 0
        cursor.close()
        return r

    @staticmethod
    def count_resolved_all():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='resolved'")
        r = cursor.fetchone()[0] or 0
        cursor.close()
        return r

    @staticmethod
    def get_recent_all(limit=5):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT c.complaint_id, c.subject, c.status, c.created_at, u.name AS user_name FROM complaints c LEFT JOIN users u ON c.user_id=u.user_id ORDER BY c.created_at DESC LIMIT %s", (limit,))
        rows = cursor.fetchall()
        cursor.close()
        return rows

    
