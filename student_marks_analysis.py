#Store the names and marks of 10 students in lists and print the topper, the lowest scorer, the class average and how many students scored above average.
names = []
marks = []
for i in range(10):
  name = input("Enter student name:")
  mark = float(input("Enter student marks:"))
  names.append(name)
  marks.append(mark)
topper_index = marks.index(max(marks))
print("\nTopper:", names[topper_index])
print("Topper Marks:",marks[topper_index])
lowest_index = marks.index(min(marks))
print("\nLowest Scorer:", names[lowest_index])
print("Lowest Scorer Marks:",marks[lowest_index])
class_average = sum(marks) / len(marks)
print("\nClass Average:", class_average)
count = 0
for mark in marks:
  if mark > class_average:
    count +=1
print("Students above average:", count)