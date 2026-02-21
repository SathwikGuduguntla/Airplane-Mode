// Copyright (c) 2026, sathwik and contributors
// For license information, please see license.txt

frappe.ui.form.on('Airline',{
    refresh: function(frm) {
        if (frm.doc.website) {
            frm.add_custom_button(__('Visit Website'), function() {
                window.open(frm.doc.website, '_blank');
            });
            frm.sidebar.add_user_action(__('Visit Website'), function() {
                window.open(frm.doc.website, '_blank');
            });
        
        }
    }
})