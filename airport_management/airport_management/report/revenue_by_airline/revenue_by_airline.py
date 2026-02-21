# Copyright (c) 2026, sathwik and contributors
# For license information, please see license.txt



import frappe
from frappe import _

def execute(filters=None):
  
    columns = [
        {"label": _("Airline"), "fieldname": "airline", "fieldtype": "Link", "options": "Airline", "width": 200},
        {"label": _("Revenue"), "fieldname": "revenue", "fieldtype": "Currency", "width": 150}
    ]

   
    airlines = frappe.get_all("Airline", fields=["name"])
    revenue_map = {airline.name: 0.0 for airline in airlines}

  
    airplanes = frappe.get_all("Airplane", fields=["name", "airline"])
    airplane_to_airline = {a.name: a.airline for a in airplanes}

    
    flights = frappe.get_all("Airplane Flight", fields=["name", "airplane"])
    flight_to_airline = {f.name: airplane_to_airline.get(f.airplane) for f in flights}

   
    tickets = frappe.get_all(
        "Airplane Ticket",
        fields=["flight", "total_amount"]
    )

   
    for ticket in tickets:
        airline_name = flight_to_airline.get(ticket.flight)
        if airline_name in revenue_map:
            revenue_map[airline_name] += float(ticket.total_amount or 0)

   
    data = sorted(
        [{"airline": k, "revenue": v} for k, v in revenue_map.items()],
        key=lambda x: x['revenue'], 
        reverse=True
    )

   
    total_revenue = sum(row["revenue"] for row in data)
    
    chart = {
        "data": {
            "labels": [d["airline"] for d in data if d["revenue"] > 0],
            "datasets": [{"values": [d["revenue"] for d in data if d["revenue"] > 0]}]
        },
        "type": "donut",
        "height": 250
    }

    report_summary = [{
        "value": total_revenue,
        "label": _("Total Revenue"),
        "datatype": "Currency",
        "indicator": "Green"
    }]

    return columns, data, None, chart, report_summary
