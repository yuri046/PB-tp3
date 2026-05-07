import time

class No:
    def __init__(self, chave, valor):
        self.chave = chave
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.altura = 1

class ArvoreAVL:
    def __init__(self):
        self.raiz = None
        self.tamanho = 0

    def _get_altura(self, no):
        if not no:
            return 0
        return no.altura
    
    def _get_fat_bal(self, no):
        if not no:
            return 0
        return self._get_altura(no.esquerda) - self._get_altura(no.direita)
    
    def _rotacao_direita(self, z):
        y = z.esquerda
        t = y.direita

        y.direita = z
        z.esquerda = t

        z.altura = 1 + max(self._get_altura(z.esquerda), self._get_altura(z.direita))
        y.altura = 1 + max(self._get_altura(y.esquerda), self._get_altura(y.direita))

        return y
    
    def _rotacao_esquerda(self, z):
        y = z.direita
        t = y.esquerda

        y.esquerda = z
        z.direita = t

        z.altura = 1 + max(self._get_altura(z.esquerda), self._get_altura(z.direita))
        y.altura = 1 + max(self._get_altura(y.esquerda), self._get_altura(y.direita))

        return y
    
    def inserir(self, raiz, chave, valor):
        if not chave:
            return None 
        
        if not raiz:
            self.tamanho += 1
            return No(chave, valor)
        
        if chave < raiz.chave:
            raiz.esquerda = self.inserir(raiz.esquerda, chave, valor)
        elif chave > raiz.chave:
            raiz.direita = self.inserir(raiz.direita, chave, valor)
        else:
            return raiz
        
        raiz.altura = 1 + max(self._get_altura(raiz.esquerda), self._get_altura(raiz.direita))
        

        balanceamento = self._get_fat_bal(raiz)

        if balanceamento > 1 and chave < raiz.esquerda.chave:
            return self._rotacao_direita(raiz)
        
        if balanceamento < -1 and chave > raiz.direita.chave:
            return self._rotacao_esquerda(raiz)
        
        if balanceamento > 1 and chave > raiz.esquerda.chave:
            raiz.esquerda = self._rotacao_esquerda(raiz.esquerda)
            return self._rotacao_direita(raiz)
        
        if balanceamento < -1 and chave < raiz.direita.chave:
            raiz.direita = self._rotacao_direita(raiz.direita)
            return self._rotacao_esquerda(raiz)
        
        
        return raiz

    def _percorrer_em_ordem(self, no):
        if not no:
            return []
        return (self._percorrer_em_ordem(no.esquerda)) + [no] + self._percorrer_em_ordem(no.direita)

    def visualizar(self):
        return self._percorrer_em_ordem(self.raiz)
    
    def exibir(self, no_atual=None, nivel=0):
        if no_atual is None and nivel == 0:
            no_atual = self.raiz
        
        if no_atual is not None:
            self.exibir(no_atual.direita, nivel + 1)
            print('     '*nivel + f'--> {no_atual.chave}')
            self.exibir(no_atual.esquerda, nivel+1)
    
    def busca(self, raiz, chave):
        if not raiz:
            return None
        
        if chave == raiz.chave:
            return raiz
        elif chave > raiz.chave:
            return self.busca(raiz.direita, chave)
        elif chave < raiz.chave:
            return self.busca(raiz.esquerda, chave)
        
        return None
        
    
    def altura_arvore(self):
        if not self.raiz:
            return 0
        
        return self.raiz.altura
    
    def _min_valor(self, no):
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual

    def remover(self, raiz, chave):
        if not raiz:
            self.tamanho -= 1
            return raiz
        
        if chave < raiz.chave:
            raiz.esquerda = self.remover(raiz.esquerda, chave)
        elif chave > raiz.chave:
            raiz.direita = self.remover(raiz.direita, chave)
        else:
            if not raiz.esquerda:
                self.tamanho -= 1
                return raiz.direita
            elif not raiz.direita:
                self.tamanho -= 1
                return raiz.esquerda
            
            temp = self._min_valor(raiz.direita)
            raiz.chave = temp.chave
            raiz.valor = temp.valor
            raiz.direita = self.remover(raiz.direita, temp.chave)

        raiz.altura = 1 + max(self._get_altura(raiz.esquerda), self._get_altura(raiz.direita))

        balanceamento = self._get_fat_bal(raiz)

        if balanceamento > 1 and chave < raiz.esquerda.chave:
            return self._rotacao_direita(raiz)
        
        if balanceamento < -1 and chave > raiz.direita.chave:
            return self._rotacao_esquerda(raiz)
        
        if balanceamento > 1 and chave > raiz.esquerda.chave:
            raiz.esquerda = self._rotacao_esquerda(raiz.esquerda)
            return self._rotacao_direita(raiz)
        
        if balanceamento < -1 and chave < raiz.direita.chave:
            raiz.direita = self._rotacao_direita(raiz.direita)
            return self._rotacao_esquerda(raiz)
        
        return raiz

def inserir_verbete(avl):
    palavra = input("Digite uma palavra: ")
    if palavra == "":
        print("A palavra não pode ser um texto vazio")
        return 

    significado = input(f"Digite o significado de '{palavra}': ")
    if significado == "":
        print("significado não pode ser um texto vazio")
        return
    
    avl.raiz = avl.inserir(avl.raiz, palavra.lower(), significado.lower())

def buscar_verbete(avl):
    palavra = input("Digite a palavra que deseja buscar: ")
    if palavra == '':
        print("A palavra buscada não pode ser um texto vazio")
        return
    
    resultado = avl.busca(avl.raiz, palavra.lower())
    print(f"Palavra: {resultado.chave} | significado: {resultado.valor}")

def remover_verbete(avl):
    palavra = input("Digite a palavra que deseja remover: ")
    if palavra == "":
        print("A palavra a ser removida não pode ser um texto vazio")
        return
    
    avl.raiz = avl.remover(avl.raiz, palavra)
    print(f"'{palavra}' removido")


def main(avl):
    while True:
        print('''
=============================
            Menu            # 
=============================
[1] Inserir verbete
[2] Buscar verbete
[3] Listar palavras                
[4] Remover verbete
[5] Informar altura da árvore
[6] Informar número de itens armazenados
[7] Encerrar programa             
              ''')
        
        try:
            opcao = int(input("Selecione uma opção: "))

            match opcao:
                case 1:
                    inserir_verbete(avl)
                case 2:
                    buscar_verbete(avl)
                case 3:
                    avl.exibir()
                case 4:
                    remover_verbete(avl)
                case 5:
                    altura = avl.altura_arvore()
                    print(f"Altura da arvore: {altura}")
                case 6:
                    num_itens = avl.tamanho
                    print(f"A arvore possui {num_itens} itens")
                case 7:
                    print("Encerrando programa.")
                    time.sleep(0.3)
                    print("Encerrando programa..")
                    time.sleep(0.3)
                    print("Encerrando programa...")
                    break
                case _:
                    print("Opção inválida")
                    continue
        except ValueError as e:
            print(f"A opção escolhida deve ser um número: {e}")

if __name__=="__main__":
    avl = ArvoreAVL()
    main(avl)