from abc import ABC
from models.composant import Composant

class Feuille(Composant, ABC):
    def prix_brut(self) -> float:
        return self.prix
    
    def nb_items(self) -> int:
        return 1
    
    def est_bundle(self) -> bool:
        return False