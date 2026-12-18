import cpu
import ram
import disk
import network

import time
import sys
import asyncio
from textual.app import App, ComposeResult
from textual.widgets import Footer, Header, ProgressBar, Digits, Label
from textual.widget import Widget
from textual.reactive import reactive
from textual.containers import VerticalScroll
from textual import work

class DataDisplay(Widget):
    """A widget to display the data of a statistic."""

    def __init__(self, statistic):
        super().__init__()
        self.statistic = statistic

    def compose(self) -> ComposeResult:
        yield Label(str(self.statistic))
        yield ProgressBar(total = 100.0, show_eta=False)

    def update(self, value) -> None:
        self.query_one(ProgressBar).update(total=100.0, progress=value)

class RamDisplay(Widget):
    """A widget to display the data of the ram."""

    def compose(self) -> ComposeResult:
        yield DataDisplay(statistic = "RAM")

    def update(self, value) -> None:
        self.query_one(DataDisplay).update(value)

class CpuDisplay(Widget):
    """A widget to display the data of the cpu."""

    def compose(self) -> ComposeResult:
        yield DataDisplay(statistic = "CPU")

    def update(self, value) -> None:
        self.query_one(DataDisplay).update(value)

class DiskDisplay(Widget):
    """A widget to display disk usage."""

    def compose(self) -> ComposeResult:
        dsk = disk.DiskStats()

        yield Label("Disk")
        yield Label(
            f"{str(dsk.get_usage())} B / {str(dsk.get_total())} B"
        )

class NetworkDisplay(Widget):
    """A widget for displaying network stats."""

    def compose(self) -> ComposeResult:
        self.ns = network.NetworkStats()

        yield Label("Network")
        speed_send, speed_recv = self.ns.get_current_speed()
        yield Label(f"Send Speed: {str(speed_send)} - Recieve Speed: {str(speed_recv)}")

    def update(self):
        speed_send, speed_recv = self.ns.get_current_speed()
        self.query(Label).last().update(f"Send Speed: {str(speed_send)} - Recieve Speed: {str(speed_recv)}")

class SystemMonitorApp(App):
    """Textual app to display system information."""
    BINDINGS = [
        ("r", "toggle_ram_format", "Toggle RAM format (B, MB, GB)"),
        ("d", "toggle_disk_format", "Toggle disk format (B, MB, GB, TB)")
    ]

    TITLE = "System Monitor"

    CSS = """
    VerticalScroll {
        height: 1fr;
        layout: vertical;
    }

    DataDisplay, CpuDisplay, RamDisplay, DiskDisplay {
        height: auto;
        min-height: 0;
        width: 100%;
    }
    """

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield VerticalScroll(
            CpuDisplay(),
            RamDisplay(),
            DiskDisplay(),
            NetworkDisplay()
        )
        yield Footer()

    def on_mount(self) -> None:
        self.set_interval(0.5, self.update_readings)

    def update_readings(self):
        rm = ram.RamStats()
        ram_data = rm.get_percentage()
        self.query_one(RamDisplay).update(ram_data)

        c = cpu.CpuStats()
        cpu_data = c.get_usage()
        self.query_one(CpuDisplay).update(cpu_data)

        self.query_one(NetworkDisplay).update()

    def action_toggle_ram_format(self) -> None:
        """An action to toggle the format ram is displayed in."""
        pass

    def action_toggle_disk_format(self) -> None:
        """An action to toggle the format disk is displayed in."""
        pass

    
if __name__ == '__main__':
    app = SystemMonitorApp()
    app.run()
