from question_engine import get_question
from evaluation_engine import evaluate_answer
from report_generator import generate_report

def start_interview(candidate):

    print("\nInterview Started for", candidate.name)
    print("------------------------------------")

    for i in range(3):

        question = get_question(candidate.domain)

        print("\nQuestion:", question)

        answer = input("Your Answer: ")

        score = evaluate_answer(answer)

        candidate.score += score
        candidate.answers.append(answer)

        print("Score for this answer:", score)

    generate_report(candidate)