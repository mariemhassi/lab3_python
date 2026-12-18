# bibliotheque.py

class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")


class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")


class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")


# ---------- Test ----------
if __name__ == "__main__":
    import io
    from contextlib import redirect_stdout

    docs = [
        Livre("1984", 1949, "George Orwell"),
        Magazine("Science & Vie", 2023, 456),
        Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
    ]

    for d in docs:
        d.afficher()

    # Vérifications : on capture ce qui est affiché
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        for d in docs:
            d.afficher()
    assert tampon.getvalue().splitlines() == [
        "Livre: 1984 par George Orwell (1949)",
        "Magazine: Science & Vie No. 456 (2023)",
        "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)",
    ]

    # Héritage et polymorphisme
    assert all(isinstance(d, Document) for d in docs)
    assert [type(d).__name__ for d in docs] == ["Livre", "Magazine", "Livre"]
    assert docs[0].auteur == "George Orwell" and docs[1].numero == 456

    # Un Document générique garde son propre affichage
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        Document("Notice", 2020).afficher()
    assert tampon.getvalue() == "Notice (2020)\n"

    print("Tous les tests sont passés.")