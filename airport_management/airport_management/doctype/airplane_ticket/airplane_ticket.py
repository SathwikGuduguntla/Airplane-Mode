# Copyright (c) 2026, sathwik and contributors
# For license information, please see license.txt

import frappe
import random
import string
from frappe.model.document import Document

class AirplaneTicket(Document):
    def validate(self):

        airplane_capacity = frappe.db.get_value("Airplane", 
            frappe.db.get_value("Airplane Flight", self.flight, "airplane"), 
            "capacity") or 0

       
        current_ticket_count = frappe.db.count("Airplane Ticket", {
            "flight": self.flight,
            "name": ["!=", self.name]
        })

       
        if current_ticket_count >= airplane_capacity:
            frappe.throw(f"Flight {self.flight} is full (Capacity: {airplane_capacity})")

        self.calculate_total()

    def before_insert(self):
        if not self.seat:
            self.assign_unique_seat()

    def calculate_total(self):
        total = sum(item.amount for item in self.get("add_ons") or [])
        self.total_amount = total + (self.flight_price or 0)

    def assign_unique_seat(self):
        occupied_seats = frappe.get_all("Airplane Ticket", filters={"flight": self.flight}, pluck="seat")
        while True:
            seat_id = f"{random.randint(1, 100)}{random.choice(string.ascii_uppercase[:5])}"
            if seat_id not in occupied_seats:
                self.seat = seat_id
                break
