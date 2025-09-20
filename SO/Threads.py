import threading
import time
import random


def tarefa(nome):
    for i in range(3):
        tempo = random.uniform(1, 3) 
        print(f"{nome}: execução {i+1} (pausa {tempo:.2f}s)")
        time.sleep(tempo)
    print(f"{nome} terminou!")


threads = []


for i in range(1, 6):
    t = threading.Thread(target=tarefa, args=(f"Thread-{i}",))
    threads.append(t)
    t.start()


for t in threads:
    t.join()

print("Todas as threads concluíram!")
