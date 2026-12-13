import cpu
import ram
import disk

import time
import sys
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

class SystemMonitorApp(App):
    """Textual app to display system information."""
    BINDINGS = [
        ("r", "toggle_ram_format", "Toggle RAM format (B, MB, GB)"),
        ("d", "toggle_disk_format", "Toggle disk format (B, MB, GB, TB)")
    ]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

    def action_toggle_ram_format(self) -> None:
        """An action to toggle the format ram is displayed in."""
        pass

    def action_toggle_disk_format(self) -> None:
        """An action to toggle the format disk is displayed in."""
        pass

    
if __name__ == '__main__':
    app = SystemMonitorApp()
    app.run()
