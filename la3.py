import numpy as np 

def scalar_combination(v1,v2,a,b):
    au=a*v1
    bv=b*v2
    return (au+bv)

dimension=int(input("Enter the dimension : "))
v1=np.array([int(input(f"Enter value for v1[{i+1}]:"))for i in range(dimension)])
v2=np.array([int(input(f"Enter value for v2{i+1}]:"))for i in range(dimension)])

while True:
    print("Choose option : \n1.dot product \n2.scalar combination \n3.exit")
    option=int(input("Enter option : "))
    if option==1:
        print(np.dot(v1,v2))
    elif option==2 :
        a=int(input("Enter scalar value for v1"))
        b=int(input("Enter scalar value for v1"))
        print(scalar_combination(v1,v2,a,b))
    elif option==3:
        print( " exiting ") 
        break
    else: 
        print("invalid option ")
