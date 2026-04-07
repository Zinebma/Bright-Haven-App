import requests

class MotivationFeature:
    def __init__(self):
        self.filename = "favourite_quotes.txt"

    # function to save quotes to favourites
    def save_quote(self, quote):
        with open(self.filename, "a") as file:
            file.write(quote + "\n")
        print("Quote saved!")
        self.back_to_menu()

    # function to get random affirmation/motivational quotes
    def get_affirmations(self):
        # get request
        url = "https://www.affirmations.dev"
        response = requests.get(url)
        data = response.json()["affirmation"]
        quote = data

        print(quote + "!")

        #saving quote to favourites
        save = input("Do you want to save this quote? (y/n): ").lower()
        if save == "y":
            self.save_quote(quote)
        self.back_to_menu()

    # function to view favourite quotes
    def view_favourites(self):
        try:
            with open(self.filename, "r") as file:
                quotes = file.readlines()
                if quotes:
                    print("~~~ Your Favourite Quotes: ~~~")
                    for i, q in enumerate(quotes, 1):
                        print(f"{i}. {q.strip()}")
                else:
                    print("You have no saved quotes yet.")
        except FileNotFoundError:
            print("You have no saved quotes yet.")
        self.back_to_menu()

    # function that brings all functions into user interactive menu
    def motivation_feature_menu(self):
        # menu
        print("~~ Welcome to your motivational space! ~~ \n")
        print("Choose what you would like to do! \n")
        print(" 1 - Get a motivational quote!")
        print(" 2 - View saved motivational quotes!")
        choice = input("\nEnter the number here: ")

        # linking all functions with choices
        if choice == "1":
            self.get_affirmations()
        elif choice == "2":
            self.view_favourites()
        else: # in case users don't type a specific number, opportunity to return to menu
            print("I don't recognise your response :(")
            print("Please choose a number from the list!")
            self.motivation_feature_menu()

    # function to allow user to go back to menu
    def back_to_menu(self):
        confirm = input("Would you like to go back to the main menu? (y/n): ").lower()
        if confirm == "y":
            self.motivation_feature_menu()
        elif confirm == "n":
            print("Okay, Goodbye! Have a good day and remember to stay positive <3 :)")
        else:
            print("I don't recognise that response, please choose try again and choose Y/N")
            self.back_to_menu()


feature = MotivationFeature()
feature.motivation_feature_menu()