import random

class fruitQuiz():
    def __init__(self):

        self.fruits={'apple':'red',
                    'watermelon':'green',
                    'orange':'orange',
                    'banana':'yellow'}     
        
    def quiz (self):
        while(True):

            fruit,colour=random.choice(list(self.fruits.items()))
            
            print('what is the colour of {}'.format(fruit))
            user_ans=input()

            if(user_ans.lower()==colour):
                print('correct')
            else:
                print('incorrect')

            option=int(input('if you want to play again type 0 or esle type 1:'))
            if(option):
                break
        



print('welcome to fruit quiz')
fq=fruitQuiz()
fq.quiz()
        

        