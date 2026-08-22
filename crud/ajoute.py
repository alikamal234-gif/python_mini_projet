
from crud.sauvgarder import sauvgarder_json , suavgarder_txt
def ajoute_to_contacts(contacts):
    contact = {}
    id = generate_id(contacts)
    while True:
        nom = input("nom : ")
        telephone = input("telephone : ")
        email = input("email : ")
        if nom and telephone and email:
            contact = {"id": id, "nom": nom, "telephone": telephone, "email": email}
            print("contact ajoute sucess")
            sauvgarder_json(contacts)
            suavgarder_txt(contacts)
            return contact

def generate_id(contacts):
    if not contacts:
        return 1
    else:
        return len(contacts) + 1