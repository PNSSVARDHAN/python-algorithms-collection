import math
import time

m = [0] * 6
p = ["p1","p2","p3","p4","p5","p6","p7","p8"]
t = [9,2,4,4,12,16,17,18]                  
page_fault = 0
max_time = 0


def memory_alloc():
    global m, p
    count = 0

    print("\nAllocating memory...")

    for i in range(len(m)):
        if len(p) > 0:
            m[i] = p[0]
            print("Loaded", p[0], "into block", i)
            del p[0]
            count += 1
        else:
            break

    print("Current memory:", m)
    timecal(count)


def timecal(count):
    global max_time

    print("\nExecuting programs...")

    for i in range(count):
        print("Running program:", m[i])

        wait_time = t[i] - max_time

        if wait_time > 0:
            print("Waiting", wait_time, "seconds...")
            time.sleep(wait_time)
            max_time = t[i]
        else:
            print("No wait needed.")

    print("Execution batch finished.\n")


# MAIN EXECUTION
cycles = math.ceil(len(p) / len(m))

for i in range(cycles):
    memory_alloc()

print("All processes completed.")
