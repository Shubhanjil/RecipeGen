import requests
import os
from dotenv import load_dotenv

# 1. Load the variables from the .env file
load_dotenv()

# 2. Fetch the API key securely
API_KEY = os.getenv('SPOONACULAR_API_KEY')
BASE_URL = 'https://api.spoonacular.com/recipes/findByIngredients'

def find_recipes(ingredients_list):
    # Add a safety check
    if not API_KEY:
        raise ValueError("API Key not found. Please check your .env file.")

    ingredients_string = ','.join(ingredients_list)
    params = {
        'ingredients': ingredients_string,
        'number': 10,
        'ranking': 2,
        'apiKey': API_KEY
    }
    
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return []