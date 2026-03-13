def evaluate_answer(answer):

    if len(answer) > 20:
        return 10
    elif len(answer) > 10:
        return 7
    else:
        return 4