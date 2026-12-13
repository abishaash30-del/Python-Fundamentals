#First Program
print ("Hello World")

name = "Abisha"
age = 19

print(name)
print(age)

#Data Type
abisha_name = "true"
abisha_present = True
abisha_absent = False
abisha_age = 19
abisha_height = 5.4

print(type(abisha_name))
print(type(abisha_present))
print(type(abisha_absent))
print(type(abisha_age))
print(type(abisha_height))

#Test
students= "zara","fatima","maham","aisha"
print(type(students))

#Data Type

students_ages = [18,19,20,21]

Week_days1 = ["Mon","Tues","Wed","Thur","Fri","Sat","Sun"]
Week_days1[0] = "AI"
print(Week_days1)

Week_days2 =("Mon","Tues","Wed","Thur","Fri","Sat","Sun")
#Week_days20] = "AI"
#print(Week_days2)

print("List",type(students_ages))
print("List",type(Week_days1))
print("List",type(Week_days2))

login = {
    "mail" : "abc@gmail.com",
    "password" : "0324"
}

print(login["mail"])
print(type(login["mail"]))
print(type(login["password"]))
print(type(login))

book = {
    "author" : "Arsh",
    "title" : "Time"
}

print(book["author"])
print(type(book["author"]))
print(type(book))

sets = {1,2,3,3,3,4,6,6,7,9,9,5,6,2,3}

print(sets)
print(type(sets))

# Arithemetic Operators + - * / // ** %
a = 10
b = 20
c = 15
#now we are using + operator
add = a + b
print (add)

# now we are using - oprator
sub = b - c - a
print (sub)

# now we are using * operator
mul = a * b
print (mul)

# now we are using / operator
div = b / a
print (div)

#now we are using % operator
mod = a % b
print (mod)

# now we are using ** operator
exp = a ** b
print (exp)

#now we are using // operator
floor_div = b // a
print (floor_div)

# Comparision Operator == != < > <= >=
x = 10
y = 20

print("Output", x==y)#False
print("Outpur", x!=y)#True
print("Output", x<y)#Trur
print("Output",x>y)#False
print("Output", x<=y)#True
print("Output", x>=y)#False

# Logical Operator and, or, not
a = 10
b = 20

print("Output", a>5 and b>10)#True
print("Output", a>5 or b>10)#True
print("Output", not(a>5 and b>10))#False

#Conditional Statements if, else, elif
is_raining = input("Enter rain cond:",)

if (is_raining == "yes" or is_raining != "no"):
    print("take an umbralla")
else:
    print("no need to take an umberalla")

traffic_light = "green"

if (traffic_light == "red"):
    print("stop")
elif(traffic_light == "yellow"):
    print("Get Ready")
else:
    print("Go")