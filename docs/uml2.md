```mermaid
classDiagram
    direction TB

    %% ===== Patron Composite =====
    class Composant {
        <<abstract>>
        +int id
        +str nom
        +str description
        +float prix
        +int nb_ventes
        +str image_url
        +prix_brut()* float
        +prix_total() float
        +nb_items()* int
        +est_bundle()* bool
    }
    class Feuille {
        <<abstract>>
        +prix_brut() float
        +nb_items() int
        +est_bundle() bool
    }
    class Composite {
        <<abstract>>
        +float rabais
        -list~Composant~ _enfants
        +enfants() list~Composant~
        +ajouter(enfant: Composant) None
        +prix_brut() float
        +nb_items() int
        +est_bundle() bool
    }
    class ProduitNumerique
    class Bundle

    Composant <|-- Feuille
    Composant <|-- Composite
    Feuille <|-- ProduitNumerique
    Composite <|-- Bundle
    Composite o-- "0..*" Composant : _enfants

    %% ===== Catalogue =====
    class Catalogue {
        -dict~int, Composant~ _produits
        -_charger(chemin: str) None
        +tous() list~Composant~
        +obtenir(id: int) Composant
        +afficher_produits(tri: StrategieTri, affichage: StrategieAffichage) list~dict~
    }
    Catalogue o-- "0..*" Composant
    Catalogue ..> ProduitNumerique : crée
    Catalogue ..> Bundle : crée

    %% ===== Stratégie : tri =====
    class StrategieTri {
        <<abstract>>
        +trier(produits: list)* list
    }
    class TriParNom {
        +trier(produits: list) list
    }
    class TriParPrix {
        +trier(produits: list) list
    }
    class TriParPopularite {
        +trier(produits: list) list
    }
    StrategieTri <|-- TriParNom
    StrategieTri <|-- TriParPrix
    StrategieTri <|-- TriParPopularite
    Catalogue ..> StrategieTri : utilise

    %% ===== Stratégie : affichage =====
    class StrategieAffichage {
        <<abstract>>
        +afficher(produits: list)* list~dict~
    }
    class AffichageCompact {
        +afficher(produits: list) list~dict~
    }
    class AffichageDetaille {
        +afficher(produits: list) list~dict~
    }
    StrategieAffichage <|-- AffichageCompact
    StrategieAffichage <|-- AffichageDetaille
    Catalogue ..> StrategieAffichage : utilise
```