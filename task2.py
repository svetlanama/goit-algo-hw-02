from collections import deque

def is_palindrome(s):
    # Приводимо рядок до нижнього регістру і видаляємо пробіли
    s = s.lower().replace(" ", "")
    
    # Створюємо двосторонню чергу і додаємо всі символи рядка
    d = deque()
    for char in s:
        d.append(char)

    # Порівнюємо символи з обох кінців черги
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    
    return True

if __name__ == "__main__":
    print(f"'racecar' є паліндромом? {is_palindrome('racecar')}") # True
    print(f"'madam' є паліндромом? {is_palindrome('madam')}")     # True
    print(f"'A man a plan a canal Panama' є паліндромом? {is_palindrome('A man a plan a canal Panama')}") # True
    print(f"'hello' є паліндромом? {is_palindrome('hello')}")     # False
    print(f"'No lemon, no melon' є паліндромом? {is_palindrome('No lemon, no melon')}") # True 