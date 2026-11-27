from models.composant import Composant
from abc import ABC, abstractmethod

class Composite(Composant):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._enfants = list[Composant] = []

    def ajouter(self, composant: Composant):
        self._enfants.append(composant)

    