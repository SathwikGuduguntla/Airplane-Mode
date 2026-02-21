import frappe
import random
import string

def execute():
    
    frappe.reload_doc('airport_management', 'doctype', 'airplane_ticket')
    
   
    docs = frappe.get_all('Airplane Ticket', fields=['name'])
    
   
    used_seats = set()

    for d in docs:
        unique_found = False
        seat_id = ""
        
        while not unique_found:
            letter = random.choice(string.ascii_uppercase)
            number = random.randint(1, 100)
            seat_id = f"{letter}{number}"

            if seat_id not in used_seats:
                used_seats.add(seat_id)
                unique_found = True

     
        frappe.db.set_value("Airplane Ticket", d.name, "seat", seat_id, update_modified=False)

  
    frappe.db.commit()
