from interview_engine import start_interview
from candidate import Candidate

def main():

    print("AI Interview & Assessment System")
    print("--------------------------------")

    name = input("Enter Candidate Name: ")
    domain = input("Enter Domain (Python / AI / Web): ")

    candidate = Candidate(name, domain)

    start_interview(candidate)

if __name__ == "__main__":
    main()