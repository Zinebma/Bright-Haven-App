from flask import Flask, jsonify, request
from diary_utils import BrightHavenDB

db = BrightHavenDB()

class BrightHavenDiaryAPI:
    def __init__(self):
        self.app = Flask(__name__)
        self.create_routes()

    # creating endpoints from flask app
    def create_routes(self):

        # endpoint to get ALL logs from sql db
        @self.app.route("/brighthavendiary", methods=["GET"])
        def view_all_logs():
            results = db.get_all_logs("SELECT * FROM bh_diary")
            return jsonify(results)
        
        # endpoint to get specific logs from month/year
        @self.app.route("/brighthavendiary/<int:year>/<int:month>", methods=["GET"])
        def view_monthyear_logs(year, month):
            query = """
            SELECT * FROM bh_diary
            WHERE YEAR(log_date) = %s AND MONTH(log_date) = %s
            """
            results = db.get_all_logs(query, (year, month))
            return jsonify(results)
        
        # endpoint to add new diary log to sql db
        @self.app.route("/addentry", methods=["POST"])
        def add_entry():
            data = request.get_json()
            user_id = data.get("user_id")
            date = data.get("date")
            title = data.get("title")
            entry = data.get("entry")
            mood = data.get("mood")

            #if user gives no date, no title
            if (not date or date == "") and (not title or title == ""):
                query = "INSERT INTO bh_diary (user_id, log_text, mood) VALUES (%s, %s, %s)"
                params = (user_id, entry, mood)

            #if user gives date, no title
            elif title == "" or title is None:
                query = "INSERT INTO bh_diary (user_id, log_date, log_text, mood) VALUES (%s, %s, %s, %s)"
                params = (user_id, date, entry, mood)

            #if user gives no date, title
            elif date == "" or date is None:
                query = "INSERT INTO bh_diary (user_id, log_title, log_text, mood) VALUES (%s, %s, %s, %s)"
                params = (user_id, title, entry, mood)
            #if user gives all
            else: 
                query = "INSERT INTO bh_diary (user_id, log_date, log_title, log_text, mood) VALUES(%s, %s, %s, %s, %s)"
                params = (user_id, date, title, entry, mood)
                
            try:
                db.db_query(query, params)
                if hasattr(db, "conn"):
                    db.conn.commit()
                if hasattr(db, "conn") and db.conn:
                    db.conn.commit()
                return jsonify({"message": "Diary log added successfully!"})
            except Exception:
                return jsonify({"Error": "Something wrong occured with BrightHaven..."}, 500)
    
        # endpoint to update existing diary logs
        @self.app.route("/updateentry", methods=["PUT"])
        def update_log():
            data = request.get_json()
            
            log_id = data.get("id")
            new_date = data.get("new_date")
            new_title = data.get("new_title")
            new_entry = data.get("new_entry")
            new_mood = data.get("new_mood")

            if not log_id:
                return{"Error": "Log ID is required."}, 400
            
            # holder for information user gives
            updates = []
            params = []

            # depending on what information user gives, extend the query by adding these:
            if new_date:
                updates.append("log_date = %s")
                params.append(new_date)
            if new_title:
                updates.append("log_title = %s")
                params.append(new_title)
            if new_entry:
                updates.append("log_text = %s")
                params.append(new_entry)
            if new_mood is not None:
                updates.append("mood = %s")
                params.append(new_mood)
            if not updates:
                return{"Error": "No fields to update"}, 400

            #base query
            query = f"UPDATE bh_diary SET {','.join(updates)} WHERE log_id = %s"
            # add extra queries depending on info user gives
            params.append(log_id)

            try:
                db.db_query(query, params)
                return{"Message": "Diary entry updates successfully!"}, 200
            except Exception as e:
                return{"Error": str(e)}, 500

        # endpoint for deleting existing diary entry logs
        @self.app.route("/deleteentry", methods=["POST"])
        def delete_log():
            data = request.get_json()
            log_id = data.get("log_id")

            if not log_id:
                return jsonify({"Error": "Log_ID is required"}), 400
            
            try:
                log_id = int(log_id)
                query = "DELETE FROM bh_diary WHERE log_id = %s"
                db.db_query(query, (log_id,))
                return jsonify({"Message": f"Entry with log ID {log_id} deleted successfully!"})
            except Exception as e:
                return jsonify({"Error": f"Could not delete log: {e}"}), 500
            
    def run(self):
        self.app.run(debug=True)

if __name__ == "__main__":
    app = BrightHavenDiaryAPI()
    app.run()

