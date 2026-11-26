from unittest import TestCase

import numpy as np

from metachem.JAMAChem.Particles import Bondpoint, JAMParticle, elements
from metachem.JAMAChem.Particles.JAMElement import JAMElement, PeriodicTable


class TestJAMElement(TestCase):

    def test_table_length(self):
        self.assertIsInstance(PeriodicTable, list)
        self.assertEqual(len(elements), len(PeriodicTable))

    def test_table_types(self):
        for element in PeriodicTable:
            self.assertIsInstance(element, JAMElement)
            self.assertIsInstance(element, JAMParticle)

    def test_table_matches_reference(self):
        self.assertEqual(list(elements.keys()), [element.id for element in PeriodicTable])
        for element in PeriodicTable:
            self.assertIs(elements[element.id], element.matrix)

    def test_bond_points_are_eigenpairs(self):
        for element in PeriodicTable:
            self.assertEqual(len(element.matrix), len(element.bond_points))
            for bp in element.bond_points:
                self.assertIsInstance(bp, Bondpoint)
                self.assertFalse(bp.engaged)
                self.assertTrue(np.allclose(element.matrix @ bp.vector, bp.value * bp.vector), element.id)

    def test_bond_points_vectors_orthonormal(self):
        for element in PeriodicTable:
            vectors = np.array([bp.vector for bp in element.bond_points]).T
            self.assertTrue(np.allclose(vectors.conj().T @ vectors, np.eye(len(vectors))), element.id)

    def test_bond_points_known_values(self):
        element = next(e for e in PeriodicTable if e.id == "XXc")
        values = [bp.value for bp in element.bond_points]
        self.assertTrue(np.allclose(values, [-np.sqrt(5), -1, np.sqrt(5)]))

    def test_gen_bond_points_identity(self):
        element = next(e for e in PeriodicTable if e.id == "Nf")
        self.assertTrue(np.allclose([bp.value for bp in element.bond_points], [1, 1, 1]))

    def test_weights(self):
        weights = {element.id: element.weight for element in PeriodicTable}
        self.assertEqual(13, weights["Nf"])
        self.assertEqual(3308, weights["QQa"])
        self.assertEqual(3311, weights["VVmm"])
        self.assertEqual(len(weights), len(set(weights.values())))

    def test_normalised_bond_values(self):
        for label, expected in {"QQa": [-2, 0, 3], "VVmm": [-np.sqrt(6), -1, np.sqrt(6)]}.items():
            element = next(e for e in PeriodicTable if e.id == label)
            trace = np.trace(element.matrix).real
            values = sorted(bp.value / trace for bp in element.bond_points)
            self.assertTrue(np.allclose(values, sorted(np.array(expected) / trace)), label)

