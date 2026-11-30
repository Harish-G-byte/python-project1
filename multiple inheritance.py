class mother:
    mothername=""
    def mother(self):
        print(self.mothername)
class father:
    fathername=""
    def father(self):
        print(self.fathername)
class son(mother,father):
    def parents(self):
        print("Father:",self.fathername)
        print("Mother:",self.mothername)
s1=son()
s1.fathername="Ram"
s1.mothername="Sita"
s1.parents()
