import threading
import time

class database_transaction_management:
    def __init__(self):
        self.database = {
            "vardhan" : 200,
            "lokesh" : 300,
            "Pavan" : 500
        }
        self.buffer = []
        self.lock = Lock()
        
    def transaction(self,key):
        temp = {}
        # print("starting",current_thread().name)
        for i in self.buffer:
            if key in i:
                print("waiting to unlock the trans ---- ",threading.current_thread().name)
                
        with self.lock:
            # print("starting lock",current_thread().name)
            if key in self.database:
                temp[key] = self.database[key]
                self.buffer.append(temp)
                print("amount for",threading.current_thread().name)
                amount = int(input("Enter the amount"))
                for i in self.buffer:
                    if i[key] >= amount:
                        i[key] -= amount
                        self.database[key] = i[key]
                        self.buffer.remove(i)
                        break
                    else:
                        print("Can't perform transcation")
                        
        # print(self.database)
        # print(self.buffer)
            
            
obj = database_transaction_management()
t1 = threading.Thread(target=obj.transaction, args=("vardhan",),name="thread1")
t2 = threading.Thread(target=obj.transaction, args=("vardhan",),name="thread2")

t1.start()
t2.start()

t1.join()
t2.join()
