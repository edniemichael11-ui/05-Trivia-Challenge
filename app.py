import html
import os
import random
import time
import requests


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def get_questions(amount=5, difficulty="medium"):
    url = f"https://opentdb.com/api.php?amount={amount}&difficulty={difficulty}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print(f"Error fetching questions: {e}")
        return []

    if data.get("response_code") != 0:
        print("API did not return questions (possible rate limit). Try again shortly.")
        return []

    questions_list = []
    for item in data["results"]:
        question_data = {
            "category": html.unescape(item["category"]),
            "difficulty": html.unescape(item["difficulty"]),
            "type": item["type"],
            "question": html.unescape(item["question"]),
            "correct_answer": html.unescape(item["correct_answer"]).strip(),
            "incorrect_answers": [
                html.unescape(ans).strip() for ans in item["incorrect_answers"]
            ],
        }
        questions_list.append(question_data)
    return questions_list


def check_guess(q, options):
    while True:
        guess = input("\nGuess (number or answer): ").strip()
        if guess.isdigit():
            choice_idx = int(guess) - 1
            if 0 <= choice_idx < len(options):
                selected = options[choice_idx]
                break
            print(f"Please enter a number between 1 and {len(options)}.")
        elif guess:
            selected = guess
            break

    clear_screen()
    if selected.lower() == q["correct_answer"].lower():
        return True
    else:
        return False


def display_questions(questions_list):
    if not questions_list:
        return
    correct = 0
    incorrect = 0
    num = 1
    for index, q in enumerate(questions_list, start=1):
        clear_screen()
        print("============================")
        print("Trivia Challenge")
        print("============================")
        print(f"Question {index} of {len(questions_list)}")
        print(f"Category: {q['category']}")
        print(f"Difficulty: {q['difficulty'].capitalize()}")
        print(f"\n{q['question']}\n")
        options = q["incorrect_answers"] + [q["correct_answer"]]
        random.shuffle(options)
        for i, option in enumerate(options, start=1):
            print(f"  {i}. {option}")
        if check_guess(q, options):
            correct += 1
            print("Correct Answer!")
            print(f"Score: {correct}/ {num}")
            num +=1
        else:
            incorrect += 1
            print("Incorrect!")
            print(f"Correct Answer: {q['correct_answer']}")
            print(f"Score: {correct}/{num}")
            num +=1
        time.sleep(2)
    clear_screen()
    print("============================")
    print("Game Over!")
    print("============================")
    print(f"Total questions: {len(questions_list)} ")
    print(f"Correct Answers: {correct}")
    print(f"Incorrect Answers: {incorrect}")
    print(f"Score: {correct}/{len(questions_list)}")
    print(f"Percentage Score: {correct/len(questions_list)*100}%")
    print("\n Thanks you for playing Trviva Challenge!")
    print("=======================================")


def main():
    questions = get_questions()
    display_questions(questions)


if __name__ == "__main__":
    main()
