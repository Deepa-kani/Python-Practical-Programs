emp_id = int(input("Enter Employee ID: "))
emp_name = input("Enter Employee Name: ")
department = input("Enter Department: ")
employee = (emp_id, emp_name, department)
print("\nEmployee Details:")
for i in employee:
    print(i)
print("\nEmployee Name:", employee[1])
print("Department:", employee[2])
dept = input("\nEnter department to search: ")
if dept in employee:
    print(dept, "exists in the tuple.")
else:
    print(dept, "does not exist in the tuple.")
print("Occurrences:", employee.count(value))
try:
    employee[0] = 200
except TypeError:
    print("\nEmployee ID cannot be modified.")
