from config import get_db

class UserModel:

    @staticmethod
    def get_user_by_email(email):
        db = get_db()
        if db is None:
            print("DB connection failed in get_user_by_email")
            return None

        cursor = db.cursor(dictionary=True)

        query = "SELECT * FROM users WHERE email = %s"
        cursor.execute(query, (email,))
        user = cursor.fetchone()

        cursor.close()
        db.close()
        return user

    @staticmethod
    def create_user(name, email, phone, password_hash):
        db = get_db()
        if db is None:
            print("DB connection failed in create_user")
            return False

        cursor = db.cursor()

        query = """
        INSERT INTO users (name, email, phone, password, role)
        VALUES (%s, %s, %s, %s, 'resident')
        """
        cursor.execute(query, (name, email, phone, password_hash))

        db.commit()
        cursor.close()
        db.close()
        return True

    @staticmethod
    def get_user_by_id(user_id):
        db = get_db()
        if db is None:
            print("DB connection failed in get_user_by_id")
            return None

        cursor = db.cursor(dictionary=True)

        query = "SELECT * FROM users WHERE user_id = %s"
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()

        cursor.close()
        db.close()
        return user
        
    @staticmethod
    def get_all_users():
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT user_id, name, email, phone, role FROM users ORDER BY name")
        rows = cursor.fetchall()
        cursor.close()
        return rows
