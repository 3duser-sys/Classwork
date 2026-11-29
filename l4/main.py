from hf import generate_response

def reinforce_learning_activity():
    print("\n--- REINFORCEMENT LEARNING ACTIVITY ---")
    prompt = input("Enter a prompt for the AI model (e.g. Describe the lion'): ").strip()
    if not prompt:
        print("Prompt cannot be empty. Please try again.")
        return

    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\nInitial Response: {initial_response}")

    try:
        rating = int(input("\nRate the response on a scale of 1 to 5 (1=poor,  5=excellent): ").strip())
        if rating < 1 or rating > 5:
            print("Invalid rating. USING 3!")
            rating = 3
    except ValueError:
        print("Invalid input. Using default rating of 3.")
        rating = 3

    feedback = input("Provide feedback for improvement: ").strip()
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"\nImproved Response: {improved_response}")

    print("\n--- REFLECTION ---")
    print("1. How did your feedback influence the improved response?")
    print("2. How does reinforcement learning help the model adapt to user preferences?")

def role_based_prompt_activity():
        print("\n--- ROLE-BASED PROMPT ACTIVITY ---")
        category = input("Enter a category (e.g., 'profession', 'animal', 'historical figure'): ").strip()
        item = input(f"Enter a specific {category} topic (e.g., 'photosynthesis' for science): ").strip()
        if not category or not item:
            print("Please fill in both fields to run the activity.")
            return
        teacher_prompt = f"You are a teacher. Explain {item} in simple terms"
        expert_prompt = f"You are an expert in {category}. Provide a detailed explanation of {item}. In a detailed technical manner."
        teacher_response = generate_response(teacher_prompt, temperature=0.3, max_tokens=1024)
        expert_response = generate_response(expert_prompt, temperature=0.3, max_tokens=1024)

        print(f"\n--- Teacher's Perspective ---\n{teacher_response}")
        print(f"\n--- Expert's Perspective ---\n{expert_response}")

        print("\n--- REFLECTION ---")
        print("1. How did the AI's response differ between the teacher's and expert's perspectives?")
        print("2. How can role-based prompts help tailor AI responses for different contexts?")

def run_activity():
    print("\nAI LEARNING ACTIVITY!!!!!! :3")
    print("First choose an activity to run:")
    print("1. Reinforcement Learning Activity")
    print("2. Role-Based Prompt Activity")
    choice = input("> ").strip()
    if choice == "1":
        reinforce_learning_activity()
    elif choice == "2":
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    run_activity()