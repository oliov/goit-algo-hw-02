from queue import Queue
import random
import time


def generate_request(tickets_queue):
    new_ticket = f"Ticket № {random.randint(0, 999)}"
    tickets_queue.put(new_ticket)
    return f'{new_ticket} added'


def process_request(tickets_queue):
        if not tickets_queue.empty():
            ticket = tickets_queue.get()
            return f'{ticket} processed'
        else:
            return "No tickets"


def main():
    tickets_queue = Queue()
    while True:
        for _ in range(3):
            print(generate_request(tickets_queue))
            time.sleep(3)
        
        for _ in range(4):
            print(process_request(tickets_queue))
            time.sleep(3)

if __name__ == '__main__':
    main()