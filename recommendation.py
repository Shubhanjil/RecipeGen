def rank_recipes(recipes, user_profile):
    ranked_recipes = []
    
    # Extract the user's preferences from the profile dictionary passed from app.py
    favorite_cuisines = user_profile.get("favorite_cuisines", [])
    
    for recipe in recipes:
        score = 0
        
        # Example 1: Penalize for missing ingredients
        missing_count = recipe.get('missedIngredientCount', 0)
        score -= (missing_count * 1) 
        
        # Example 2: USE THE PROFILE to add bonus points 
        # (Assuming the API returns a 'cuisines' list for the recipe)
        recipe_cuisines = [c.lower() for c in recipe.get('cuisines', [])]
        for fav_cuisine in favorite_cuisines:
            if fav_cuisine in recipe_cuisines:
                score += 5  # +5 points if it matches a favorite cuisine!
        
        recipe['recommendation_score'] = score
        ranked_recipes.append(recipe)
        
    ranked_recipes.sort(key=lambda x: x['recommendation_score'], reverse=True)
    return ranked_recipes