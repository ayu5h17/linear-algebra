import matplotlib.pyplot as plt
import numpy as np

def plot_vectors(z1, z2, label):
    # plt.figure()
    plt.plot([0, z1.real], [0, z1.imag], 'bx-', label='Original')
    plt.plot([0, z2.real], [0, z2.imag], 'ro--', label=label)
    plt.axhline(0, color='gray', linewidth=0.5)
    plt.axvline(0, color='gray', linewidth=0.5)
    plt.grid(True)
    plt.xlabel('Real')
    plt.ylabel('Imaginary')
    plt.title(label)
    plt.legend()
    plt.axis('equal')
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    plt.show()

def rotate(z, angle_deg):
    return z * np.exp(1j * np.deg2rad(angle_deg))

def scale(z, factor):
    return z * factor

# Input
x = int(input("Enter real part: "))
y = int(input("Enter imaginary part: "))
z = complex(x, y)
print(f"Original complex number: {z}")

# Menu Loop
while True:
    print("\nMain Menu:\n1. Rotate (90°, 180°, 270°)\n2. Scale (×0.5, ×1, ×1.5)\n3. Exit")
    choice = input("Choose (1-3): ")

    if choice == '1':
        print("\nRotation Options:\n1. 90°\n2. 180°\n3. 270°")
        r_choice = input("Choose rotation (1-3): ")
        angles = {'1': 90, '2': 180, '3': 270}
        if r_choice in angles:
            angle = angles[r_choice]
            z_rot = rotate(z, angle)
            plot_vectors(z, z_rot, f"Rotated by {angle}°")
        else:
            print("Invalid rotation choice.")

    elif choice == '2':
        print("\nScaling Options:\n1. ×0.5\n2. ×1\n3. ×1.5 \n4. x2")
        s_choice = input("Choose scaling (1-4): ")
        factors = {'1': 0.5, '2': 1, '3': 1.5,'4':2}
        if s_choice in factors:
            factor = factors[s_choice]
            z_scl = scale(z, factor)
            plot_vectors(z, z_scl, f"Scaled ×{factor}")
        else:
            print("Invalid scaling choice.")

    elif choice == '3':
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")


