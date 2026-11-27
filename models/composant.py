from abc import ABC, abstractmethod

class Composant(ABC):

    def __init__(self, nom: str):
        self.nom = nom
