# «Шагомер»: Напишите класс StepIterator, аналогичный встроенной функции range(),
# но принимающий три аргумента: start, stop и step.

class StepIterator:
    def __init__(self, *args):
        assert len(args) >= 1 and len(args) <= 3, 'Конструктор принимает от 1 до 3 параметров'
        self.start = 0
        self.step = 1
        if len(args) == 1:
            self.stop = args[0]
        elif len(args) == 2:
            self.start = args[0]
            self.stop = args[1]
        elif len(args) == 3:
            self.start = args[0]
            self.stop = args[1]
            self.step = args[2]

    def __iter__(self):
        return self

    def __next__(self):
        if self.start < self.stop:
            temp = self.start
            self.start += self.step
            return temp
        raise StopIteration

iterator = StepIterator(3,8,2,4)
while True:
    try:
        value = next(iterator)
    except StopIteration:
        break
    else:
        print(value)