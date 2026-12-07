questions = ("What is the capital of India?",
             "When did India win its first cricket world cup?",
             "What's the first element in the periodic table?",
             "What is the currency of India?")
options = (("a) New Delhi", "b) Mumbai", "c) Kolkata", "d) Chennai"),
           ("a) 1975", "b) 1983", "c) 1996", "d) 2003"),
           ("a) Helium", "b) Hydrogen", "c) Lithium", "d) Beryllium"),
           ("a) Rupee", "b) Dollar", "c) Euro", "d) Yen"))
answers = ("a", "b", "b", "a")

question_number = 0
score = 0

for question in questions:
    print(question)
    for option in options[question_number]:
        print(option)                      

    user_answer = input("Enter your answer: ").lower()   
    if user_answer == answers[question_number]: 
        score += 1
    else:
        print("Wrong Answer")    

    question_number += 1                   

print("Your score:", score, "/", len(questions))