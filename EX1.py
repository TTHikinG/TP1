class CompteurPage:
    # Attribut de classe : total des visites globales
    total_visites = 0

    def __init__(self, url: str):
        self.url = url
        # Incrémenter l'attribut de classe à chaque instanciation
        CompteurPage.total_visites += 1
        # Extension : attribut d'instance pour les visites par page
        self.visites_par_page = 0

    def afficher_stats(self) -> str:
        # Retourner la phrase demandée, avec extension pour inclure les visites par page
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites} — visites par page : {self.visites_par_page}"

    # Extension : méthode pour incrémenter les visites par page
    def enregistrer_lecture(self):
        self.visites_par_page += 1


# Script de test (tout dans le même fichier)
if __name__ == "__main__":
    # Création des instances
    p1 = CompteurPage("https://example.com/")
    p2 = CompteurPage("https://example.com/blog")
    p3 = CompteurPage("https://example.com/contact")

    # Vérification : total_visites devrait être 3 après la troisième instanciation
    print(f"Total visites globales après création : {CompteurPage.total_visites}")  # Devrait afficher 3

    # Extension : Simuler des lectures sur chaque page
    p1.enregistrer_lecture()  # p1 a maintenant 1 visite par page
    p1.enregistrer_lecture()  # p1 a maintenant 2 visites par page
    p2.enregistrer_lecture()  # p2 a maintenant 1 visite par page
    p3.enregistrer_lecture()  # p3 a maintenant 1 visite par page
    p3.enregistrer_lecture()  # p3 a maintenant 2 visites par page

    # Affichage des stats pour chaque page
    for p in (p1, p2, p3):
        print(p.afficher_stats())