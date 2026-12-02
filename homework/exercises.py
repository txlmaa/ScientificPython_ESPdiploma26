# ============================================================
# Author: Telma Contreras
# Exercise 1: Create a module that has a class called "Exercises".
# Let this class have 9 functions called "ex1, ex2.., ex9".
# Put all your exercises of Day 1 into those functions. 
# ============================================================

class Exercises:

    def ex1(self, a, b, c):
        if a == 0:
            if b != 0:
                return (-c / b,)
            elif c == 0:
                print("Infinitely many solutions")
            else:
                print("No solution")
            return ()

        d = b**2 - 4*a*c

        if d < 0:
            print("No real solutions")
            return ()
        elif d == 0:
            return (-b / (2*a),)
        else:
            x1 = (-b + d**0.5) / (2*a)
            x2 = (-b - d**0.5) / (2*a)
            return (x1, x2)

    def ex2(self, N):
        if N <= 0:
            return []

        a = [0]
        seen = {0}

        for n in range(1, N):
            candidate = a[-1] - n

            if candidate > 0 and candidate not in seen:
                next_number = candidate
            else:
                next_number = a[-1] + n

            a.append(next_number)
            seen.add(next_number)

        return a

    def ex3(self, mylist):
        descending = sorted(mylist, reverse=True)

        print("Sorted:", descending)
        print("Original:", mylist)

    def ex4(self, l1, l2):
        result = []

        for item in l1:
            if item in l2 and item not in result:
                result.append(item)

        return result

    def ex5(self, n):
        return [(i, n // i)
                for i in range(1, n + 1)
                if n % i == 0 and i <= n // i]

    def ex6(self):
        def multiples_loop():
            result = []

            for n in range(1000):
                if n % 3 == 0:
                    result.append(n)

            return result

        def multiples_comprehension():
            return [n for n in range(1000) if n % 3 == 0]

        def multiples_slicing():
            numbers = list(range(1000))
            return numbers[::3]

        def multiples_range():
            return list(range(0, 1000, 3))

        print("Loop:", multiples_loop())
        print("Comprehension:", multiples_comprehension())
        print("Slicing:", multiples_slicing())
        print("Range:", multiples_range())

    def ex7(self, text):
        reves = text.replace(" ", "").lower()
        return reves == reves[::-1]

    def ex8(self, text):
        character = max(text, key=text.count)
        return (character, text.count(character))

    def ex9(self, N):
        numbers = list(range(2, N + 1))
        marked = []
        primes = []

        for p in numbers:
            if p not in marked:
                primes.append(p)

                for multiple in range(2*p, N + 1, p):
                    if multiple not in marked:
                        marked.append(multiple)

        return primes
