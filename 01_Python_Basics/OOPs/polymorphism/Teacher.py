class Teacher():
    def get_designation(self):
        print("designation = Teacher")


class Accountant():
    def get_designation(self):
        print("designation = Accountant")


t1 = Teacher()
t1.get_designation()

account_1 = Accountant()
account_1.get_designation()