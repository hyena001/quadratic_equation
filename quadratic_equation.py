import math

#hello

a_str = input("Enter a: ")
b_str = input("Enter b: ")
c_str = input("Enter c: ")

a = float(a_str)
b = float(b_str)
c = float(c_str)

print(f'Your equation is: ({a_str})x^2 + ({b_str})x + ({c_str})')

if a == 0:
   if b == 0:
      if c == 0:
         print('all coefficents zero')
      else:
         print('no solution')
   else:
      x = -c/b
      print('a is equal to zero, b is nonzero')
      print('solution is:',x)
else:
   delta = b**2 - 4*a*c

   print('delta is equal to:',delta)

   if delta == 0:
      x = -b/(2*a)
      print('delta is equal to zero')
      print('solution is:',x)
   else:
      if delta > 0:
         x1 = (-b - math.sqrt(delta))/(2*a)
         x2 = (-b + math.sqrt(delta))/(2*a)
         print('delta is greater than zero')
         print('solutions are:')
         print(x1)
         print(x2)
      else:
         print('imaginary solution')
