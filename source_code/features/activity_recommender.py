from core_services.api_connections import BoredAPIClient
from config.db_utils import save_activity, get_user_activities


class ActivityRecommender:
    """
    Handles mood → activity suggestions and saving/viewing activity history.
    """

    def __init__(self):
        self.api = BoredAPIClient()

    def suggest_for_mood(self, rating: int) -> dict:
        """
        Map mood rating → activity category → API call.

        Valid ratings: 1–10

        1–4  -> relaxation
        5–7  -> recreational
        8–10 -> social

        Raises:
            ValueError: if rating is not an integer in [1, 10].
        """
        # --- validation ---
        if not isinstance(rating, int):
            raise ValueError("Mood rating must be an integer between 1 and 10.")
        if rating < 1 or rating > 10:
            raise ValueError("Mood rating must be between 1 and 10.")

        # --- mapping logic ---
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

        # use the db_utils helper function (matches Asmat’s SQL schema)
        save_activity(
            user_id=user_id,
            activity_type=act_type,
            activity=act,
            favourite=favourite,
        )

    def view_saved(self, user_id: int):
        """
        Return all saved activities for a given user.
        """
        return get_user_activities(user_id)



