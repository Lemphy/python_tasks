# «Цикличный итератор»: Создайте класс CycleIterator, который принимает список и бесконечно (или заданное число раз)
# циклически перебирает его элементы (например, [1, 2, 3] превращается в 1, 2, 3, 1, 2, 3...).
import time

class CycleIterator:
    def __init__(self, lst: list[int], n = None):
        self.n = n
        self.lst = lst
        self.index = 0
        if self.n is not None:
            self.counter = 0

    def __iter__(self):
        return self

    def __next__(self):
        def get_value_from_list():
            """ Функция для получения корректного значения из списка"""
            if self.index < len(self.lst):
                temp = self.index
                self.index += 1
                return self.lst[temp]
            else:
                self.index = 0
                temp = self.index
                self.index += 1
                return self.lst[temp]

        if self.n is None:
            return get_value_from_list()
        else:
            if self.counter < self.n:
                self.counter += 1
                return get_value_from_list()
            else:
                raise StopIteration


iterator = CycleIterator(list(range(1,10)), 5)
for value in iterator:
    print(value)
    time.sleep(0.3)