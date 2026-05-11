# Copyright (c) 2026, Shreya Shrivastava and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus

class LibraryTransaction(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amended_from: DF.Link | None
		article: DF.Link
		date: DF.Date
		library_member: DF.Link
		type: DF.Literal["Issue", "Return"]
	# end: auto-generated types

	def before_submit(self):
		if self.type == "Issue":
			self.validate_issue()
			self.validate_max_issue_limit()
			article = frappe.get_doc("Article", self.article)
			article.status = "Issued"
			article.save()

		elif self.type == "Return":
			self.validate_return()
			article = frappe.get_doc("Article", self.article)
			article.status = "Available"
			article.save()

	def validate_issue(self):
		self.validate_membership()
		article = frappe.get_doc("Article", self.article)
		if article.status == "Issued":
			frappe.throw("Article is already issued.")

	def validate_return(self):
		article = frappe.get_doc("Article", self.article)
		if article.status == "Available":
			frappe.throw("Article is not issued.")

	def validate_membership(self):
		valid_membership = frappe.db.exists(
			"Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "from_date": ("<=", self.date),
                "to_date": (">", self.date),
            },
		)
		if not valid_membership:
			frappe.throw("Library member does not have a valid membership")

	def validate_max_issue_limit(self):
		max_issued_articles = frappe.get_single("Library Settings").max_number_of_issued_articles
		issued_count = frappe.db.count(
			"Library Transaction",
			{
				"library_member": self.library_member,
				"type": "Issue",
				"docstatus": DocStatus.submitted(),
			},
		)
		if issued_count >= max_issued_articles:
			frappe.throw(f"Library member has already issued {max_issued_articles} articles, which is the maximum allowed.")
