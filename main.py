import time
score = 0
#dictionary to store both questions and answers as key,value pairs
questions = {'1.What is the full meaning of DBMS: ': 'DATABASE MANAGEMENT SYSTEM',
             '2.What is the full meaning of www: ': 'WORLD WIDE WEB',
             '3What is the full meaning of CRM: ': 'CUSTOMER RELATIONSHIP MANAGEMENT',
             '4.What is the native operating system(OS) of Apple Computers: ': 'MACOS',
             '5.A software that sits on top of the operating system is called: ': 'APPLICATION SOFTWARE'
             }
#list containing all the answers
answers = questions.values()
#list containing all the questions
questions = questions.keys()


#prints every question, takes user input, compares input to answer and updates score
for x in questions:
    print(x)
    ans = input('enter answer: ').upper()
    if ans in answers:
        score += 1
        print('you\'re correct')
    else:
        score += 0
        print('you\'re wrong')
    print('----------------------------------')
    time.sleep(1)



print(f'Quiz Complete')
print(f'your score is a {score} ')
if score == 5:
    print('WOWWW, PERFECT SCORE, YOU ROCK')
elif score == 4 or score == 3:
    print('You did well')
else: 
    print('At least you tried')
