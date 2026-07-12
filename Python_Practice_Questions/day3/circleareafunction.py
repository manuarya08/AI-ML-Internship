def circle_area(radius):
    area = 3.14 * radius * radius
    return area

r = float(input("Enter the radius: "))
print("Area of circle is", circle_area(r))