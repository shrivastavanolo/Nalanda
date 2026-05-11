# Copyright (c) 2026, Shreya Shrivastava and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus


class LibraryMembership(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amended_from: DF.Link | None
		from_date: DF.Date
		full_name: DF.Data | None
		library_member: DF.Link
		paid: DF.Check
		to_date: DF.Date
	# end: auto-generated types

	def before_submit(self):
		exists = frappe.db.exists(
			"Library Membership",
			{
				"library_member": self.library_member,
				"docstatus": DocStatus.submitted(),
				"name": ["!=", self.name],
			},
		)
		if exists:
			frappe.throw(f"Library Member {self.library_member} already has an active membership")

		loan_period = frappe.get_single("Library Settings").loan_period
		self.to_date = frappe.utils.add_days(self.from_date, loan_period or 30)
