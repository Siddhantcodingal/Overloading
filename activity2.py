class Number:
    def __init__(self,num):
        self.num=num
    def __lt__(self,other):
        return self.num<other.num
    def __gt__(self, other):
        return self.num>other.num
n1=Number(2)
n2=Number(5)
print(n1>n2)
        