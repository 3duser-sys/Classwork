#from hf import generate_response
from groq import generate_response
import time

def run_activity():
    print("ZERO shot, ONE shot, FEW shot Leaarning Activity")
    category = input("Enter a category (e.g., 'technology', 'sports', 'history'): ").strip()
    item = input(f"Enter a specific {category} to classify: ").strip()

    if not category or not item:
        print("Category and item cannot be empty. Please try again.")
        return

    zero_shot = f"Is '{item}' a {category}? Answer with 'yes' or 'no'."
    print("\n--- ZERO SHOT LEARNING ---")
    print(f"Response: {generate_response(zero_shot, temperature=0.3, max_tokens=1024)}")

    one_shot = f"""Example:
    Category: fruit
    Item: apple
    Answer: yes, apple is a fruit.
    Now, classify the following:
    Category: {category}
    Item: {item}
    Answer: """
    print("\n--- ONE SHOT LEARNING ---")
    print(f"Response: {generate_response(one_shot, temperature=0.3, max_tokens=1024)}")

    few_shot = f"""Example 1:
    Category: fruit
    Item: apple
    Answer: yes, apple is a fruit.
    Now you try:
    Category: {category}
    Item: {item}
    Answer: """
    print("\n--- FEW SHOT LEARNING ---")
    print(f"Response: {generate_response(few_shot, temperature=0.3, max_tokens=1024)}")
    creative_prompt = f"""Write a one-sentence story about the given word.
    
    Example 1: Word: moon
    Story: The moon shone brightly over the quiet village, casting long shadows on the cobblestone streets.
    
    Now you try:
    Word: {item}
    Story:"""
    print("\n--- CREATIVE PROMPT ---")
    print(f"Response: {generate_response(creative_prompt, temperature=0.7, max_tokens=1024)}")
    print("\n--- REFLECTION ---")
    print("1. How did the responses differ between zero-shot, one, and few shot?")
    print("2. Which approach provided the most accurate classification? Why?")
    print("3. How did the examples influence the model's output?")

if __name__ == "__main__":
    run_activity()

