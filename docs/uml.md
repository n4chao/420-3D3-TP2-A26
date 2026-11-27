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
        +prix_total()* float
        +nb_items()* int
        +est_bundle()* bool
    }
    class Feuille {
        <<abstract>>
        +prix_total() float
        +nb_items() int
        +est_bundle() bool
    }
    class Composite {
        <<abstract>>
        +float rabais
        -list~Composant~ enfants
        +ajouter(enfant: Composant) None
        +prix_total() float
        +nb_items() int
        +est_bundle() bool
    }
    class ProduitNumerique
    class Bundle

    Composant <|-- Feuille
    Composant <|-- Composite
    Feuille <|-- ProduitNumerique
    Composite <|-- Bundle
    Composite o-- "0..*" Composant : enfants

    %% ===== Catalogue =====
    class Catalogue {
        -dict~int, Composant~ _produits
        +tous() list~Composant~
        +obtenir(id: int) Composant
        +afficher_produits(tri: StrategieTri, affichage: StrategieAffichage) list~dict~
    }
    Catalogue o-- "0..*" Composant

    %% ===== Strategie : tri =====
    class StrategieTri {
        <<abstract>>
        +trier(produits: list~Composant~)* list~Composant~
    }
    class TriParNom {
        +trier(produits) list~Composant~
    }
    class TriParPrix {
        +trier(produits) list~Composant~
    }
    class TriParPopularite {
        +trier(produits) list~Composant~
    }
    StrategieTri <|-- TriParNom
    StrategieTri <|-- TriParPrix
    StrategieTri <|-- TriParPopularite
    Catalogue ..> StrategieTri : utilise

    %% ===== Strategie : affichage =====
    class StrategieAffichage {
        <<abstract>>
        +formater(produits: list~Composant~)* list~dict~
    }
    class AffichageCompact {
        +formater(produits) list~dict~
    }
    class AffichageDetaille {
        +formater(produits) list~dict~
    }
    StrategieAffichage <|-- AffichageCompact
    StrategieAffichage <|-- AffichageDetaille
    Catalogue ..> StrategieAffichage : utilise



```mermaid