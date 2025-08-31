from task1 import generate_request, process_request, request_id_counter
from task2 import is_palindrome
import queue
import time
import random


def main():
    # Завдання 2
    test_string = "Racecar"
    print(f"\nПеревірка паліндрому: '{test_string}' є паліндромом? {is_palindrome(test_string)}")

    # Завдання 1
    q = queue.Queue()
    while True:
        generate_request(q)
        process_request(q)
        

        time.sleep(random.uniform(0.5, 1.5)) # Імітуємо змінний час між операціями

if __name__ == "__main__":
    main() 