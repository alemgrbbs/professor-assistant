import random

# Welcome the professor
print("Welcome to professor assistant version 1.0.")
name = input("Please Enter Your Name: ")
print("Hello Professor. " + name + ", I am here to help you create exams from a question bank.")

choice = input("Do you want me to help you create an exam (Yes to proceed | No to quit the program)? ")

# Keep creating exams while the answer is yes
while choice.lower() == "yes":
    path = input("Please Enter the Path to the Question Bank. ")

    # Read the question bank
    file = open(path, "r", encoding="utf-8")
    lines = file.read().splitlines()
    file.close()
    print("Yes, indeed the path you provided includes questions and answers.")

    # Pair each question with its answer
    pairs = []
    for i in range(0, len(lines) - 1, 2):
        pairs.append([lines[i], lines[i + 1]])

    number = int(input("How many question-answer pairs do you want to include in your exam? "))
    while number > len(pairs):
        number = int(input("The bank has only " + str(len(pairs)) + ". Enter a smaller number: "))

    exam_name = input("Where do you want to save your exam? ")

    # Select random questions and save them
    exam = open(exam_name, "w", encoding="utf-8")
    for i in range(number):
        index = random.randint(0, len(pairs) - 1)
        pair = pairs.pop(index)  # prevents repeated questions
        exam.write(pair[0] + "\n")
        exam.write(pair[1] + "\n")
    exam.close()

    print("Congratulations Professor " + name + ". Your exam is created and saved in " + exam_name + ".")
    choice = input("Do you want me to help you create another exam (Yes to proceed | No to quit the program)? ")

print("Thank you professor " + name + ". Have a good day!")