import math

# Function to calculate the volume of a cylinder
# Formula: Volume = π * r^2 * h
def volume(radius, height):
    return math.pi * (radius ** 2) * height

# Function to prompt user for input and display the volume
# This function is only called if this file is run directly
def prompt():
    print()
    print("-----------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND VOLUME OF A CYLINDER")
    print("-----------------------------------------------------------")
    radius = int(input("Please Enter the radius: "))
    height = int(input("Please Enter the height: "))

    vol = volume(radius, height)
    print(f"\nThe Volume of a Cylinder with radius {radius} and height {height} is: {vol}")

if __name__ == '__main__':
    prompt()
