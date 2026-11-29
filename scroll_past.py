import gi

gi.require_version('Gtk', '3.0')
gi.require_version('Gedit', '3.0')

from gi.repository import GObject, Gtk, Gedit


class ScrollPastViewActivatable(GObject.Object, Gedit.ViewActivatable):
    __gtype_name__ = "ScrollPastViewActivatable"
    view = GObject.Property(type=Gedit.View)

    def __init__(self):
        super().__init__()
        self._handler_id = None
        self._last_height = 0

    def do_activate(self):
        self._handler_id = self.view.connect("size-allocate", self._on_size_allocate)
        self._update_margin()

    def do_deactivate(self):
        if self._handler_id is not None:
            self.view.disconnect(self._handler_id)
            self._handler_id = None
        self.view.set_bottom_margin(0)

    def _on_size_allocate(self, widget, allocation):
        if allocation.height != self._last_height:
            self._last_height = allocation.height
            self._update_margin()

    def _update_margin(self):
        height = self.view.get_allocated_height()
        if height > 0:
            # Leaves roughly half the viewport height plus a small buffer at the bottom
            margin = max(0, int(height * 0.5))
            if self.view.get_bottom_margin() != margin:
                self.view.set_bottom_margin(margin)
