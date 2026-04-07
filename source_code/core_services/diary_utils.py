import mysql.connector
from config.configure import HOST, USER, PASSWORD

# for any connection errors
class DBConnectionError(Exception):
    pass

# connections and interactions with sql db
class BrightHavenDB:
    def __init__(self, database_name="Bright_Haven"):
        self.database_name = database_name

    # connecting to db
    def _connect_to_brighthaven_db(self):
        return mysql.connector.connect(
            host=HOST,
            user=USER,
            password=PASSWORD,
            auth_plugin="mysql_native_password",
            database=self.database_name
    )

    # function to get info from all diary logs
    def get_all_logs(self, query, params=None):
        db_connection = None
        results = None

        try:
            db_connection = self._connect_to_brighthaven_db()
            cur = db_connection.cursor()
            # print("Connected to BrightHaven.")

            if params:
                cur.execute(query, params)
            else:
                cur.execute(query)
            results = cur.fetchall()
            cur.close()

        except Exception:
            raise DBConnectionError("Cannot connect to BrightHaven.")
        
        finally:
            if db_connection:
                db_connection.close()
                # print("BrightHaven connection closed.")
        return results
    
    # function to use in app.py for any sql interactions eg. adding/updating/deleting logs
    def db_query(self, query, params=None):
        db_connection = None

        try:
            db_connection = self._connect_to_brighthaven_db()
            cur = db_connection.cursor()
            # print("Connected to BrightHaven.")

            if params:
                cur.execute(query, params)
            else:
                cur.execute(query)
            db_connection.commit()
            # print("Query Executed Successfully.")
            cur.close()

        except Exception:
            raise DBConnectionError("Cannot connect to BrightHaven.")
        
        finally:
            if db_connection:
                db_connection.close()
                # print("Brighthaven connection closed.")

# testing the class
# if __name__ == "__main__":
#     db = BrightHavenDB()
#     try:
#         result = get_all_logs("SELECT * FROM bh_diary")
#         print(result)
#     except Exception:
#         raise DBConnectionError("Failed to retrtieve data from BrightHaven.")