# Copyright (c) 2026, sathwik and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document # Add this line
from frappe.website.website_generator import WebsiteGenerator

class AirportShop(WebsiteGenerator):
    # This inherits from WebsiteGenerator, which in turn inherits from Document
    
    website_generator_field = "name"

    def get_context(self, context):
        context.no_cache = 1 
        if getattr(self, "airport", None): # Added safety check
            context.airport_info = frappe.get_doc("Airport", self.airport)
        return context

    def validate(self):
        # Generate the route automatically if it doesn't exist
        if not self.route:
            self.route = f"shops/{self.name.lower().replace(' ', '-')}"

