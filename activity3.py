import random
class Number:
    def __init__(self):
        self.num1=random.randint(1,50)
        self.num2=random.randint(1,50)
        l=["+","-","*"]
        self.operator=random.choice(l)
    def calculate_answer(self):
        if self.operator=="+":
            return(self.num1+self.num2)
        elif self.operator=="-":
            return(self.num1-self.num2)
        elif self.operator=="*":
            return(self.num1*self.num2)
    def ask(self):
        print(f"what is {self.num1}{self.operator}{self.num2}? ")
q=1
score=0
while q<=5:
      
    n=Number()
   
    n.ask()
    answer=int(input("Enter your answer:"))
    if answer==n.calculate_answer():
        print("Correct answer")
        score=score+1
    else:
        print("Incorrect answer,try again.")
    q=q+1
print(f"You scored {score}/5")

        
        