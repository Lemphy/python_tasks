# «Плоский список»: Создайте класс FlatList, который принимает вложенный список
# (например, [1, [2, 3], [4, [5]] ]). Реализуйте метод-генератор, который разворачивает его в плоскую структуру.

# «Плоский список»: Создайте класс FlatList, который принимает вложенный список
# (например, [1, [2, 3], [4, [5]] ]). Реализуйте метод-генератор, который разворачивает его в плоскую структуру.

class FlatList:
    def unpack_list(self, data):
        for element in data:
            if isinstance(element, list):
                for value in self.unpack_list(element):
                    yield value
            else:
                yield element

obj = FlatList()
for i in obj.unpack_list([1, [2, 3], [4, [5]] ]):
    print(i)

