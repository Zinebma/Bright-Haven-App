import requests

class BoredAPIClient:
    BASE_URL = "https://www.boredapi.com/api/activity"

    def get_random(self):
        try:
            r = requests.get(self.BASE_URL, timeout=5)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass

        return {"activity": "Take a short walk and stretch.", "type": "relaxation"}

    def get_by_type(self, activity_type: str):
        try:
            r = requests.get(self.BASE_URL, params={"type": activity_type}, timeout=5)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass

        return {"activity": "Listen to your favourite song.", "type": "music"}
