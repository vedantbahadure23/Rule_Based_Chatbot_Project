"""
Rule-Based Chatbot
"""

import re
from datetime import datetime


RULES = [
    {
        "intent": "greeting",
        "patterns": [
            r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b",
            r"\bhow are you\b",
        ],
        "responses": [
            "Hello! How can I help you today?",
            "Hi there! Ask me about Python, AI projects, or career preparation.",
            "I'm doing well, thank you! What would you like to discuss?"
        ],
    },
    {
        "intent": "python_learning",
        "patterns": [
            r"\bpython\b",
            r"\bfunction(s)?\b",
            r"\blist comprehension\b",
            r"\bexception handling\b",
            r"\bfile handling\b",
        ],
        "responses": [
            "Python tip: practise variables, conditions, loops, functions, lists, and dictionaries in that order.",
            "For Python functions, define reusable code with def, pass arguments, and return a result when needed.",
            "Try a small daily exercise: solve a problem, test it with different inputs, and explain your logic."
        ],
    },
    {
        "intent": "ai_project",
        "patterns": [
            r"\b(ai|artificial intelligence|machine learning|neural network|chatbot|project)\b",
            r"\b(dataset|training|model)\b",
        ],
        "responses": [
            "Project tip: define the goal, prepare your data, implement the solution, test it, and document the results.",
            "For a beginner AI project, explain the problem, tools, workflow, output, limitations, and what you learned.",
            "A rule-based chatbot matches user messages to patterns and returns a response. It does not learn like a machine-learning model."
        ],
    },
    {
        "intent": "career_preparation",
        "patterns": [
            r"\b(resume|cv|interview|job|internship|career)\b",
            r"\bself introduction\b",
        ],
        "responses": [
            "Interview tip: explain the problem, your approach, the tools you used, and the result in simple language.",
            "For your resume, list relevant skills and describe projects with action verbs and specific contributions.",
            "Practise a short self-introduction covering your background, skills, one project, and the role you want."
        ],
    },
    {
        "intent": "help",
        "patterns": [
            r"\b(help|what can you do|topics|options)\b",
        ],
        "responses": [
            "I can chat about greetings, Python learning, AI projects, and career preparation. Try: 'help with Python'."
        ],
    },
    {
        "intent": "goodbye",
        "patterns": [
            r"\b(bye|goodbye|exit|quit|see you)\b",
        ],
        "responses": [
            "Goodbye! Keep practising and good luck with your learning.",
            "See you next time. Have a great day!"
        ],
    },
]

FALLBACK_RESPONSES = [
    "Sorry, I didn't understand that. Try asking about Python, AI projects, or career preparation.",
    "I'm not sure how to answer that yet. Type 'help' to see the topics I support.",
    "Could you rephrase that? I work with simple keyword and pattern matching."
]


def normalize_text(message: str) -> str:
    message = message.lower().strip()
    message = re.sub(r"\s+", " ", message)
    return message


def detect_intent(message: str):
    normalized = normalize_text(message)
    for rule in RULES:
        for pattern in rule["patterns"]:
            if re.search(pattern, normalized, flags=re.IGNORECASE):
                return rule
    return None


def get_response(message: str) -> str:
    rule = detect_intent(message)
    if rule:
        # Simple deterministic choice keeps demo output predictable.
        return rule["responses"][0]
    return FALLBACK_RESPONSES[0]


def run_chatbot():
    print("=" * 54)
    print("       RULE-BASED CHATBOT")
    print("Topics: Python | AI Projects | Career Preparation")
    print("Type 'help' for topics or 'bye' to stop.")
    print("=" * 54)

    while True:
        try:
            user_message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye! Thanks for chatting.")
            break

        if not user_message:
            print("Bot: Please type a message so I can respond.")
            continue

        response = get_response(user_message)
        print(f"Bot: {response}")

        rule = detect_intent(user_message)
        if rule and rule["intent"] == "goodbye":
            break


if __name__ == "__main__":
    run_chatbot()
