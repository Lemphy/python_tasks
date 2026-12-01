# «Алфавитный указатель»: Создайте класс AlphabetIterator, который плавно итерируется по буквам английского
# алфавита от 'A' до 'Z' (или в заданном диапазоне букв, например, от 'G' до 'P')
import string

class AlphabetIterator:
    alphas = string.ascii_uppercase

    def __init__(self, start: str = 'A', stop: str = 'Z'):
        self.start = self.alphas.index(start.upper())
        self.stop = self.alphas.index(stop.upper())
        assert self.start <= self.stop, 'Первый аргумент не может быть больше другого'

    def __iter__(self):
        return self

    def __next__(self):
        if self.start <= self.stop:
            temp = self.start
            self.start += 1
            return self.alphas[temp]
        raise StopIteration

for i in AlphabetIterator('G', 'P'):
    print(i)