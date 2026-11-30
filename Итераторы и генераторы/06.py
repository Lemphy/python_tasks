# «Случайные числа»: Напишите класс RandomIterator, который принимает low, high и n.
# Он должен выдавать n случайных целых чисел в указанном диапазоне.
import random

class RandomIterator:
    def __init__(self, low: int, high: int, n: int):
        self.low = low
        self.high = high
        self.n = n
        self.counter = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.counter < self.n:
            self.counter += 1
            return random.randint(self.low, self.high)
        raise StopIteration

for value in RandomIterator(3,10,5):
    print(value)
