# Habit Tracker v1
# Date Started: 01.1.2026
# Author: Amrita

# NOTE: Streak logic and daily reset to be implemented in v2 

import csv 
import datetime

def main():
    print('\n')
    user_input()

def habit_input():
    with open('curr_habits.csv', mode = 'a', newline = '') as csv_file:
        csv_adder = csv.writer(csv_file)
        name = input('What is the name of the habit? ')
        frequency = input("What is the frequency of the habit? ")
        dt = datetime.datetime.now().replace(microsecond = 0)
        desc = input('Any details for the habit? ') or 'nil_desc'
        streak = 0
        csv_adder.writerow([name, frequency, dt, streak, desc, False])

def user_input():
    task = ' '
    while task != '4':
        task = input("What would you like to do?\n1. Create New Habit\n2. View All Habits\n3. Mark Habit as Done\n4. Exit\n(1,2,3,4) ")
        if task == "1":
            habit_input()
        elif task == '2':
            print_habits()
        elif task == '3':
            mark_habits()
    print('\n')
    
def print_habits():
    with open('curr_habits.csv', mode = 'r', encoding = 'utf-8') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter = ',')
        csv_reader = list(csv_reader)
        line_count = 1
        for i in range(1, len(csv_reader)):
            print('\n')
            for j in range(len(csv_reader[i])):
                if csv_reader[i] != []:
                    if j == 0:
                        print(f'{line_count}. {csv_reader[0][j]}: {csv_reader[i][j]}')
                    else:
                        print(f'{csv_reader[0][j]}: {csv_reader[i][j]}')
            line_count += 1
        print('\n')

def mark_habits():
    habit_number = int(input('What habit would you like to mark as done?'))
    complete_habit(habit_number)

def complete_habit(habit_number):
    rows = []
    with open('curr_habits.csv', mode = 'r', encoding = 'utf-8') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter = ',')
        csv_reader = list(csv_reader)
        for i in range(len(csv_reader)):
            rows.append(csv_reader[i])
            if i == habit_number:
                rows[i][5] = True
    with open('curr_habits.csv', 'w', newline='', encoding = 'utf-8') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(rows)



if __name__ == "__main__":
    main()

