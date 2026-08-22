from crud.ajoute import ajoute_to_contacts
from crud.affichage import afficher_contacts
from crud.supprime import supprimer_contact
from crud.sauvgarder import sauvgarder_json , suavgarder_txt
import sys
import json
import os

def charger_contacts():
    if os.path.exists("contacts.json"):
        try:
            with open("contacts.json", "r") as f:
                return json.load(f)
        except:
            pass
    return []

contacts = charger_contacts()
def menu():
    while True:
        print("\n ================================")
        print("1. ajouter un contact")
        print("2. afficher les contacts")
        print("3. supprimer un contact")
        print("4. sauvgarder contacts json")
        print("5. sauvgarder contacts txt")
        print("6. quitter")
        print(" ================================")
        
        choix = input("votre choix: ")
        switch(choix)


def switch(choix):
    match (choix):
        case "1":
            contacts.append(ajoute_to_contacts(contacts))
        case "2":
            afficher_contacts(contacts)
        case "3":
            supprimer_contact(contacts)
        case "4":
            sauvgarder_json(contacts)
        case "5":
            suavgarder_txt(contacts)
        case "6":
            sys.exit()
        case _:
            print("choix invalide.")

if __name__ == "__main__":
    menu()
    