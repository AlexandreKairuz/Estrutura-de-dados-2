import sys

class elementoBST(object):
    def __init__(self, chave):
        self.chave = chave
        self.direita = None
        self.esquerda = None
        self.altura = 1

class arvoreBST(object):

    def buscar_elemento_iterado(self, raiz, elemento):
        if raiz is None:
            print("Arvore vazia")
        elif raiz.chave > elemento:

            raiz = raiz.esquerda
        elif raiz.chave < elemento:
            raiz = raiz.direita
        else:
            return raiz

    def inserir_elemento(self, raiz, chave): #o elemento raiz é um ponteiro para o nodo raiz
        if raiz is None:
            return elementoBST(chave)
        if chave < raiz.chave:
            raiz.esquerda = self.inserir_elemento(raiz.esquerda, chave)
        elif chave > raiz.chave:
            raiz.direita = self.inserir_elemento(raiz.direita, chave)
        elif chave == raiz.chave:
            print("Elemento já existente")
            return
        else:
            print("Elemento não encontrado")
            return

        raiz.altura = 1 + max(self.getAltura(raiz.esquerda),
                              self.getAltura(raiz.esquerda))

        return raiz

    def excluirElemento(self, raiz, chave):
        if not raiz:
            return raiz
        #busca o elemento na arvore
        elif chave < raiz.chave:
          raiz.esquerda = self.excluirElemento(raiz.esquerda, chave)
        elif chave > raiz.chave:
          raiz.direita = self.excluirElemento(raiz.direita, chave)
        else: #chave == raiz.chave
          if raiz.esquerda is None:
            temp = raiz.direita #ponteiro auxiliar armazena temporariamente a referência do nodo filho a direita do nodo a ser retirado
            raiz = None
            return temp
          elif raiz.direita is None:
            temp = raiz.esquerda
            raiz = None
            return temp
          temp = self.getValorMinimo(raiz.direita)
          raiz.chave = temp.chave
          raiz.direita = self.excluirElemento(raiz.direita, temp.chave)

        if raiz is None:
          return raiz

        return raiz

    def getAltura(self, raiz):
        if raiz is None:
            return 0

        return raiz.altura

    def getValorMinimo(self, raiz):
        if raiz is None or raiz.esquerda is None:
            return raiz
        return self.getValorMinimo(raiz.esquerda)

    def printArvore(self, printer, indent, ultimo, verificaRaiz=False):
        if printer != None:
            self.printArvore(printer.direita, indent + "     ", True)

            sys.stdout.write(indent)
            if verificaRaiz:
                sys.stdout.write("R----")
            elif ultimo:
                sys.stdout.write("D----")
            else:
                sys.stdout.write("E----")
            print(printer.chave)

            self.printArvore(printer.esquerda, indent + "     ", False)


def main():
    bst = arvoreBST()
    root = None
    valores = [10,20,13,90,23,12, 5, 3,2, 4,1]
    for val in valores:
        root = bst.inserir_elemento(root, val)
    bst.printArvore(root, "", False, True)
    print("-----------------------------------------")
    root = bst.excluirElemento(root, 10)
    bst.printArvore(root,"", False,True)


if __name__ ==  '__main__':
    main()
