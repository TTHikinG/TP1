class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock
    
    def valeur_stock(self):
        return self.prix_ht * self.stock
    
    def __str__(self):
        return f"Réf {self.reference} — {self.designation} : {self.stock} unités à {self.prix_ht} € HT"


# Code principal simplifié
art1 = Article("A001", "Livre", 10.0, 100)
art2 = Article("A002", "Cahier", 5.0, 200)
art3 = Article("A003", "Stylo", 2.0, 500)

# Affichage
print(art1)
print(art2)
print(art3)

# Calcul total
total = art1.valeur_stock() + art2.valeur_stock() + art3.valeur_stock()
print(f"\nValeur totale: {total} €")