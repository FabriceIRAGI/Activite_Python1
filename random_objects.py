#random numbers
import random

#random int numbers

random_integer=random.randint( 1, 10)
print(random_integer)

#random float number
random_float_0_to_1=random.random()
print(random_float_0_to_1)
#from 0 to 10
random_float_0_to_10=random.random()*10
print(random_float_0_to_10)

#random uniform
r=random.uniform( 1, 10)
print(r)

#Using string
rand=random.randint( 0, 1)
if rand==0:
    print("Tails")
else:
    print("Heads")

#random in the list

friends=['Bob','Jun','Jack']
print(random.choice(friends))