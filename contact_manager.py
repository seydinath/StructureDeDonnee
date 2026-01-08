"""
Système de gestion des contacts
Combine:
- Liste doublement chaînée pour affichage avant/arrière
- Table de hachage (dictionnaire) pour recherche rapide par nom
- Recherche de sous-chaîne naïve
"""


class Contact:
    """Classe représentant un contact avec nom et numéro de téléphone"""
    
    def __init__(self, nom, telephone):
        self.nom = nom
        self.telephone = telephone
    
    def __str__(self):
        return f"{self.nom} - {self.telephone}"
    
    def __repr__(self):
        return f"Contact('{self.nom}', '{self.telephone}')"


class NoeudContact:
    """Nœud pour la liste doublement chaînée"""
    
    def __init__(self, contact):
        self.contact = contact
        self.suivant = None
        self.precedent = None


class ListeDoublementChainee:
    """Liste doublement chaînée pour stocker les contacts dans l'ordre d'insertion"""
    
    def __init__(self):
        self.tete = None
        self.queue = None
        self.taille = 0
    
    def ajouter(self, contact):
        """Ajouter un contact à la fin de la liste"""
        nouveau_noeud = NoeudContact(contact)
        
        if self.tete is None:
            # La liste est vide
            self.tete = nouveau_noeud
            self.queue = nouveau_noeud
        else:
            # Ajouter à la fin
            self.queue.suivant = nouveau_noeud
            nouveau_noeud.precedent = self.queue
            self.queue = nouveau_noeud
        
        self.taille += 1
        return nouveau_noeud
    
    def afficher_avant(self):
        """Afficher tous les contacts de la tête à la queue (ordre avant)"""
        contacts = []
        noeud_courant = self.tete
        
        while noeud_courant is not None:
            contacts.append(str(noeud_courant.contact))
            noeud_courant = noeud_courant.suivant
        
        return contacts
    
    def afficher_arriere(self):
        """Afficher tous les contacts de la queue à la tête (ordre arrière)"""
        contacts = []
        noeud_courant = self.queue
        
        while noeud_courant is not None:
            contacts.append(str(noeud_courant.contact))
            noeud_courant = noeud_courant.precedent
        
        return contacts


class RechercheChaine:
    """Classe pour implémenter la recherche de sous-chaîne"""
    
    @staticmethod
    def recherche_naive(texte, motif):
        """
        Recherche naïve de motif dans texte
        Retourne True si le motif est trouvé, False sinon
        """
        if len(motif) == 0:
            return True
        
        if len(motif) > len(texte):
            return False
        
        # Chercher le motif à chaque position du texte
        for i in range(len(texte) - len(motif) + 1):
            if texte[i:i + len(motif)].lower() == motif.lower():
                return True
        
        return False
    
    @staticmethod
    def recherche_kmp(texte, motif):
        """
        Recherche KMP (Knuth-Morris-Pratt) de motif dans texte
        Retourne True si le motif est trouvé, False sinon
        """
        if len(motif) == 0:
            return True
        
        texte = texte.lower()
        motif = motif.lower()
        
        # Construire la table de préfixes
        def construire_table_prefixes(motif):
            m = len(motif)
            table = [0] * m
            j = 0
            
            for i in range(1, m):
                while j > 0 and motif[i] != motif[j]:
                    j = table[j - 1]
                
                if motif[i] == motif[j]:
                    j += 1
                
                table[i] = j
            
            return table
        
        table = construire_table_prefixes(motif)
        j = 0
        
        for i in range(len(texte)):
            while j > 0 and texte[i] != motif[j]:
                j = table[j - 1]
            
            if texte[i] == motif[j]:
                j += 1
            
            if j == len(motif):
                return True
        
        return False


class GestionnaireContacts:
    """Gestionnaire principal des contacts"""
    
    def __init__(self, utiliser_kmp=False):
        self.liste_chainee = ListeDoublementChainee()
        self.table_hachage = {}  # Dictionnaire pour recherche rapide par nom
        self.utiliser_kmp = utiliser_kmp
        self.algorithme_recherche = RechercheChaine.recherche_kmp if utiliser_kmp else RechercheChaine.recherche_naive
    
    def ajouter_contact(self, nom, telephone):
        """Ajouter un nouveau contact"""
        # Vérifier si le contact existe déjà
        if nom.lower() in self.table_hachage:
            return False, f"Un contact avec le nom '{nom}' existe déjà."
        
        # Créer le contact
        contact = Contact(nom, telephone)
        
        # Ajouter à la liste doublement chaînée
        noeud = self.liste_chainee.ajouter(contact)
        
        # Ajouter à la table de hachage
        self.table_hachage[nom.lower()] = contact
        
        return True, f"Contact '{nom}' ajouté avec succès."
    
    def rechercher_par_nom(self, nom):
        """Recherche rapide par nom exact (table de hachage)"""
        contact = self.table_hachage.get(nom.lower())
        
        if contact:
            return [contact]
        else:
            return []
    
    def rechercher_par_mot_cle(self, mot_cle):
        """
        Recherche par sous-chaîne dans les noms des contacts
        Utilise l'algorithme naïf ou KMP selon la configuration
        """
        resultats = []
        noeud_courant = self.liste_chainee.tete
        
        while noeud_courant is not None:
            if self.algorithme_recherche(noeud_courant.contact.nom, mot_cle):
                resultats.append(noeud_courant.contact)
            noeud_courant = noeud_courant.suivant
        
        return resultats
    
    def afficher_tous_avant(self):
        """Afficher tous les contacts (ordre avant)"""
        return self.liste_chainee.afficher_avant()
    
    def afficher_tous_arriere(self):
        """Afficher tous les contacts (ordre arrière)"""
        return self.liste_chainee.afficher_arriere()
    
    def nombre_contacts(self):
        """Retourner le nombre de contacts"""
        return self.liste_chainee.taille


