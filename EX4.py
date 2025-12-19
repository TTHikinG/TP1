from math import pi

class Cercle:
    def __init__(self, rayon):
        self._rayon = rayon
        if rayon <= 0:
            raise ValueError("Rayon doit être > 0")
    
    @property
    def rayon(self):
        return self._rayon
    
    @rayon.setter
    def rayon(self, valeur):
        if valeur <= 0:
            raise ValueError("Rayon doit être > 0")
        self._rayon = valeur
    
    @property
    def perimetre(self):
        return 2 * pi * self._rayon
    
    @property
    def surface(self):
        return pi * self._rayon ** 2
    
    def agrandir(self, pourcentage):
        self.rayon = self._rayon * (1 + pourcentage/100)


# Test simple
if __name__ == "__main__":
    c = Cercle(3)
    print(f"Périmètre: {c.perimetre}")
    print(f"Surface: {c.surface}")
    
    try:
        c.rayon = -5
    except ValueError as e:
        print(f"Erreur: {e}")
    
    c.agrandir(50)
    print(f"Nouveau rayon après +50%: {c.rayon}")