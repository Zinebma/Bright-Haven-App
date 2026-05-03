![BrightHavenLogo](BrightHaven.png)

# Bright Haven
*A sanctuary for your mind.*

## Description
*Bright Haven* is a mood tracking application, created to support users’ mental health. The application allows users to enter their mood, using a **rating scale of 1-10** and allowing short comments. These entries are stored using MySQL databases.

The app also accepts a timestamp of the entry for later. Users can reflect on their mental health by using the **mood trends** function. This function allows users to view their moods over: the last 7 days, the last 30 days, and the last year (monthly averages). These trends can be viewed in a graphical format via matplotlib. Users will also be able to view historical entries in a non-graphical format.

Activity recommendations and motivational quotes can be provided to users upon request. Activities will be provided using calls to the BoredAPI web API, and motivation will be via affirmation web API. 

## Features
* Logging diary entries with a mood rating (1-10) and diary comment.
* Viewing of historical diary entries --> option to update and delete.
* Ability to view mood trends over different time periods.
* Able to get motivational quotes with the option to save the quotes.
* Able to get activity recommendations with the option to save them.
* Keyword triggering mental-health resources and helplines from diary entries.
* Clear medical disclaimer reminding users it’s not professional advice. 
* Automatic timestamping of all diary entries using datetime.

## Running the Project
**Set Up Database**
1. Navigate to the ‘source_code/core_services’ folder.
2. Open ‘Bright_Haven.sql’ in MySQL Workbench.
3. Run the ‘Bright_Haven.sql’ script to create the schema needed for the project.

**Set Up Database Configuration**
1. Navigate to ‘config/configure.py’ file. 
2. Fill out the ‘PASSWORD’ with your MySQL Workbench password.

**Running the Project Files**
1. Navigate to the ‘source_code/core_services’ folder.
2. Run ‘diary_app.py’ and leave this running, as this controls the Flask app.
3. Navigate to the ‘source_code/’ folder.
4. Run ‘main.py’ to run the GUI.

**Demo - Running fake data**

To demo all functionalities immediately (for the first time), you will need to insert fake data into the SQL database. This will allow you to demo functions that would otherwise take a large collection of data to use (e.g., plotting monthly averages).
A text file of fake data to insert has been provided in Demo_Data.txt. 

Steps to use:
* Copy this text into the SQL script, but do not run it yet. 
* Run the app as described above in **Running the Project**.
* You will need to register a user, as this will generate a user with the id of "1" --> this is **essential** to have before running the INSERT INTO SQL query.
* The INSERT INTO query can now be run as a user of id "1" now exists --> this will populate your database with data ready to be used.



## Project structure

```
Bright-Haven-App/
├─ .idea/                        # IDE config (PyCharm etc.)
├─ Bright-Haven-App.iml
├─ config/
│   └─ configure.py              # DB credentials (HOST, USER, PASSWORD)
│   └─ db_utils.py               # Shared DB helper functions (auth + activities)
│   └─ login.py                  # Login / registration helpers 
├─ logs/                         # Runtime / login logs
│   └─ user.log
|─ source_code/
│  ├─ core_services/
│  │  ├─ Bright_Haven.sql        # SQL schema for all Bright Haven tables
│  │  ├─ api_connections.py      # BoredAPI (and other API) connectors
│  │  ├─ diary_app.py            # Flask service for diary feature
│  │  └─ diary_utils.py          # Diary DB helper class (BrightHavenDB)
│  │  └─ tuple_to_dict_converter.py 
│  ├─ features/
│  │  ├─ activity_recommender.py # Mood → activity suggestions + save/view logic
│  │  ├─ diary_main.py           # Diary feature interaction helpers
│  │  └─ motivation_feature.py   # Motivation / support feature
│  ├─ system_features/
│  │  ├─ data_analysis.py        # Mood statistics + trend preparation
│  │  └─ data_visualisation.py   # Plotting mood graphs with matplotlib                  
│  ├─ main.py                    # Tkinter GUI entry point
|─ testing/
│     └─ unit_tests/
│        ├─ Bright_Haven_Test_Users.sql
│        ├─ test_data_analysis.py
│        ├─ test_data_visualisation.py
│        ├─ test_graphing_visuals.py
│        └─ test_login.py
├─ .gitignore
├─ README.md                      
└─ requirements.txt               # Python dependencies
```


## Database Schema
The application uses a MySQL database with the following tables:
* users → stores registered user credentials
* mood_logs → stores mood ratings, keywords and timestamps 
* bh_diary → stores diary entries linked to users
* activity_recommender → stores activity suggestions and favourites

Foreign key relationships are used to maintain integrity between users and related records.


## Testing
Unit tests are included in the testing directory. The tests cover authentication, mood logging, diary entries, data analysis, data visualisation, and activity recommendations.

You can find and run the test suite by navigating to the 'testing/unittests' folder.

Regression/end-to-end testing was completed manually.


## Config files
The file **'configure.py'** is required to provide the credentials needed to connect with the database --> it consists of a user, a host, and a password. 

All will be completed except for “Password” - you must fill this in using your MySQL Workbench password (as mentioned above in **Running The Project**)

## Dependencies
You will need Python3 and MySQL to run this project. 

Read the ‘requirements.txt’ file for library/module dependencies required for this project to run on your own machine. 

To install these libraries/packages, you will need pip itself installed. You can check if you have pip installed by running “pip –version” in the terminal. To install packages, run “pip install <package_name>”.

You may be able to use `pip install -r requirements.txt` by running it in the terminal (e.g., Powershell).




Portfolio evidence fork under my account.
