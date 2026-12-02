from abc import ABC, abstractmethod


class StrategieTri(ABC):

    @abstractmethod
    def trier(self, produits: list) -> list:
        """Trie une liste de produits.

        Args:
            produits : la liste des produits (jeux, DLC et bundles)

        Returns:
            une nouvelle liste triée
        """
        pass