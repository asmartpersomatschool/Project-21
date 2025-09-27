#Create a list of square values of numbers between specified ranges by the user, and then separate the odd and even values.
start = int(input("Enter the starting number of the range: "))
end = int(input("Enter the ending number of the range: "))

odd_squares = []
even_squares = []

for num in range(start, end + 1):
    square = num ** 2
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)

print("Odd squares:", odd_squares)
print("Even squares:", even_squares)