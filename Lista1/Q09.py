l1=float(input("digite o valor do lado l1:"))
l2=float(input("digite o valor do lado l2:")) 
l3=float(input("digite o valor do lado l3:"))
if (l1+l2>l3) and (l1+l3>l2) and (l2+l3>l1):
    print ("os valores informados formam um triangulo.")
if l1==l2==l3:
    print("o triangulo é equilatero.")
elif l1 != l2 and l2 != 13 and l1 != l3:
    print ("o triangulo é escaleno.")
else:
    print("os valores informados não formam um triangulo.")