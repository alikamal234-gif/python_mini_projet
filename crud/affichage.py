def afficher_contacts(contacts):
    print("\n--- liste des contacts ---")
    
    for contact in contacts:
        print(f"id: {contact['id']} | nom: {contact['nom']} | telephone: {contact['telephone']} | email: {contact['email']}")
