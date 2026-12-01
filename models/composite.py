from abc import ABC
from models.composant import Composant

class Composite(Composant, ABC):
    def __init__(self, id, nom, description, prix, nb_ventes, image_url, rabais=0.0):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.rabais = rabais
        self._enfants: list[Composant] = []

    @property
    def enfants(self) -> list[Composant]:
        return list(self._enfants)

    def ajouter(self, enfant: Composant) -> None:
        self._enfants.append(enfant)

    # prix_brut est le prix exact que les Parents utilisent pour ajouter aux Enfants
    def prix_brut(self) -> float:
        return sum(e.prix_brut() for e in self._enfants) * (1 - self.rabais)

    def nb_items(self) -> int:
        return sum(e.nb_items() for e in self._enfants)

    def est_bundle(self) -> bool:
        return True