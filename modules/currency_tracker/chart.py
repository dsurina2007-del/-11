import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.dates as mdates

class CurrencyChart(FigureCanvas):
    def __init__(self, parent=None):
        self.fig = Figure(figsize=(8, 4.5), dpi=100)
        self.axes = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.setParent(parent)
        self.fig.tight_layout()

    def plot(self, dates, values, title="Курс валюты"):
        self.axes.clear()
        self.axes.plot(dates, values, marker="o", linestyle="-", color="#2980b9", linewidth=2)
        self.axes.set_title(title, fontsize=14, fontweight="bold")
        self.axes.set_ylabel("Курс (RUB)", fontsize=11)
        self.axes.grid(True, linestyle="--", alpha=0.5)
        self.axes.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
        self.axes.xaxis.set_major_locator(mdates.AutoDateLocator())
        self.fig.autofmt_xdate()
        self.draw()