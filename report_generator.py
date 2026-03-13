def generate_report(candidate):

    print("\n------ Interview Result ------")

    print("Candidate:", candidate.name)
    print("Domain:", candidate.domain)
    print("Total Score:", candidate.score)

    if candidate.score >= 25:
        print("Result: Selected")
    else:
        print("Result: Not Selected")