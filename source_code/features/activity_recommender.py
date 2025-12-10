from core_services.api_connections import BoredAPIClient
from core_services.db_connector import Database

class ActivityRecommender:

    def __init__(self):
        self.api = BoredAPIClient()
        self.db = Database()

    def suggest_for_mood(self, rating: int) -> dict:
        """ Map mood rating → activity category → API call """
        if rating <= 4:
            category = "relaxation"
        elif rating <= 7:
            category = "recreational"
        else:
            category = "social"

        activity = self.api.get_by_type(category)

        if "activity" not in activity:
            activity = self.api.get_random()

        return activity

    def save_activity(self, user_id: int, mood_rating: int, activity: dict, favourite=False):
        """ Save to SQL via central Database model """

        act = activity.get("activity", "Unspecified activity")
        act_type = activity.get("type", "unknown")

        self.db.save_activity(
            user_id=user_id,
            mood_rating=mood_rating,
            activity=act,
            activity_type=act_type,
            favourite=favourite
        )

    def view_saved(self, user_id: int):
        return self.db.get_user_activities(user_id)
