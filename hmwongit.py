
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
        print("Using 0.3 (low creativity, more reliable)")
        temp = 0.3

    style = input("Select writing style (formal or conversational): ").strip().lower()
    if style not in ["formal", "conversational"]:
        style = "formal"

    intro_p = f"Write an engaging introduction for a {details['length']} {details['essay_type']} essay on {details['topic']} targeted at {details['target_audience']}. Use a {style} writing style and include an interesting hook."
    intro = generate_response(intro_p, temperature=temp, max_tokens=1024)
    print("\nGENERATED INTRODUCTION:\n")
    print(intro)

    print("\nWould you like the body written as a full draft or step by step?")
    print("1) Full draft\n2) Step by step")
    choice = input("> ").strip()

    if choice == "1":
        body_p = f"Write a complete, well-structured body for a {details['essay_type']} essay on {details['topic']}. Target audience: {details['target_audience']}. Use clear, shorter paragraphs, develop every main point, and maintain a {style} writing style."
        body = generate_response(body_p, temperature=temp, max_tokens=2048)
        print("\nGENERATED BODY:\n")
        print(body)
    else:
        body_p = f"Write a detailed step-by-step outline for the body of a {details['essay_type']} essay on {details['topic']} for {details['target_audience']}. Use a {style} writing style."
        body = generate_response(body_p, temperature=temp, max_tokens=2048)
        print("\nGENERATED STEP-BY-STEP OUTLINE:\n")
        print(body)

    concl_p = f"Write a strong, impactful conclusion for a {details['length']} {details['essay_type']} essay on {details['topic']} targeted at {details['target_audience']}. Use a {style} writing style, reinforce the main points, and end memorably."
    concl = generate_response(concl_p, temperature=temp, max_tokens=1024)
    print("\nGENERATED CONCLUSION:\n")
    print(concl)

    essay = f"{intro}\n\n{body}\n\n{concl}"

    refine_p = f"Review and refine this complete essay. Improve the introduction hook, body organization, paragraph clarity, transitions, supporting points, and conclusion. Maintain a {style} style suitable for {details['target_audience']}. Preserve the original meaning and return the complete improved essay.\n\n{essay}"
    refined = generate_response(refine_p, temperature=0.3, max_tokens=4096)

    print("\nREFINED ESSAY:\n")
    print(refined)

    feedback_p = f"Evaluate this essay's structure, tone, and content. Explain how its clarity and effectiveness could be improved. Give specific, constructive recommendations.\n\n{refined}"
    feedback = generate_response(feedback_p, temperature=0.3, max_tokens=2048)

    print("\nESSAY FEEDBACK:\n")
    print(feedback)

    with open("feedback.txt", "w", encoding="utf-8") as file:
        file.write(feedback)

def feedback_and_refinement():
    try:
        rating = int(input("Please rate the generated essay (1-5): ").strip())
        if rating < 1 or rating > 5: raise ValueError
    except ValueError:
        print("Invalid rating. Please enter a number between 1 and 5.")
        rating = 3
    if rating != 5:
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
