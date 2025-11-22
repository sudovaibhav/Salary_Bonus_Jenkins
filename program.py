import sys

if len(sys.argv) != 2:
    print("Usage: python student.py <salary>")
    sys.exit(1)

salary = float(sys.argv[1])
bonus = salary * 0.1
final_salary = bonus + salary

print("-----Salary-----")
print("Salary:", salary)
print("Bonus :", bonus)
print("Final Salary:", final_salary)
