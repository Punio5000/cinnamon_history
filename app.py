#!/usr/bin/env python3

import os
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("XApp", "1.0")
from gi.repository import Gtk, Gdk, Gio, XApp

dir_path = os.path.dirname(os.path.realpath(__file__))
from xapp.widgets import ListEditor

class Application(Gtk.Application):
	def do_activate(self):
		window = ProgramWindow(self)

class ProgramWindow(Gtk.ApplicationWindow):
	def __init__(self, app):
		super().__init__(application=app, skip_taskbar_hint=False, title="Cinnamon Command History Editor")
		self.set_default_size(500, 320)
		self.set_icon_name("system-settings")
		self.set_border_width(5)
		self.cinnamonschema = Gio.Settings(schema_id="org.cinnamon")

		self.history = ListEditor()
		self.history.set_allow_duplicates(False)
		self.history.set_allow_add(True, "Add command")
		self.history.set_allow_edit(True, "Edit command")
		self.history.set_allow_remove(True)
		self.history.set_sort_function(False)
		self.history.set_allow_ordering(False)
		self.history.set_allow_clear(True)
		self.history.set_strings(self.cinnamonschema.get_strv("command-history"))
		self.history.connect("list-changed", self.save_history)

		box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
		box.pack_start(self.history, True, True, 0)
		self.add(box)

		self.show_all()

	def save_history(self, list, variables):
		self.cinnamonschema.set_strv("command-history", variables)
def main():
	Application().run()

if __name__ == "__main__":
	main()
