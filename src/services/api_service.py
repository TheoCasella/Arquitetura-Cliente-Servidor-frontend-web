import requests

# URL do seu backend FastAPI (local por enquanto)
BASE_URL = "http://127.0.0.1:8000/api"

class ApiService:
    @staticmethod
    def get_books(search_term=""):
        try:
            response = requests.get(f"{BASE_URL}/books", params={"search": search_term})
            return response.json()
        except Exception as e:
            return []

    @staticmethod
    def toggle_favorite(book_id):
        try:
            requests.patch(f"{BASE_URL}/books/{book_id}/favorite")
            return True
        except Exception as e:
            return False