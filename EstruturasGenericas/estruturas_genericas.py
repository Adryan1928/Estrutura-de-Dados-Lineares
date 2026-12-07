from typing import Iterator, Optional


class No[T]:
    def __init__(self, valor: T) -> None:
        self.valor = valor
        self.proximo: Optional[No[T]] = None


class Pilha[T]:
    def __init__(self, capacidade: Optional[int] = None) -> None:
        if capacidade is not None and capacidade < 1:
            raise ValueError("A capacidade deve ser positiva.")
        self._topo: Optional[No[T]] = None
        self._tamanho = 0
        self._capacidade = capacidade

    def empilhar(self, valor: T) -> None:
        if self._capacidade is not None and self._tamanho == self._capacidade:
            raise OverflowError("A pilha está cheia.")

        novo = No(valor)
        novo.proximo = self._topo
        self._topo = novo
        self._tamanho += 1

    def desempilhar(self) -> T:
        if self._topo is None:
            raise IndexError("Não é possível desempilhar uma pilha vazia.")

        valor = self._topo.valor
        self._topo = self._topo.proximo
        self._tamanho -= 1
        return valor

    def topo(self) -> T:
        if self._topo is None:
            raise IndexError("A pilha está vazia.")
        return self._topo.valor

    def vazia(self) -> bool:
        return self._topo is None

    def __len__(self) -> int:
        return self._tamanho


class Fila[T]:
    def __init__(self, capacidade: Optional[int] = None) -> None:
        if capacidade is not None and capacidade < 1:
            raise ValueError("A capacidade deve ser positiva.")
        self._inicio: Optional[No[T]] = None
        self._fim: Optional[No[T]] = None
        self._tamanho = 0
        self._capacidade = capacidade

    def enfileirar(self, valor: T) -> None:
        if self._capacidade is not None and self._tamanho == self._capacidade:
            raise OverflowError("A fila está cheia.")

        novo = No(valor)
        if self._fim is None:
            self._inicio = novo
        else:
            self._fim.proximo = novo
        self._fim = novo
        self._tamanho += 1

    def desenfileirar(self) -> T:
        if self._inicio is None:
            raise IndexError("Não é possível desenfileirar uma fila vazia.")

        valor = self._inicio.valor
        self._inicio = self._inicio.proximo
        self._tamanho -= 1
        if self._inicio is None:
            self._fim = None
        return valor

    def frente(self) -> T:
        if self._inicio is None:
            raise IndexError("A fila está vazia.")
        return self._inicio.valor

    def vazia(self) -> bool:
        return self._inicio is None

    def __len__(self) -> int:
        return self._tamanho


class ListaEncadeada[T]:
    def __init__(self) -> None:
        self._inicio: Optional[No[T]] = None
        self._fim: Optional[No[T]] = None
        self._tamanho = 0

    def adicionar_inicio(self, valor: T) -> None:
        novo = No(valor)
        novo.proximo = self._inicio
        self._inicio = novo
        if self._fim is None:
            self._fim = novo
        self._tamanho += 1

    def adicionar_fim(self, valor: T) -> None:
        novo = No(valor)
        if self._fim is None:
            self._inicio = novo
        else:
            self._fim.proximo = novo
        self._fim = novo
        self._tamanho += 1

    def obter(self, indice: int) -> T:
        if indice < 0 or indice >= self._tamanho:
            raise IndexError("Índice fora da lista.")

        atual = self._inicio
        for _ in range(indice):
            assert atual is not None
            atual = atual.proximo

        assert atual is not None
        return atual.valor

    def remover(self, valor: T) -> bool:
        """Remove a primeira ocorrência de valor e informa se a encontrou."""
        anterior: Optional[No[T]] = None
        atual = self._inicio

        while atual is not None:
            if atual.valor == valor:
                if anterior is None:
                    self._inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo

                if atual is self._fim:
                    self._fim = anterior
                self._tamanho -= 1
                return True
            anterior = atual
            atual = atual.proximo
        return False

    def vazia(self) -> bool:
        return self._inicio is None

    def __len__(self) -> int:
        return self._tamanho

    def __iter__(self) -> Iterator[T]:
        atual = self._inicio
        while atual is not None:
            yield atual.valor
            atual = atual.proximo


def mostrar_exemplos() -> None:
    """Cria estruturas para valores de tipos diferentes e executa operações."""
    print("--- PILHAS ---")
    pilha_numeros: Pilha[int] = Pilha(capacidade=3)
    for numero in (10, 20, 30):
        pilha_numeros.empilhar(numero)
    print("Topo da pilha de inteiros:", pilha_numeros.topo())
    print("Removido:", pilha_numeros.desempilhar())
    print("Tamanho restante:", len(pilha_numeros))

    pilha_palavras: Pilha[str] = Pilha()
    pilha_palavras.empilhar("primeira")
    pilha_palavras.empilhar("segunda")
    print("Removido da pilha de textos:", pilha_palavras.desempilhar())

    print("\n--- FILAS ---")
    fila_clientes: Fila[str] = Fila()
    for cliente in ("Ana", "Bruno", "Carla"):
        fila_clientes.enfileirar(cliente)
    print("Primeiro da fila de textos:", fila_clientes.frente())
    print("Atendido:", fila_clientes.desenfileirar())
    print("Novo primeiro:", fila_clientes.frente())

    fila_medidas: Fila[float] = Fila(capacidade=2)
    fila_medidas.enfileirar(1.75)
    fila_medidas.enfileirar(2.30)
    print("Removido da fila de reais:", fila_medidas.desenfileirar())

    print("\n--- LISTAS ENCADEADAS ---")
    lista_numeros: ListaEncadeada[int] = ListaEncadeada()
    lista_numeros.adicionar_fim(10)
    lista_numeros.adicionar_fim(20)
    lista_numeros.adicionar_inicio(5)
    print("Lista de inteiros:", tuple(lista_numeros))
    print("Elemento do índice 1:", lista_numeros.obter(1))
    print("Removeu 10?", lista_numeros.remover(10))
    print("Após remoção:", tuple(lista_numeros))

    lista_tarefas: ListaEncadeada[str] = ListaEncadeada()
    lista_tarefas.adicionar_fim("estudar")
    lista_tarefas.adicionar_fim("revisar")
    print("Lista de textos:", tuple(lista_tarefas))


mostrar_exemplos()
