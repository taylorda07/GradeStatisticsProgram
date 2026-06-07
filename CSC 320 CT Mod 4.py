# Grade Statistics Program

# Calculates average, maximum, and minimum grades

total = 0
maximum = float('-inf')
minimum = float('inf')

for count in range(1, 11):

    while True:
        try:
            grade = float(input(f'Enter grade #{count}: '))

            if 0 <= grade <= 100:
                break
            else:
                print('Invalid grade. Please enter a value between 0 and 100.')

        except ValueError:
            print('Invalid input. Please enter a numeric value.')

    total += grade

    if grade > maximum:
        maximum = grade

    if grade < minimum:
        minimum = grade

average = total / 10

print('\nGrade Statistics')
print('----------------')
print(f'Average Grade: {average:.2f}')
print(f'Maximum Grade: {maximum:.2f}')
print(f'Minimum Grade: {minimum:.2f}')
