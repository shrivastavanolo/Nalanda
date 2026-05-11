# Copyright (c) 2026, Shreya Shrivastava and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class LibraryMember(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		email: DF.Data | None
		first_name: DF.Data
		full_name: DF.Data | None
		last_name: DF.Data | None
		name: DF.Int | None
		phone: DF.Data | None
	# end: auto-generated types

	def get_full_name(self):
		"""Returns the person's full name"""
		return f"{self.first_name} {self.last_name or ''}"

	def before_save(self):
		self.full_name = self.get_full_name()

	def autoname(self):
		self.name = self.get_full_name()
