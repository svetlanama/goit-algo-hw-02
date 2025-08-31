import queue

request_id_counter = 0

def generate_request(q):
    global request_id_counter
    request_id_counter += 1
    request = f"Заявка №{request_id_counter}"
    q.put(request)
    print(f"Згенеровано: {request}")

def process_request(q):
    if not q.empty():
        request = q.get()
        print(f"Оброблено: {request}")
    else:
        print("Черга пуста. Немає заявок для обробки.") 