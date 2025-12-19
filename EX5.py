from datetime import datetime
from time import sleep

class JournalTaches:
    def __init__(self, fichier="journal.txt"):
        self.fichier = fichier
    
    def __enter__(self):
        self.f = open(self.fichier, "a", encoding="utf-8")
        return self
    
    def enregistrer(self, tache):
        date_heure = datetime.now().isoformat()
        self.f.write(f"{date_heure} - {tache}\n")
        print(f"Enregistré: {tache}")
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        print("Journal fermé.")


# Test simple
if __name__ == "__main__":
    with JournalTaches() as journal:
        journal.enregistrer("Préparer la réunion")
        sleep(1)
        journal.enregistrer("Faire la revue de code")
        sleep(1)
        journal.enregistrer("Envoyer le rapport")