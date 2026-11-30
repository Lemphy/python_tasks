# «Итератор Фибоначчи»: Реализуйте класс Fibonacci,
# который генерирует первые N чисел Фибоначчи.

class Fibonacci:
    def __init__(self, n: int = 1):
        self.counter = 1
        self.n = n
        self.first = 0
        self.second = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.counter <= self.n:
            self.counter += 1
            temp = self.first
            self.first, self.second = self.second, self.first + self.second
            return temp
        raise StopIteration

iterator = Fibonacci(10)
for i in iterator:
    print(i, end = ' ')
