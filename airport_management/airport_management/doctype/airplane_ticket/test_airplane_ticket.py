# Copyright (c) 2026, sathwik and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase # or IntegrationTestCase in newer versions

class TestAirplaneTicket(FrappeTestCase):
    def setUp(self):
        # FrappeTestCase automatically handles transaction start/rollback
        super().setUp() 
        
        self.airplane = frappe.get_doc({
            "doctype": "Airplane",
            "airplane_name": "Test Plane",
            "capacity": 1
        }).insert()

        self.flight = frappe.get_doc({
            "doctype": "Airplane Flight",
            "airplane": self.airplane.name,
            "date": "2026-01-01",
            "time": "10:00:00"
        }).insert()

    def test_capacity_limit(self):
        # Create first ticket
        frappe.get_doc({
            "doctype": "Airplane Ticket",
            "flight": self.flight.name,
            "passenger_name": "P1",
            "seat": "1A"
        }).insert()

        # Attempt second ticket (Should Fail)
        ticket2 = frappe.get_doc({
            "doctype": "Airplane Ticket",
            "flight": self.flight.name,
            "passenger_name": "P2",
            "seat": "1B"
        })
        
        self.assertRaises(frappe.ValidationError, ticket2.insert)
