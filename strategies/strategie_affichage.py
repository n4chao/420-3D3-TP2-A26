from abc import ABC, abstractmethod


class StrategieAffichage(ABC):

    @abstractmethod
    def afficher(self, produits: list) -> list[dict]:
        """Transforme les produits en données prêtes pour le template.

        Args:
            produits : la liste des produits (déjà triée)

        Returns:
            une liste de dictionnaires, un par produit
        """
        pass