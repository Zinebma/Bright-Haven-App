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
        url = "http://127.0.0.1:5000/brighthavendiary"
        try:
            # getting request from sql db flask app
            response = requests.get(url)
            data = response.json()
            
            # format of info to show
            print("\n~~ Here are all your logs so far!~~ \n")
            print(f"~" * 100)
            for log in data:
                print(f"Log ID: {log[0]}")
                print(f"Date:\n  {log[1]}")
                print(f"Title:\n  {log[2]}")
                print(f"Entry:\n  {log[3]}")
                print(f"~" * 100)

        # if there are issues with connecting to the sql db (app.py needs to be run first)
        except Exception as e:
            print("Unable to reach the BrightHaven server, please try again.")
            print(e)
        
        # gives user opportunity to get back to menu
        self.back_to_menu()

    # function to show logs from a specific month and year
    def view_specific_logs(self):
        # user to input what month / year to see logs from
        year =  int(input("Please enter the year (YYYY): "))
        month = int(input("Please enter the month (1-12): "))

        # getting request sql db flask app
        url = f"http://127.0.0.1:5000/brighthavendiary/{year}/{month}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if not data: # if there is no logs from the selected month/year
                print(f"No logs found for {month}/{year}.")
                self.back_to_menu()
            
            # format of info to show
            print(f"Grabbing your diary entries from {month}/{year}...")
            print(f"\n~~~~ Diary Entries for {month}/{year} ~~~~ \n")
            print(f"~" * 100)
            for log in data:
                print(f"Log ID: {log[0]}")
                print(f"Date:\n {log[1]}")
                print(f"Title:\n {log[2]}")
                print(f"Entry:\n {log[3]}")
                print(f"~" * 100)
        
        except Exception as e:
            print("Unable to reach the BrightHaven server, please try again.")
            print(e)

        self.back_to_menu()

    # function to add a new diary log
    def add_diary_log(self):
        try: 
            # getting info from user
            date = input("Is your new entry about today? (Y/N): ").lower()
            if date == "y":
                date = ""
            elif date == "n":
                date = input("Please enter the date (YYYY-MM-DD e.g. 2025-1-1): ")

            title = input("What's the title of your new entry?: ")
            entry = input("Write about your day here!:\n")

            # keyword trigger system
            alerts = self.trigger_system.keyword_triggers(entry)
            if alerts:
                print("\n" + "~" * 80)
                print("\n Support suggestions based on your entry: \n")
                for alert in alerts:
                    print(f"- {alert}")
                print("\n" + "~" * 80 + "\n")

            #sending info to flask app to send to sql db
            new_entry = {
                "date": date,
                "title": title,
                "entry": entry
            }

            url = "http://127.0.0.1:5000/addentry"
            response = requests.post(url, json=new_entry)

            if response.status_code == 200:
                print("Entry saved successfully!")
            else:
                print("Error: Failed to add entry. Please try again.")

        except requests.exceptions.RequestException as e:
            print("Unable to reach the BrightHaven server and add your new entry, please try again.")
            print(e)

        self.back_to_menu()

    # function for user to update existing logs
    def update_diary_log(self):
        try:
            # getting new info from user
            log_id = input("Enter the ID of the entry you want to update: ")
            update_date = input("Enter the NEW date (YYYY-MM-DD) or press Enter to skip: ")
            update_title = input("Enter the NEW title or press Enter to skip: ")
            update_entry = input("Enter the NEW entry text or press Enter to skip: ")

            # Only sending off info to change
            updated_log = {"id": log_id}

            if update_date:
                updated_log["new_date"] = update_date
            if update_title:
                updated_log["new_title"] = update_title
            if update_entry:
                updated_log["new_entry"] = update_entry

            # keyword trigger system
            all_text_in_updated = ""

            if update_title:
                all_text_in_updated += " " + update_title
            if update_entry:
                all_text_in_updated += " " + update_entry
            
            if all_text_in_updated.strip():
                alerts = self.trigger_system.keyword_triggers(all_text_in_updated)
                if alerts:
                    print("\n" + "~" * 80)
                    print("\n Support suggestions based on your entry: \n")
                    for alert in alerts:
                        print(f"- {alert}")
                    print("\n" + "~" * 80 + "\n")

            # sending request over
            url = "http://127.0.0.1:5000/updateentry"
            response = requests.put(url, json=updated_log)

            if response.status_code == 200:
                print("Successfully updated!")
                print(response.json())
            else:
                print("Error:")
                print(response.json())
        except Exception as e:
            print("Unable to reach the BrightHaven server and update your entry, please try again.")
            print(e)

        self.back_to_menu()

    # function for user to delete existing diary logs
    def delete_diary_log(self):
        try: 
            # autentication / making sure user wants to delete
            log_id = int(input("Enter the ID of the log you want to delete: "))
            confirm = input(f"Are you sure you want to delete log {log_id}? You will not be able to restore it. (y/n): ").lower()
            if confirm == "n":
                print("Deletion cancelled! Your log is safe :)")
                return
            
            # sending over request
            url = "http://127.0.0.1:5000/deleteentry"
            response = requests.post(url, json={"log_id": log_id})

            if response.status_code == 200:
                print("Successfully deleted!")
                print(response.json())
            else:
                print("Error deleting log: ")
                print(response.json())
        except Exception as e:
            print("Unable to reach the BrightHaven server and delete your entry, please try again.")
            print(e)

        self.back_to_menu()

    # function that brings all functions together for user interaction
    def diary_menu(self):
        # menu 
        print("~~ Welcome to your BrightHaven Diary! ~~")
        print("What would you like to do today?\n")
        print(" 1 - View My Diary")
        print(" 2 - Make a new diary entry")
        print(" 3 - Update a diary entry")
        print(" 4 - Delete a diary entry")
        choice = input("\nEnter the number here: ")

        # inbuilt function for viewing diary menu(2 options - view all logs/view specific)
        def view_diary_menu():
            print("\nWhat would you like to view?")
            print(" 1 - View all logs")
            print(" 2 - View a month")
            view_choice = input("\nEnter the number here: ")
            if view_choice == "1":
                self.view_all_diary_logs()
            elif view_choice == "2":
                self.view_specific_logs()
            else: 
                print("I don't recognise your response :(")
                print("Please choose a number from the list!")
                view_diary_menu()
        
        # linking all functions made previously with each choice
        if choice == "1":
            view_diary_menu()
        elif choice == "2":
            self.add_diary_log()
        elif choice == "3":
            self.update_diary_log()
        elif choice == "4":
            self.delete_diary_log()
        else: # in case users don't type a specific number, opportunity to return to menu
            print("I don't recognise your response :(")
            print("Please choose a number from the list!")
            self.diary_menu()

    # function used in other functions to restart and return to main menu
    def back_to_menu(self):
        confirm = input("Would you like to go back to the main menu? (y/n): ").lower()
        if confirm == "y":
            self.diary_menu()
        elif confirm == "n":
            print("Okay, Goodbye! Have a good day and remember to stay positive <3 :)")
        else:
            print("I don't recognise that response, please choose try again and choose Y/N")
            self.back_to_menu()

if __name__ == "__main__":
    app = DiaryApp()
    app.diary_menu()