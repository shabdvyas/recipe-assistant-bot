#!/usr/bin/env python3
"""Recipe Assistant Bot - suggests recipes from the ingredients you have."""
RECIPES = [
    {"name": "Veggie Fried Rice", "needs": {"rice", "vegetables", "egg", "soy sauce"},
     "time": "20 min", "steps": ["Cook the rice and let it cool.", "Stir-fry vegetables in a pan.", "Add rice, egg and soy sauce, and toss for 3 minutes."]},
    {"name": "Masala Pasta", "needs": {"pasta", "tomato", "onion", "cheese"},
     "time": "25 min", "steps": ["Boil the pasta until soft.", "Cook onion and tomato into a sauce.", "Mix in pasta and cheese, and serve hot."]},
    {"name": "Banana Pancakes", "needs": {"banana", "egg", "flour", "milk"},
     "time": "15 min", "steps": ["Mash the banana and mix with egg, flour and milk.", "Pour small rounds into a hot pan.", "Flip once golden and serve with honey."]},
    {"name": "Chickpea Salad", "needs": {"chickpea", "onion", "tomato", "lemon"},
     "time": "10 min", "steps": ["Rinse the chickpeas.", "Chop onion and tomato and mix them in.", "Squeeze lemon on top, add salt, and serve."]},
    {"name": "Cheese Sandwich", "needs": {"bread", "cheese", "butter", "tomato"},
     "time": "10 min", "steps": ["Butter the bread slices.", "Add cheese and tomato slices.", "Toast in a pan until the cheese melts."]},
]

def find_recipes(have):
    scored = []
    for recipe in RECIPES:
        missing = recipe["needs"] - have
        matched = len(recipe["needs"] & have)
        if matched:
            scored.append((matched, len(missing), recipe, missing))
    scored.sort(key=lambda item: (-item[0], item[1]))
    return scored

def main():
    print("=== Recipe Assistant Bot ===")
    print("Tell me what ingredients you have and I'll suggest a recipe.")
    print("Example: rice, vegetables, egg, soy sauce")
    print("Type 'quit' at any prompt to exit.\n")
    try:
        while True:
            raw = input("Your ingredients (comma-separated): ").strip().lower()
            if raw in ("quit", "exit", "bye"):
                print("Happy cooking!")
                break
            have = {item.strip() for item in raw.split(",") if item.strip()}
            if not have:
                print("Please list at least one ingredient.")
                continue
            results = find_recipes(have)
            if not results:
                print("No recipe matches those ingredients. Try rice, pasta, banana, chickpea, bread or egg.")
                continue
            print(f"\nFound {len(results)} matching recipe(s):")
            for matched, _missing_count, recipe, missing in results[:3]:
                print(f"\n{recipe['name']} ({recipe['time']}) - you have {matched}/{len(recipe['needs'])} ingredients")
                if missing:
                    print(f"  Missing: {', '.join(sorted(missing))}")
                else:
                    print("  You have everything!")
                for i, step in enumerate(recipe["steps"], 1):
                    print(f"  {i}. {step}")
            again = input("\nSearch again? (yes/no): ").strip().lower()
            if again not in ("yes", "y"):
                print("Happy cooking!")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nHappy cooking!")

if __name__ == "__main__":
    main()
