# employes.py

class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"


class Manager(Employe):
    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self):
        return self.salaire_base + self.prime


class Developpeur(Employe):
    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self):
        bonus = 500 if self.technologie == 'Python' else 300
        return self.salaire_base + bonus


# ---------- Exécution de test ----------
if __name__ == '__main__':
    e = Employe("Alice", 2000)
    m = Manager("Bob", 2500, 800)
    d = Developpeur("Charlie", 2200, "Python")

    for personne in [e, m, d]:
        print(personne)

    # Vérifications
    assert e.salaire_total() == 2000
    assert m.salaire_total() == 3300
    assert d.salaire_total() == 2700
    assert str(m) == "Bob gagne 3300 €"

    # Relations d'héritage
    assert isinstance(m, Employe) and isinstance(d, Employe)
    assert not isinstance(m, Developpeur)
    assert issubclass(Manager, Employe) and issubclass(Developpeur, Employe)
    assert Manager.__mro__[1] is Employe

    # Polymorphisme : même appel, comportement propre à chaque classe
    assert sum(p.salaire_total() for p in [e, m, d]) == 8000

    # Les attributs de la classe mère sont bien initialisés via super()
    assert m.nom == "Bob" and m.salaire_base == 2500 and m.prime == 800
    assert d.technologie == "Python"

    # Un développeur non-Python reçoit le bonus de 300
    assert Developpeur("Dina", 2000, "Java").salaire_total() == 2300

    print("Tous les tests sont passés.")