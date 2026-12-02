# ============================================================
# Author: Telma Contreras
# Exercise 1: Run the nine Day 1 exercises from exercises.py.
# ============================================================

from exercises import Exercises

exercises = Exercises()

print("\nExercise 1")
print(exercises.ex1(1, -3, 2))
print(exercises.ex1(1, 2, 1))
print(exercises.ex1(1, 0, 1))

print("\nExercise 2")
print(exercises.ex2(12))

print("\nExercise 3")
mylist = [1, -99, 89, 0, 234, 77, -748, 11]
exercises.ex3(mylist)

print("\nExercise 4")
l1 = [1, 2, 2, 3, 4, 5]
l2 = [2, 4, 6, 2]
print(exercises.ex4(l1, l2))

print("\nExercise 5")
print(exercises.ex5(8))

print("\nExercise 6")
exercises.ex6()

print("\nExercise 7")
print(exercises.ex7("Anita lava la tina"))
print(exercises.ex7("Never odd or even"))
print(exercises.ex7("Papitas fritas"))

print("\nExercise 8")
print(exercises.ex8("ortitorrinco"))

print("\nExercise 9")
print(exercises.ex9(15))
