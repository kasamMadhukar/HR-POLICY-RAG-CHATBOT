from pipeline import ask, build_hr_assistant
def main():
    print("building the hr policy assistant")
    agent=build_hr_assistant()
    print("Assistant ready\n")

    demo_question=["how many paid annual  leave days do i get?","what is the notic period during probation"]


    for question in demo_question:
        print("question:",question)
        answer=ask(agent,question)
        print("Answer:",answer)
        print()

if __name__=="__main__":
    main()
      