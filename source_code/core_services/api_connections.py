import requests


class BoredAPIClient:
    """
    simple client for the external activity suggestion API used in BrightHaven.
    This acts as our 'BoredAPI' to retrieve hobby / activity ideas.
    """
    BASE_URL = "https://bored-api.appbrewery.com/random"

    def get_random(self) -> dict:
        """
        Get a completely random activity.

        Returns a small dict with just:
        - activity: description string
        - type: category string (if available)

        Falls back to a simple local suggestion if the API call fails.
        """
        try:
            resp = requests.get(self.BASE_URL, timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                # Only keep the fields we actually care about in the project
                return {
                    "activity": data.get("activity", "Unspecified activity"),
                    "type": data.get("type", "unknown"),
                }
        except Exception:
            # if anything goes wrong, use a safe default
            pass

        # Fallback if the API fails or is unreachable
        return {
            "activity": "Take a short walk and stretch.",
            "type": "relaxation",
        }

    def get_by_type(self, activity_type: str) -> dict:
        """
        Get an activity 'for a given type'.

        The App Brewery API doesn't support real server-side filtering by type,
        so we still call the same /random endpoint but tag the result with
        the requested activity_type. This keeps the interface consistent with
        the rest of the BrightHaven code, which expects:
        - activity: description string
        - type: mood/category label (relaxation / recreational / social etc.)
        """
        try:
            resp = requests.get(self.BASE_URL, timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                return {
                    "activity": data.get("activity", "Unspecified activity"),
                    # override the type so it matches our mood category
                    "type": activity_type,
                }
        except Exception:
            # don't crash the app if the API is down
            pass

        # Fallback if the API/type lookup doesn't work
        return {
            "activity": "Listen to your favourite song.",
            "type": activity_type or "music",
        }


