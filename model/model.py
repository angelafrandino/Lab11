from database.dao import DAO
import networkx as nx
from collections import deque


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = DAO.get_all_stazioni()
        self.id_map = {s.id: s for s in self.stazioni}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        tratte = DAO.get_tratte_fino_anno(year)
        for t in tratte:
            s1 = self.id_map[t.id_stazione1]
            s2 = self.id_map[t.id_stazione2]
            self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree[node]

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        #verifica che tutte le tecniche trovino stesso insieme di nodi
        assert set(a) == set(b) == set(c)

        return a

    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)
        raggiungibili = list(albero.nodes)
        raggiungibili.remove(start)
        return raggiungibili

    def get_reachable_iterative(self, start):
        visitati = {start}
        elenco_nodi = []
        da_visitare = deque([start])

        while da_visitare:
            corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:
                    visitati.add(vicino)
                    elenco_nodi.append(vicino)
                    da_visitare.append(vicino)

        return elenco_nodi

    def get_reachable_recursive(self, start):
        visitati = set()
        elenco_nodi = []

        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(start)
        elenco_nodi.remove(start)
        return elenco_nodi
