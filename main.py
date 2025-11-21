class Stack:
    def __init__(self):
        self.items = []

# Проверка стека на пустоту. Метод возвращает True или False
    def is_empty(self):
        return not bool(self.items)

# Добавляет новый элемент на вершину стека. Метод ничего не возвращает;
    def push(self, item):
        self.items.append(item)

# Удаляет верхний элемент стека. Стек изменяется. Метод возвращает верхний элемент стека.
    def pop(self):
        if self.is_empty():
            raise IndexError('Stack is empty')
        else:
            return self.items.pop()

# Возвращает верхний элемент стека, но не удаляет его. Стек не меняется.
    def peek(self):
        if self.is_empty():
            raise IndexError('Stack is empty')
        else:
            return self.items[-1]

# Возвращает количество элементов в стеке.
    def size(self):
        return len(self.items)

def balance(items):
    list_items = list(items)

    # Словарь соответствия скобок
    pairs = {')': '(', ']': '[', '}': '{'}

    stack = Stack()

    if len(list_items) % 2 != 0 or len(list_items) == 0:
# Можно было бы применить stack.size, но как я понял, это было бы более громоздким решением,
# так как, исходя из дальнейшей логики, stack на момент проверки пустой
        return 'Несбалансированно'
    else:
        for char in list_items:
            if char in '([{':
                stack.push(char)
            elif char in ')]}':
                if stack.is_empty() or stack.peek() != pairs[char]:
                    return 'Несбалансированно'
                else:
                    stack.pop()

    if stack.is_empty():
        return 'Сбалансировано'
    else:
        return 'Несбалансированно'

if __name__ == '__main__':
    assert balance('(((([{}]))))') == 'Сбалансировано'
    assert balance('[([])((([[[]]])))]{()}') == 'Сбалансировано'
    assert balance('{{[()]}}') == 'Сбалансировано'
    assert balance('}{}') == 'Несбалансированно'
    assert balance('{{[(])]}}') == 'Несбалансированно'
    assert balance('[[{())}]') == 'Несбалансированно'