import streamlit as st
from recipe_api import find_recipes
from recommendation import rank_recipes

st.title("🧑‍🍳 Personalized Recipe Generator")

# 1. GATHER USER INPUTS (The UI part of the profile)
st.sidebar.header("Your Profile")
diet_choice = st.sidebar.selectbox("Dietary Preference", ["None", "Vegetarian", "Vegan", "Gluten Free"])
allergies_input = st.sidebar.text_input("Allergies (comma separated, e.g., peanut, dairy)")
cuisine_input = st.sidebar.text_input("Favorite Cuisines (e.g., Italian, Mexican)")

# 2. DEFINE THE USER PROFILE DICTIONARY
# We build the dictionary right here based on what the user just typed/selected
user_profile = {
    "diet": diet_choice.lower() if diet_choice != "None" else None,
    "intolerances": [a.strip().lower() for a in allergies_input.split(',')] if allergies_input else [],
    "favorite_cuisines": [c.strip().lower() for c in cuisine_input.split(',')] if cuisine_input else []
}

# Main Area for Ingredients
ingredients_input = st.text_input("What's in your fridge? (comma separated)")

if st.button("Find Recipes"):
    if ingredients_input:
        ingredients_list = [i.strip() for i in ingredients_input.split(',')]
        
        with st.spinner("Finding the perfect meals..."):
            # Fetch raw recipes based on ingredients
            raw_recipes = find_recipes(ingredients_list)
            
            # 3. PASS THE PROFILE TO YOUR ENGINE
            # Hand the dictionary over to your recommendation logic
            best_recipes = rank_recipes(raw_recipes, user_profile)
            
            # Display Results...
            for recipe in best_recipes:
                st.subheader(recipe['title'])
                st.write(f"Recommendation Score: {recipe.get('recommendation_score', 0)}")
                st.write("---")
    else:
        st.warning("Please enter some ingredients first!")