def afficher_menu():
    """Afficher le menu principal"""
    print("\n" + "="*50)
    print("SYSTÈME DE GESTION DES CONTACTS")
    print("="*50)
    print("1. Ajouter un contact")
    print("2. Recherche par mot-clé (correspondance de sous-chaîne)")
    print("3. Recherche par nom exact (table de hachage)")
    print("4. Afficher tous les contacts (Suivant)")
    print("5. Afficher tous les contacts (retour arrière)")
    print("6. Afficher le nombre de contacts")
    print("7. Quitter")
    print("="*50)


def main():
    """Fonction principale pour le menu interactif"""
    gestionnaire = GestionnaireContacts(utiliser_kmp=False)  # Utiliser recherche naïve
    
    while True:
        afficher_menu()
        option = input("Saisissez l'option : ").strip()
        
        if option == "1":
            # Ajouter un contact
            print("\n--- Ajouter un contact ---")
            nom = input("Nom : ").strip()
            
            if not nom:
                print("⚠️ Le nom ne peut pas être vide.")
                continue
            
            telephone = input("Téléphone : ").strip()
            
            if not telephone:
                print("⚠️ Le numéro de téléphone ne peut pas être vide.")
                continue
            
            succes, message = gestionnaire.ajouter_contact(nom, telephone)
            
            if succes:
                print(f"✓ {message}")
            else:
                print(f"✗ {message}")
        
        elif option == "2":
            # Recherche par mot-clé
            print("\n--- Recherche par mot-clé ---")
            mot_cle = input("Mot-clé de recherche : ").strip()
            
            if not mot_cle:
                print("⚠️ Le mot-clé ne peut pas être vide.")
                continue
            
            resultats = gestionnaire.rechercher_par_mot_cle(mot_cle)
            
            if resultats:
                print(f"\n✓ {len(resultats)} correspondance(s) trouvée(s) :")
                for contact in resultats:
                    print(f"  → {contact}")
            else:
                print(f"✗ Aucune correspondance trouvée pour '{mot_cle}'.")
        
        elif option == "3":
            # Recherche par nom exact
            print("\n--- Recherche par nom exact ---")
            nom = input("Nom à rechercher : ").strip()
            
            if not nom:
                print("⚠️ Le nom ne peut pas être vide.")
                continue
            
            resultats = gestionnaire.rechercher_par_nom(nom)
            
            if resultats:
                print(f"\n✓ Contact trouvé :")
                for contact in resultats:
                    print(f"  → {contact}")
            else:
                print(f"✗ Contact '{nom}' non trouvé.")
        
        elif option == "4":
            # Afficher tous les contacts (avant)
            print("\n--- Afficher tous les contacts (Suivant) ---")
            
            if gestionnaire.nombre_contacts() == 0:
                print("⚠️ Aucun contact enregistré.")
            else:
                contacts = gestionnaire.afficher_tous_avant()
                print(f"\n✓ {len(contacts)} contact(s) :\n")
                for i, contact in enumerate(contacts, 1):
                    print(f"  {i}. {contact}")
        
        elif option == "5":
            # Afficher tous les contacts (arrière)
            print("\n--- Afficher tous les contacts (retour arrière) ---")
            
            if gestionnaire.nombre_contacts() == 0:
                print("⚠️ Aucun contact enregistré.")
            else:
                contacts = gestionnaire.afficher_tous_arriere()
                print(f"\n✓ {len(contacts)} contact(s) (ordre inverse) :\n")
                for i, contact in enumerate(contacts, 1):
                    print(f"  {i}. {contact}")
        
        elif option == "6":
            # Afficher le nombre de contacts
            nombre = gestionnaire.nombre_contacts()
            print(f"\n✓ Nombre total de contacts : {nombre}")
        
        elif option == "7":
            # Quitter
            print("\n👋 Au revoir !")
            break
        
        else:
            print("⚠️ Option invalide. Veuillez sélectionner une option entre 1 et 7.")


if __name__ == "__main__":
    main()
