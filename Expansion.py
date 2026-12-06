from RandomNumber import randomInt
from RandomLetter import randomLetter
from Question import Question

class Expansion(Question):
    def name():
        return "Expansion"

    def description():
        return "Expand each question"
    
    def generator(num_questions, low = -8, high = 8):
        questions = []
        printed_str = ""
        for i in range(num_questions):
            a, b, c = 0, 0, 0
            
            while True:
                val1 = randomInt(low, high)
                val2 = randomInt(low, high)
                val3 = randomInt(low, high)


                a = val1
                a_sign = "" if a > 0 else "-" 
                b = val2
                b_sign = " + " if b > 0 else " - " 
                c = val3
                c_sign = " + " if c > 0 else " - " 
                current_question = [a, b, c]
                if current_question not in questions and a != 0 and b != 0 and c != 0:
                    questions.append(current_question)
                    letter = randomLetter()
                    letter = randomLetter()
                    printed_str = printed_str + "\t" + str(i + 1) + ". \\( " + a_sign + str(abs(a) if abs(a) != 1 else "") + letter + "(" + str(b) + letter + c_sign + str(abs(c)) + ")\\) \\\\\n"
                    break
            
        return printed_str
