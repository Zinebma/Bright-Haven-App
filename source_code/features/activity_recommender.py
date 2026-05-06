from core_services.api_connections import BoredAPIClient
from config.db_utils import save_activity, get_user_activities


class ActivityRecommender:
    """
    Handles mood-based activity suggestions and the saving/retrieval
    of activity history for a user.
    """

    def __init__(self):
        # Create one API client instance for use across recommender methods.
        self.api = BoredAPIClient()

    def suggest_for_mood(self, rating: int) -> dict:
        """
        Convert a mood rating into an activity category and request
        a matching activity suggestion from the API layer.

        Valid ratings: 1-10

        Mood band mapping:
        1-4   -> relaxation
        5-7   -> recreational
        8-10  -> social

        Returns:
            dict: activity data in the form:
                  {"activity": <text>, "type": <category>}

        Raises:
            ValueError: if rating is not an integer in the range 1-10.
        """
        # Check that the value passed into the method is an integer.
        if not isinstance(rating, int):
            raise ValueError("Mood rating must be an integer between 1 and 10.")

        # Check that the integer is within the accepted mood range.
        if rating < 1 or rating > 10:
            raise ValueError("Mood rating must be between 1 and 10.")

        # Map the mood score to one of the three activity categories
        # used by the Bright Haven recommender.
        if rating <= 4:
            category = "relaxation"
        elif rating <= 7:
            category = "recreational"
        else:
            category = "social"

        # Request an activity suggestion for the selected category.
        activity = self.api.get_by_type(category)

        # If the returned data is incomplete, fall back to a random
        # suggestion so the feature still returns something usable.
        if "activity" not in activity:
            activity = self.api.get_random()

        return activity

    def save_activity(self, user_id: int, activity: dict, favourite: bool = False) -> None:
        """
        Save a suggested activity to the database for a specific user.

        Stored fields:
        - user_id
        - activity_type
        - activity
        - favourite

        Args:
            user_id (int): ID of the logged-in user.
            activity (dict): activity dictionary returned by the recommender/API.
            favourite (bool, optional): whether the user marked the activity
                                        as a favourite. Defaults to False.
        """
        # Extract the activity text and type safely in case any key is missing.
        act = activity.get("activity", "Unspecified activity")
        act_type = activity.get("type", "unknown")

        # Save the activity using the shared database helper functions
        # defined in db_utils.
        save_activity(
            user_id=user_id,
            activity_type=act_type,
            activity=act,
            favourite=favourite,
        )

    def view_saved(self, user_id: int):
        """
        Return all saved activities linked to a given user.

        Args:
            user_id (int): ID of the logged-in user.

        Returns:
            list: saved activity records for that user.
        """
        return get_user_activities(user_id)
