#Practical 1 : 
# Algebra of complex numbers
print("Menu :")
x1 = int(input("Enter x1 : "))
y1 = int(input("Enter y1 : "))
z1 = complex(x1,y1)

x2 = int(input("Enter x2 : "))
y2 = int(input("Enter y2 : "))
z2 = complex(x2,y2)

while True:
    print("\n1.Addition \n2.Sub \n3.Multiplication \n4.Multiplication of conjugate \n5.Division \n6.Exit")
    op = input("\nEnter your choice :")
    if op=='1':
        print('Additon :',z1+z2)     

    elif op=='2':
        print('Subtraction  :',z1-z2)

    elif op=='3':
        print('Multiplication : ',z1*z2)

    elif op=='4':
        c1 = z1.conjugate()
        c2 = z2.conjugate()
        print('Multiplication of conjugate :',(z1*c1).real)
        print('Multiplication of conjugate :',(z2*c2).real)

    elif op=='5':
        print('Division :',z1/z2)

    elif op=='6':
        print('exit..')
        break

    else :
        print("Enter Correct choice :")
        
    
    
