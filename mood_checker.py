
import random

def get_mood_and_sentence(mood, level):
    mood_responses = {
        "happy": {
            "easy": "It's great to see you happy! Keep shining.",
            "medium": "Happiness is a journey, not a destination. Enjoy the ride!",
            "hard": "The secret of being happy is accepting where you are in life and making the most out of every day.",
            "ultimate": "Happiness is not something ready made. It comes from your own actions."
        },
        "sad": {
            "easy": "I'm sorry to hear that you're sad. I hope things get better soon.",
            "medium": "It's okay to be sad sometimes. Remember that tough times don't last, but tough people do.",
            "hard": "The greater your capacity to feel sorrow, the greater your capacity to feel joy.",
            "ultimate": "Out of suffering have emerged the strongest souls; the most massive characters are seared with scars."
        },
        "angry": {
            "easy": "It's understandable to feel angry. Take a deep breath.",
            "medium": "For every minute you remain angry, you give up sixty seconds of peace of mind.",
            "hard": "Anger is an acid that can do more harm to the vessel in which it is stored than to anything on which it is poured.",
            "ultimate": "The best fighter is never angry."
        },
        "excited": {
            "easy": "That's exciting! I hope you have a great time.",
            "medium": "Embrace the excitement! Great things are coming.",
            "hard": "The excitement of learning separates youth from old age. As long as you're learning you're not old.",
            "ultimate": "An individual's level of success is determined by their level of excitement."
        },
        "neutral": {
            "easy": "Sometimes, feeling neutral is a good thing. It's a calm state.",
            "medium": "A neutral state of mind is a powerful state of mind.",
            "hard": "The objective of a man is to be neutral in his judgments and decisions.",
            "ultimate": "Neutrality helps the oppressor, never the victim. Silence encourages the tormentor, never the tormented."
        }
    }
    return mood_responses.get(mood, mood_responses["neutral"]).get(level, "Keep going!")

def guess_mood(sentence):
    sentence = sentence.lower()
    if "happy" in sentence or "joy" in sentence or "excited" in sentence:
        return "happy"
    elif "sad" in sentence or "down" in sentence or "depressed" in sentence:
        return "sad"
    elif "angry" in sentence or "mad" in sentence or "furious" in sentence:
        return "angry"
    else:
        return "neutral"

def main():
    input_count = 0
    difficulty = "easy"
    feedback = []

    while True:
        print(f"\nCurrent Difficulty: {difficulty.capitalize()}")
        print(f"Inputs so far: {input_count}")
        user_input = input("How are you feeling? (or type 'change level', 'feedback', or 'quit'): ")

        if user_input.lower() == 'quit':
            break
        
        if user_input.lower() == 'change level':
            new_level = input("Enter new difficulty (easy, medium, hard, ultimate): ").lower()
            if new_level in ["easy", "medium", "hard", "ultimate"]:
                difficulty = new_level
                print(f"Difficulty changed to {difficulty.capitalize()}")
            else:
                print("Invalid difficulty level.")
            continue

        if user_input.lower() == 'feedback':
            feedback_text = input("Please provide your feedback: ")
            feedback.append(feedback_text)
            print("Thank you for your feedback!")
            continue

        input_count += 1
        
        mood = guess_mood(user_input)
        
        if len(user_input.split()) > 1:
            print(f"I think you are feeling {mood}.")
            correct = input("Was I correct? (yes/no): ").lower()
            if correct != 'yes':
                mood = input("My apologies. What is your current mood? ").lower()

        motivational_sentence = get_mood_and_sentence(mood, difficulty)
        print(f"You seem to be feeling {mood}. {motivational_sentence}")

if __name__ == "__main__":
    main()
