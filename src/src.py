keywords = ["if", "else", "elif", "for", "while", "break", "continue", "return", "def", "import", "print", "in", "range"]
operators = ["+", "-", "*", "/", "%", "==", "!=", "<", ">", "<=", ">=", "and", "or", "not"]
with open("./examples/ex1.py", "r", encoding="utf-8") as file:
    content = file.read()

for i in content:
    print(i)