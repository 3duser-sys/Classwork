from groq import generate_response

def get_essay_details():
    print("AI WRITING ASSISTANT!")
    topic = input("What is the topic of your essay?").strip()
    essay_type = input("What type of essay is this? (e.g., argumentative, expository, narrative): ").strip()
    lengths = ["300 words", "900 words", "1200 words", "2000 words"]
    print("Select essay word count:")
    for i, l in enumerate(lengths, 1): print(f"{i}) {l}")
    try:
        idx = int(input("> ").strip())
        length = lengths[idx - 1] if 1 <= idx <= len(lengths) else "300 words"
    except ValueError:
        length = "300 words"
    target_audience = input("Target audience: ").strip()
    return {"topic": topic, "essay_type": essay_type, "length": length, "target_audience": target_audience}

def generate_essay_content(details):
    try:
        temp = float(input("Enter a temperature value: ").strip())
        if not (0.0 <= temp <= 1.0): raise ValueError
    except ValueError:
        print("srsly, You cant even enter a valid temperature! T_T I guess ill have to do it myself...")
        print("\nUsing 0.3 (low creativity, more reliable)")
        temp = 0.3  # Default temperature value

    intro_p = f"Write an introduction for a {details['length']} {details['essay_type']} essay on the topic of {details['topic']} targeted at {details['target_audience']}."
    intro = generate_response(intro_p, temperature=temp, max_tokens=1024)
    print("\nGENERATED INTRODUCTION:\n")
    print(intro)

    print("\n Would you like the body writte as a full draft or step by step? ")
    print("1) Full draft\n2) Step by step")
    choice = input("> ").strip()

    if choice == "1":
        body_p = f"Write a full body for an essay on {details['topic']} with the stance of {details['target_audience']}."
        body = generate_response(body_p, temperature=temp, max_tokens=1024)
        print("\nGENERATED BODY:\n")
        print(body)
    else:
        step_p = f"Write a step-by-step outline for an essay on {details['topic']} with the stance of {details['target_audience']}."
        body_step = generate_response(step_p, temperature=temp, max_tokens=1024)
        print("\nGENERATED STEP-BY-STEP OUTLINE:\n")
        print(body_step)

    concl_p = f"Write a conclusion for a {details['length']} {details['essay_type']} essay on the topic of {details['topic']} targeted at {details['target_audience']}."
    concl = generate_response(concl_p, temperature=temp, max_tokens=1024)
    print("\nGENERATED CONCLUSION:\n")
    print(concl)

def feedback_and_refinement():
    try:
        rating = int(input("Please rate the generated essay (1-5): ").strip())
        if rating < 1 or rating > 5: raise ValueError
    except ValueError:
        print("Invalid rating. Please enter a number between 1 and 5.")
        rating = 3
    if rating !=5:
        feedback = input("Provide feedback (tone, structure, etc.): ").strip()
        print(f"\nFeedback received: {feedback}")
    else:
        print("\nThank you! That means im not SOOO bad, right? *v*")

def run_activity():
    print("\n--- AI WRITING ASSISTANT ---")
    details = get_essay_details()
    if not details['topic'] or not details['essay_type']:
        print("Topic and essay type are required. Exiting.")
        return
    generate_essay_content(details)
    feedback_and_refinement()

if __name__ == "__main__":
    run_activity()