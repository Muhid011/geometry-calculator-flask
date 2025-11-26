import math

def surfaceArea(radius):
    return 4 * math.pi * (radius ** 2)

def volume(radius):
    return (4/3) * math.pi * (radius ** 3)

def prompt():
    print()
    print("------------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("------------------------------------------------------------")
    radius = int(input("Please Enter the radius :"))
    vol = volume(radius)
    print(f"The Volume of the Sphere with radius {radius} is: {vol}")
