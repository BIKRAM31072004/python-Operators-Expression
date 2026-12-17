#Calculate the remainder of 17 divided by 3 using the modulus operator (%) and print the result.
remainder = 17 % 3
print(remainder)
#Find the exponent value of $2^5$ (2 raised to the power of 5) using Python's exponentiation operator (**).
a=2**5
print(a,type(a))

#Evaluate and print the result of the expression: 10 + 2 * 3 - 4 / 2. Observe how standard order of operations (PEMDAS/BODMAS) applies.
b=10+2*3-4/2
print(b)

#Write a comparison expression to check if 15 is greater than or equal to 20. Print the boolean result
c=15>=20
print(c)

#Use logical operators (and) to check if a variable x = 15 is strictly between 10 and 20. Print the result.
d=15
e=(10<d) and (d<20)
print(e)

#Compare an integer 5 and a float 5.0 using the equality operator (==). Print whether Python evaluates them as equal.
g=5
h=5.0
i=(g==h)
print(i)

#Check if the string "Python" is not equal to "Java" using the != operator. Print the result.
k="python"
i="java"
m=(k!=i)
print(m)

#Write a comparison to check if 8 is strictly less than 4. Print the boolean output.
n=6
o=4
p=(n<o)
print(p)

#Evaluate a compound condition where both statements must be true: (10 > 5) and (3 < 8). Print the outcome.
x=(10>5) and (3<8)
print(x)

y=(10>5) and (3<8)
print(y)

#Evaluate a condition where at least one statement is true: (5 > 10) or (4 < 8). Print the outcome.
w=(5>10) or (4<8)
print(w)


#Invert a boolean expression using the not keyword: not (10 == 10). Print the outcome.
z=not(10==10)
print(z)

#Assignment Operator with Addition (+=)
a=5
a+=10
print(a)

#Assignment Operator with Addition (+=)
a=43
a-=20
print(a)


#Assignment Operator with Multiplication (*=)
f=40
f *=12
print(f)


#Assignment Operator with Division (/=)
g=100
g//=25
print(g)

#Compare the outputs of 10 + 2 * 3 versus (10 + 2) * 3 to see how parentheses change operator execution order.
s=10+20*20
g=(10+20)*20
print(s,g)

#Write an expression that performs addition inside a comparison: (5 + 5) == (2 * 5). Print the boolean result.
a=(5+5)
b=(2*5)
c=a==b
print(c)

#Evaluate a complex condition combining multiple operators: (10 > 5 and 4 < 2) or (7 == 7). Trace it step-by-step and print the result
a=(10>5)
b=(4<2)
c=(7==7)
d=((a and b) or c)
print(c)

