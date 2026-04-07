import requests

# KEYWORD TRIGGER SYSTEM

class KeywordTrigger:
    def __init__(self):
        # dictionary of keyword triggers, and notifications / resources to support
        self.triggers = {
            ("depressed", "sad", "down", "depression"): {
                "support": "If you're feeling depressed and need someone to talk to, what about contacting Samaritans at 116 123 (UK)?"
            },
            ("anxious", "nervous", "stressed"): {
                "support": "I'm sorry that your feeling that way, take things one step at a time! Text 'SHOUT' to 85258 for free support!"
            },
            ("self-harm", "hurt myself", "suicidal", "suicide"): {
                "support": "If you're thinking of self-harm, PLEASE REACH OUT TO SOMEONE! Contact Samaritans at 116 123 / NHS at 111 / Silence of Suicide at 0808 115 1505 ! You are not alone, and do not give up <3"
            }
        }

    # function that detects keyword triggers in text and show respective support notification
    def keyword_triggers(self, entry_text: str):
        entry_text = entry_text.lower()
        triggered_messages = []

        for keywords, info in self.triggers.items():
            for word in keywords:
                if word in entry_text:
                    message = info["support"]
                    if message not in triggered_messages:
                        triggered_messages.append(message)
                    break

        return triggered_messages


# DIARY LOG SYSTEM ADDING/UPDATING/VIEWING DIARY LOGS

class DiaryApp:
    def __init__(self):
        self.trigger_system = KeywordTrigger()

    # function to view all diary logs created
    def view_all_diary_logs(self):
        url = f"http://127.0.0.1:5000/brighthavendiary"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return {
                "success": True,
                "data": response.json()
            }
        except Exception as e:
            return {
                "success": False,
                "error": "Unable to reach the BrightHaven server.",
                "details": str(e)
            }

    # function to show logs from a specific month and year
    def view_specific_logs(self, year: int, month: int):
        url = f"http://127.0.0.1:5000/brighthavendiary/{year}/{month}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return {
                "success": True,
                "data": response.json()
            }
        except Exception as e:
            return {
                "success": False,
                "error": "Unable to reach the BrightHaven server.",
                "details": str(e)
            }

    # function to add a new diary log
    def add_diary_log(self, user_id: int, date: str, title: str, entry: str, mood: int = None):
        # keyword trigger system
        alerts = self.trigger_system.keyword_triggers(entry)

        new_entry = {
            "user_id": user_id,
            "date": date,
            "title": title,
            "entry": entry,
            "mood" : mood
        }

        if mood is None:
            new_entry.pop("mood")

        url = f"http://127.0.0.1:5000/addentry"
        try:
            response = requests.post(url, json=new_entry)

            if response.status_code == 200:
                return {
                    "success": True,
                    "alerts": alerts
                }
            else:
                return {
                    "success": False,
                    "error": "Failed to add entry.",
                    "alerts": alerts
                }

        except Exception as e:
            return {
                "success": False,
                "error": "Unable to reach the BrightHaven server.",
                "details": str(e),
                "alerts": alerts
            }

    # function for user to update existing logs
    def update_diary_log(self,log_id,update_date=None,update_title=None,update_entry=None,update_mood=None):

        updated_log = {"id": log_id}
        all_text_in_updated = ""

        if update_date:
            updated_log["new_date"] = update_date
        if update_title:
            updated_log["new_title"] = update_title
            all_text_in_updated += " " + update_title
        if update_entry:
            updated_log["new_entry"] = update_entry
            all_text_in_updated += " " + update_entry
        if update_mood is not None:
            updated_log["new_mood"] = update_mood

        # keyword trigger system 
        alerts = []
        if all_text_in_updated.strip():
            alerts = self.trigger_system.keyword_triggers(all_text_in_updated)

        url = f"http://127.0.0.1:5000/updateentry"
        try:
            response = requests.put(url, json=updated_log)

            if response.status_code == 200:
                return {
                    "success": True,
                    "alerts": alerts,
                    "data": response.json()
                }
            else:
                return {
                    "success": False,
                    "alerts": alerts,
                    "data": response.json()
                }

        except Exception as e:
            return {
                "success": False,
                "error": "Unable to reach the BrightHaven server.",
                "details": str(e),
                "alerts": alerts
            }

    # function for user to delete existing diary logs
    def delete_diary_log(self, log_id: int):
        url = f"http://127.0.0.1:5000/deleteentry"
        try:
            response = requests.post(url, json={"log_id": log_id})

            return {
                "success": response.status_code == 200,
                "data": response.json()
            }

        except Exception as e:
            return {
                "success": False,
                "error": "Unable to reach the BrightHaven server.",
                "details": str(e)
            }