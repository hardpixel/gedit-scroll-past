## Gedit Plugin: Scroll Past

Gedit 3 plugin to allow scrolling past the end of file.

# Installation

1. Copy the plugin folder to `~/.local/share/gedit/plugins`
2. Open gedit and click `Edit -> Preferences -> Plugins`
3. Check the `Scroll Past` and hit `Close`
4. That's it! Happy coding!

# Updates
Updates the plugin for compatibility with modern Gedit and `libpeas` releases by switching the plugin descriptor to `Loader=python3`, adding explicit `gi.require_version` declarations for GTK 3 and Gedit, and using `Gedit.ViewActivatable`. It also replaces the deprecated padding approach with `Gtk.TextView.set_bottom_margin()` and tracks viewport height changes to prevent GTK layout recalculation loops on resize. Code updated and refactored with the assistance of Google's Gemini AI. 
