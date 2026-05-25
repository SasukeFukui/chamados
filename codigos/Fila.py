class fila:
    def __init__(self):
        self.elementos = []

    def enqueue(self, elementos):
        self.elementos.append(elementos)

    def dequeue(self):
        if not self.vazio():
            return self.elementos.pop(0)
        return None
    
    def front(self):
        if not self.vazio():
            return self.elementos[0]
        return None

    def vazio(self):
        return len(self.elementos) == 0
    
    def tamanho(self):
        return len(self.elementos)

    def ver(self):
        print(self.elementos)