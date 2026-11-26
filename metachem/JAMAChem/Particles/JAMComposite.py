"""
Like Elements these are constant objects that represent the broader definition of the composite

Has a tree of bonds that dictates its matrix

A matrix that defines its molecular properties

Has a graph of its atomic structure defining its atomic bond availability

The combination of these representations defines a unique composite
"""
from metachem.JAMAChem.Particles import JAMParticle

class JAMComposite(JAMParticle):

    def __init__(self, mat, bond_points, elements, size, weight, tree, graph, labels):
        super().__init__(mat, bond_points, None, elements, size, weight)
        self.tree = tree
        self.graph = graph
        self.labels = labels
        self.id = hash([tree, graph, labels])

class BondTree:

    def __init__(self, bond_tree1, bond_tree2):
        pass

class BondGraph:

    def __init__(self, graph1, graph2, node1, node2):
        pass