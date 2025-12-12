from core_services.api_connections import BoredAPIClient
from core_services.db_connector import Database


class ActivityRecommender:
    """
    Handles mood → activity suggestions and saving/viewing activity history.
    """

    def __init__(self):
        self.api = BoredAPIClient()
        self.db = Database()

    def suggest_for_mood(self, rating: int) -> dict:
        """
        Map mood rating → activity category → API call.

        1–4  -> relaxation
        5–7  -> recreational
        8–10 -> social
        """
        if rating <= 4:
            category = "relaxation"
        elif rating <= 7:
            category = "recreational"
        else:
            category = "social"

        activity = self.api.get_by_type(category)

        # if the API response is weird, fall back to a simple random suggestion
        if "activity" not in activity:
            activity = self.api.get_random()

        return activity

    def save_activity(self, user_id: int, activity: dict, favourite: bool = False) -> None:
        """
        Save a recommended activity for a user.

        Data goes into the activity_recommender table:
        - user_id
        - activity_type
        - activity
        - favourite
        """
        act = activity.get("activity", "Unspecified activity")
        act_type = activity.get("type", "unknown")

        # match Asmat's schema: user_id, activity_type, activity, favourite
        self.db.save_activity(
            user_id=user_id,
            activity_type=act_type,
            activity=act,
            favourite=favourite,
        )

    def view_saved(self, user_id: int):
        """
        Return all saved activities for a given user.
        """
        return self.db.get_user_activities(user_id)


