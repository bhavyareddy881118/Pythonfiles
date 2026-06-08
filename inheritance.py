# class Animal:
#     def speak(self):
#         print("Animal speaks")

# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")

# dog=Dog()
# dog.speak()

class A:
    def m1(self):
        print("Class A")
class B(A):
    def m2(self):
        print("Class B")
class C(B):
    def m3(self):
        print("Class C")
class D(C):
    def m4(self):
        print("Class D")
obj=A()
obj.m1()
obj1=C()
obj1.m3()
obj2=B()
obj2.m2()
obj3=D()
obj3.m4()