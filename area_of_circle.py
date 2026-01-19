import sys
import math

def area_circle(radius):
    return math.pi*radius*radius


if __name__=="__main__":
    if len(sys.argv)>1:
        radius=float(sys.argv[1])
    else:
        radius=float(input("Enter the radius:"))
        print(f"The area of circle is{radius}:",area_circle(radius))