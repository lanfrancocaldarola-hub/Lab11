from collections import deque
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._id_map = {}

    def build_graph(self, year: int):
        self.G.clear()
        stazioni = DAO.get_all_stazioni()
        self._id_map = {s.id: s for s in stazioni}

        tratte = DAO.get_tratte_fino_anno(year)
        for t in tratte:
            u = self._id_map.get(t.id_stazione1)
            v = self._id_map.get(t.id_stazione2)
            if u is not None and v is not None:
                self.G.add_edge(u, v)

    def get_nodes(self):
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        return self.G.degree(node)

    def get_num_connected_components(self):
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        return a

    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes())
        nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            nodo = da_visitare.popleft()
            if nodo not in visitati:
                visitati.append(nodo)
                for vicino in self.G.neighbors(nodo):
                    if vicino not in visitati and vicino not in da_visitare:
                        da_visitare.append(vicino)

        visitati.remove(start)
        return visitati