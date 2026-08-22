
from crud.affichage import afficher_contacts
from crud.sauvgarder import sauvgarder_json , suavgarder_txt
def supprimer_contact(contacts):
    id = input("id : ")
    
    try:
        id = int(id)
    except ValueError:
        print("id doit etre un nombre")
        return
        
    for contact in contacts:
        if int(contact['id']) == id:
            contacts.remove(contact)
            print("contact supprimé.")
            sauvgarder_json(contacts)
            suavgarder_txt(contacts)
            return
    else:
        print("contact non trouver")
