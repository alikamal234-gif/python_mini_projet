import json

def sauvgarder_json(contacts):
    with open("contacts.json", "w") as f:
        json.dump(contacts, f,indent=4)
    print("contact sauvegarde sucess")
    
def suavgarder_txt(contacts):
    with open("contacts.txt" , "w") as f:
        for contact in contacts:
            f.write(contact['id'] + " " + contact['nom'] + " " + contact['telephone'] + " " + contact['email']  + "\n")
    print("contact sauvegarde sucess")
    