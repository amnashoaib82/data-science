import numpy as np
d_type = [('name', 's20'), ('age', 'int'), ('height', 'float')]
students_details = [('zara', 20, 5.5), ('joey', 22, 6.0), ('alice', 19, 5.7)]
students = np.array(students_details, dtype=d_type)
print("Original array:")
print(students)
print("Sort by height")
print(np.sort(students, order='height'))