#!/usr/bin/env python3

import os
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gio
from xapp.widgets import ListEditor
from xapp.util import l10n

dir_path = "@DIR@"
if not os.path.exists(dir_path):
    print('ted')
    dir_path = os.path.dirname(__file__) + "/data"

_ = l10n("cinnamonhistory")

if not os.path.exists(dir_path + "/window.ui"):
    print(_("Could not find ui definition file."))
    exit()

class Application(Gtk.Application):
	def do_activate(self):
		window = ProgramWindow(self)

@Gtk.Template.from_file(dir_path + "/window.ui")
class ProgramWindow(Gtk.ApplicationWindow):
	__gtype_name__ = "ProgramWindow"
	box = Gtk.Template.Child()
	def __init__(self, app):
		super().__init__(application=app)
		self.cinnamonschema = Gio.Settings(schema_id="org.cinnamon")

		self.history = ListEditor()
		self.history.set_allow_duplicates(False)
		self.history.set_allow_add(True, _("Add command"))
		self.history.set_allow_edit(True, _("Edit command"))
		self.history.set_allow_remove(True)
		self.history.set_sort_function(False)
		self.history.set_allow_ordering(False)
		self.history.set_allow_clear(True)
		self.history.set_strings(self.cinnamonschema.get_strv("command-history"))
		self.history.connect("list-changed", self.save_history)

		self.box.pack_start(self.history, True, True, 0)
		self.show_all()

	def save_history(self, list, variables):
		self.cinnamonschema.set_strv("command-history", variables)

def main():
	Application().run()

if __name__ == "__main__":
	main()
