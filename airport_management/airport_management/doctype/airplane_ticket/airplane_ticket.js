// Copyright (c) 2026, sathwik and contributors
// For license information, please see license.txt

frappe.ui.form.on('Airplane Ticket', {
    refresh: function(frm) {
        

        frm.add_custom_button(__('Set Seat Number'), function() {
            // THIS part only runs when you CLICK the button
            
            frappe.prompt([
                {
                    label: 'Enter Seat Number',
                    fieldname: 'new_seat_val',
                    fieldtype: 'Data',
                    reqd: 1
                }
            ], (values) => {
                frm.set_value('seat', values.new_seat_val);
            }, __('Seat Selection'), __('Asign Seat'));

        }, __('Actions')); 
    }
});
