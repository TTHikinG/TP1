class Contact:
    def __init__(self, nom, telephone, email):
        self.nom = nom
        self.telephone = telephone
        self.email = email
    
    @property
    def initiale(self):
        return self.nom[0].upper()


class Carnet:
    def __init__(self):
        self._contacts = []
    
    @property
    def nombre_contacts(self):
        return len(self._contacts)
    
    def ajouter(self, contact):
        self._contacts.append(contact)
    
    def recherche(self, fragment):
        """Retourne les contacts dont le nom contient le fragment"""
        resultats = []
        for contact in self._contacts:
            if fragment.lower() in contact.nom.lower():
                resultats.append(contact)
        return resultats


# Test simple
if __name__ == "__main__":
    c = Carnet()
    c.ajouter(Contact("Amina Saidi", "0612345678", "amina@example.com"))
    c.ajouter(Contact("Youssef Belkhou", "0699988877", "youssef@example.com"))
    c.ajouter(Contact("Said Toumi", "0677001122", "said@example.com"))
    
    print(f"Nombre de contacts: {c.nombre_contacts}")
    
    # Recherche
    resultats = c.recherche("sa")
    for contact in resultats:
        print(f"{contact.nom} | {contact.telephone}")