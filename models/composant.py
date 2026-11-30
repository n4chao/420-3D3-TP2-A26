from abc import ABC, abstractmethod

class Composant(ABC):
    def __init__(self, id, nom, description, prix, nb_ventes, image_url):
        self.id = id
        self.nom = nom
        self.description = description
        self.prix = prix
        self.nb_ventes = nb_ventes
        self.image_url = image_url

    @abstractmethod
    def prix_brut(self) -> float:
        pass

    def prix_total(self) -> float:
        return round(self.prix_brut(), 2)

    @abstractmethod
    def nb_items(self) -> int:
        pass

    @abstractmethod
    def est_bundle(self) -> bool:
        pass