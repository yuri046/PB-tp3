import threading as th
import random

def funde_listas(lista1:list, lista2:list, nova_lista:list, index:int):
    nova_lista[index] = lista1 + lista2

def main(listas:list):
    

    while len(listas) > 1:
        threads = []
        nova_lista = [None] * (len(listas) // 2)
        
        for i in range(0, len(listas) // 2):
            t = th.Thread(target=funde_listas, args=(listas[2 * i], listas[2* i + 1], nova_lista, i))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        listas = nova_lista
    
    return listas

if __name__=="__main__":
    listas = [[random.randint(1, 100) for _ in range(2)] for _ in range(16)]
    print("======= Lista original =======")
    print(listas)
    resultado = main(listas)

    print("======== Resultado ========")
    print(resultado)

