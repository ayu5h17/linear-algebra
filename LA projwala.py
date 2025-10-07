import numpy as np

# Function to create vectors
def create_vector(dimension):
    vector = []
    for i in range(dimension):
        element = float(input("Enter the element of the vector: "))
        vector.append(element)
    return vector

# Input for vector dimension
dimension = int(input("Enter the vector dimension: "))

print("First vector:")
u = np.array(create_vector(dimension))
print(u)

print("Second vector:")
v = np.array(create_vector(dimension))
print(v)

# Menu-driven program
while True:
    print("\n1. Dot Product")
    print("2. Projection of (u on v)")
    print("3. Projection of (v on u)")
    print("4. Exit")

    option = int(input("Enter your option: "))

    if option == 1:
        dot_product = np.dot(u, v)
        print("Dot Product =", dot_product)

    elif option == 2:
        norm_v = np.linalg.norm(v)
        proj_u_on_v = (np.dot(u, v) / (norm_v ** 2)) * v
        print("Projection of u on v =", proj_u_on_v)

    elif option == 3:
        norm_u = np.linalg.norm(u)
        proj_v_on_u = (np.dot(u, v) / (norm_u ** 2)) * u
        print("Projection of v on u =", proj_v_on_u)

    elif option == 4:
        print("Exit!!")
        break

    else:
        print("Invalid option")