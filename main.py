#1 masala
class Book:
    def __init__(self,muallif,narx,nom):
        self.mualif1=muallif
        self.narx1=narx
        self.nom1=nom

kitob1=Book("Fyodor Dostoevskiy",35000,"oydin tunlar")
print(kitob1.mualif1)
print(kitob1.narx1)
print(kitob1.nom1)


#2 masala
class Person:
    def __init__(self, name, age):
        self.ism=name
        self.yosh=age
odam=Person("Mubina",12)
print(odam.ism)
print(odam.yosh)

#3 masala
class Rectangle:
    def __init__(self,uzunlik,balandlik):
        self.uzunlik=uzunlik
        self.balandlik=balandlik

    def maydon(self):
      return self.uzunlik*self.balandlik
torburchak=Rectangle(70,80)       
print(torburchak.maydon()) 

#4 masala
class Malibu2:
    def __init__(self,matori,yili,nomi,rangi,narxi):
        self.matori1=matori
        self.yili1=yili
        self.nomi1=nomi
        self.rangi1=rangi
        self.narxi1=narxi
malumot=Malibu2("2,5 litrli dvigatel",2017,"Malibu2","qora",419000000)     
print(malumot.yili1)   
print(malumot.matori1)  
print(malumot.nomi1)  
print(malumot.rangi1)  
print(malumot.narxi1)  



#5 masala
class Student:
    def __init__(self,name,surname,ball):
        self.ism=name
        self.familya=surname
        self.ball=ball

class Teacher:
    def __init__(self,ism,fan):
        self.ism=ism
        self.fan=fan


talaba=Student("mubina","Najmiddinova","8")   
oqtuchi=Teacher("malohatopa","matematika")  

print(talaba.ism,talaba.familya,talaba.ball)


print(oqtuchi.ism,oqtuchi.fan)

    

        
        

    
        




    

       