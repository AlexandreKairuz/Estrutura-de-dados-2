import sys

class elementoArvore(object):
    def __init__(self, chave):
        self.chave = chave
        self.esquerda = None
        self.direita = None
        self.altura = 1

class arvoreAVL(object):
    def inserir_elemento(self, raiz, chave):
        if not raiz:
          return elementoArvore(chave)
        elif chave < raiz.chave:
          raiz.esquerda = self.inserir_elemento(raiz.esquerda, chave)
        else:
          raiz.direita = self.inserir_elemento(raiz.direita, chave)

        raiz.altura = 1 + max(self.getAltura(raiz.esquerda),
                              self.getAltura(raiz.direita))

        #Atualizar o fator de balanço
        fatorBalanco = self.getFatorBalanco(raiz)

        #Ação caso a árvore fique desbalanceada
        if fatorBalanco > 1:
          #rotação simples à direita
          if chave < raiz.esquerda.chave:
            return self.rotacaoDireita(raiz)
          else:
            #rotacao esquera-direita
            raiz.esquerda = self.rotacaoEsquerda(raiz.esquerda)
            return self.rotacaoDireita(raiz)

        if fatorBalanco < -1:
          #rotação simples à esquerda
          if chave > raiz.direita.chave:
            return self.rotacaoEsquerda(raiz)
          else:
            #rotação direita-esquerda
            raiz.direita = self.rotacaoDireita(raiz.direita)
            return self.rotacaoEsquerda(raiz)

        return raiz

    # Rotação à esquerda
    def rotacaoEsquerda(self, z):
        y = z.direita
        T2 = y.esquerda
        #após a rotação
        y.esquerda = z
        z.direita = T2

        #atualização da altura
        z.altura = 1 + max(self.getAltura(z.esquerda),
                           self.getAltura(z.direita))
        y.altura = 1 + max(self.getAltura(y.esquerda),
                           self.getAltura(y.direita))

        return y

    # Rotação à direita
    def rotacaoDireita(self, z):
        y = z.esquerda
        T2 = y.direita
        #após a rotação
        y.direita = z
        z.esquerda = T2

        #atualização da altura
        z.altura = 1 + max(self.getAltura(z.esquerda),
                           self.getAltura(z.direita))
        y.altura = 1 + max(self.getAltura(y.esquerda),
                           self.getAltura(y.direita))
        return y

    def getAltura(self, raiz):
        if not raiz:
          return 0
        return raiz.altura

    def getFatorBalanco(self, raiz):
        if not raiz:
          return 0
        return self.getAltura(raiz.esquerda) - self.getAltura(raiz.direita)



    #insira o restante do código aqui
    #raiz aqui é apenas o identificador da variável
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
            raiz = None #o nodo a ser retirado aponta para None desconectando o de seu filho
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

        raiz.altura = 1 + max(self.getAltura(raiz.esquerda), self.getAltura(raiz.direita))

        fatorBalanco = self.getFatorBalanco(raiz)
        if fatorBalanco > 1:
          if self.getFatorBalanco(raiz.esquerda) >= 0:
            return self.rotacaoDireita(raiz)
          else:
            raiz.esquerda = self.rotacaoEsquerda(raiz.esquerda)
            return self.rotacaoDireita(raiz)
        if fatorBalanco < -1:
          if self.getFatorbalanco(raiz.direita) <= 0:
              return self.rotacaoEsquerda(raiz)
          else:
            raiz.direita = self.rotacaoDireita(raiz.direita)
            return self.rotacaoEsquerda(raiz)
        return raiz





    #insira o restante do código aqui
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
    minhaArvore = arvoreAVL()
    chaves = [10,100,20,50,17]
    raiz = None
    for chave in chaves:
        raiz = minhaArvore.inserir_elemento(raiz, chave)
    minhaArvore.printArvore(raiz,"",False,True)

    minhaArvore.excluirElemento(raiz, 10)
    minhaArvore.printArvore(raiz, "", False, True)


if  __name__ == '__main__':
    main()






