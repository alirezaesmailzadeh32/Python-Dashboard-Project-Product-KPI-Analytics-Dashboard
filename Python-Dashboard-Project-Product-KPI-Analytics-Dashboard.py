# Importieren der benötigten Bibliotheken
import matplotlib
matplotlib.use('TkAgg')  # Setzen des Backends für matplotlib auf 'TkAgg'
import tkinter as tk  # Importieren der tkinter-Bibliothek für die GUI-Erstellung
from tkinter import filedialog, messagebox  # Importieren spezifischer tkinter-Module
import matplotlib.pyplot as plt  # Importieren der pyplot-Schnittstelle von Matplotlib
import os.path  # Modul für Dateipfadoperationen
import csv  # Modul zum Lesen und Schreiben von CSV-Dateien
#from datetime import datetime  # Modul für Datums- und Zeitoperationen
import json  # Modul zum Lesen und Schreiben von JSON-Daten
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk  # Importieren des Moduls für die Einbettung von Matplotlib in tkinter
from matplotlib.backend_bases import key_press_handler # Für Tastendruckereignisse in Matplotlib
import numpy as np
from tkinter import font
# Definition der Klasse Dashboard und initialisierung der Instanzatribute
class Projekt_Dashboard:
    def __init__(self, master):  # Initialisierungsmethode der Klasse
        self.master = master  # Setzen des Master-Widgets (Hauptfenster)
        self.master.title("Projekt Dashboard")  # Setzen des Titels des Hauptfensters
        self.master.state('zoomed')  # Maximieren des Hauptfensters
        self.master.protocol("WM_DELETE_WINDOW", self.confirm) # Für Exit
        self.icon_image = tk.PhotoImage(file="C:/Projekt_Dashboard_Ali_Reza_Esmailzadeh/Dateien/D_Logo.png")
        self.master.iconphoto(True, self.icon_image) # Für Icon links oben
        plt.style.use("ggplot") #Implementierung eines grafischen Stils

        # Erstellung der Frames für die Seitenleiste und die Diagramme
        self.font_style = ("Helvetica", 23, "bold")
        self.top_frame = tk.Frame(master, bg="grey")  # Erstellung des Seitenleisten-Frames
        self.top_frame.pack(side="top", fill="both", expand=True)  # Packen des Seitenleisten-Frames auf der linken Seite

        self.label = tk.Label(self.top_frame, text="Projekt Dashboard", bg="grey", fg="darkred", font=self.font_style)  # Erstellung eines Labels im Seitenleisten-Frame
        self.label.pack(pady=30, padx=20)  # Packen des Labels im Seitenleisten-Frame

        self.charts_frame = tk.Frame(master)  # Erstellung des Diagramm-Frames
        self.charts_frame.pack()  # Packen des Diagramm-Frames

        self.upper_frame = tk.Frame(self.charts_frame)  # Erstellung des oberen Frames im Diagramm-Frame
        self.upper_frame.pack(fill="both", expand=True)  # Packen des oberen Frames im Diagramm-Frame

        # Beispieldaten
        self.daten_verkauf = {"Produkt A": 100, "Produkt B": 150, "Produkt C": 200, "Produkt D": 400, "Produkt E": 500}
        self.daten_bestand = {"Produkt A": 50, "Produkt B": 75, "Produkt C": 100, "Produkt D":120, "Produkt E": 80}
        self.daten_produkt = {"Produkt A": 30, "Produkt B": 40, "Produkt C": 30, "Produkt D": 50, "Produkt E" : 60}
        self.daten_jahresumsatz = {"2021": 500, "2022": 700, "2023": 900}
        self.daten_bestand_monat = {"Jan": 90, "Feb": 110, "Mär": 130, "Apr": 150,"May": 160,
        "Jun": 170, "Jul": 190, "Aug": 200, "Sep": 210, "Oct": 230, "Nov": 250, "Dez": 260}

        # Erstellung der Diagramme
        self.fig1, self.ax1 = plt.subplots()  # Erstellung einer neuen Figur und Achsen
        self.ax1.bar(self.daten_verkauf.keys(), self.daten_verkauf.values())  # Erstellung eines Balkendiagramms für die Verkaufsdaten
        self.ax1.set_title("Verkäufe pro Produkt")  # Setzen des Titels des Diagramms
        self.ax1.set_xlabel("Produkt")  # Setzen der Beschriftung der x-Achse
        self.ax1.set_ylabel("Verkäufe")  # Setzen der Beschriftung der y-Achse

        # Wiederholung der obigen Schritte für die restlichen Diagramme
        self.fig2, self.ax2 = plt.subplots()
        self.ax2.barh(list(self.daten_bestand.keys()), self.daten_bestand.values())
        self.ax2.set_title("Bestand Produkt")
        self.ax2.set_xlabel("Bestand")
        self.ax2.set_ylabel("Produkt")

        self.fig3, self.ax3 = plt.subplots()
        self.ax3.pie(self.daten_produkt.values(), labels=self.daten_produkt.keys(), autopct='%1.1f%%')
        self.ax3.set_title("Produkt \nVerteilung")
        self.ax3.legend(loc='upper left')

        self.fig4, self.ax4 = plt.subplots()
        self.ax4.plot(list(self.daten_jahresumsatz.keys()), list(self.daten_jahresumsatz.values()))
        self.ax4.set_title("Jahresumsatz")
        self.ax4.set_xlabel("Jahr")
        self.ax4.set_ylabel("Verkäufe")

        self.fig5, self.ax5 = plt.subplots()
        self.ax5.fill_between(self.daten_bestand_monat.keys(), self.daten_bestand_monat.values())
        self.ax5.set_title("Bestand pro Monat")
        self.ax5.set_xlabel("Monat")
        self.ax5.set_ylabel("Bestand")

        self.create_menu()  # Aufruf der Methode zum Erstellen des Menüs


        # Einbettung der Diagramme in den Diagramm-Frame
        self.canvas1 = FigureCanvasTkAgg(self.fig1, self.upper_frame)  # Erstellung eines Canvas-Widgets für das erste Diagramm
        self.canvas1.draw()  # Zeichnen des ersten Diagramms auf dem Canvas
        self.canvas1.get_tk_widget().pack(side="left", fill="both", expand=True)  # Packen des Canvas-Widgets im oberen Frame

        # Wiederholung der obigen Schritte für die restlichen Diagramme
        self.canvas2 = FigureCanvasTkAgg(self.fig2, self.upper_frame)
        self.canvas2.draw()
        self.canvas2.get_tk_widget().pack(side="left", fill="both", expand=True)

        self.canvas3 = FigureCanvasTkAgg(self.fig3, self.upper_frame)
        self.canvas3.draw()
        self.canvas3.get_tk_widget().pack(side="left", fill="both", expand=True)

        self.lower_frame = tk.Frame(self.charts_frame)  # Erstellung des unteren Frames im Diagramm-Frame
        self.lower_frame.pack(fill="both", expand=True)  # Packen des unteren Frames im Diagramm-Frame

        self.canvas4 = FigureCanvasTkAgg(self.fig4, self.lower_frame)
        self.canvas4.draw()
        self.canvas4.get_tk_widget().pack(side="left", fill="both", expand=True)

        self.canvas5 = FigureCanvasTkAgg(self.fig5, self.lower_frame)
        self.canvas5.draw()
        self.canvas5.get_tk_widget().pack(side="left", fill="both", expand=True)

    def create_menu(self):
        # Erstellt ein Menü in der Hauptanwendung
        menubar = tk.Menu(self.master)
        self.master.config(menu=menubar)

        # Erstellt ein "File"-Untermenü
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open", command=self.load_file)  # Fügt eine Option zum Öffnen von Dateien hinzu
        file_menu.add_command(label="Save Plots",
                              command=self.save_plots)  # Fügt eine Option zum Speichern von Plots hinzu
        file_menu.add_command(label="Clear", command=self.clear_plots, activeforeground="red")  # Fügt eine Option zum Löschen von Plots hinzu
        file_menu.add_separator()  # Fügt einen Trenner hinzu
        file_menu.add_command(label="Exit",
                              command=self.confirm)  # Fügt eine Option zum Beenden der Anwendung hinzu

        # Erstellt ein "Projekt"-Untermenü
        Projekt_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Projekt", menu=Projekt_menu)
        # Fügt Optionen für verschiedene Projekte hinzu
        Projekt_menu.add_command(label="Projekt_1", command=self.Projekt_1)
        Projekt_menu.add_command(label="Projekt_2", command=self.Projekt_2)
        Projekt_menu.add_command(label="Projekt_3", command=self.Projekt_3)
        Projekt_menu.add_command(label="Projekt_4", command=self.Projekt_4)
        Projekt_menu.add_separator()  # Fügt einen Trenner hinzu
        Projekt_menu.add_command(label="Exit",
                                 command=self.confirm)  # Fügt eine Option zum Beenden der Anwendung hinzu

        # Erstellt ein "Info"-Untermenü
        info_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Info", menu=info_menu)
        info_menu.add_command(label="Info",
                              command=self.Info_file)  # Fügt eine Option zum Anzeigen von Informationen hinzu
        file_menu.add_separator()  # Fügt einen Trenner hinzu

    def Info_file(self):
        # Zeigt eine Informationsnachricht an
        messagebox.showinfo("Author", "written by Ali und Adam")
    
    def confirm(self):
        ans = messagebox.askyesno(title='Exit', message='Do you want to exit?')
        if ans:
            self.master.destroy()


    def clear_plots(self):
        # Löscht alle Plots und aktualisiert die Diagramme
        self.fig1.clf()
        self.fig2.clf()
        self.fig3.clf()
        self.fig4.clf()
        self.fig5.clf()
        self.ax1.cla()
        self.ax2.cla()
        self.ax3.cla()
        self.ax4.cla()
        self.ax5.cla()
        self.canvas1.draw()
        self.canvas2.draw()
        self.canvas3.draw()
        self.canvas4.draw()
        self.canvas5.draw()

        self.update_charts()  # Aktualisiert die Diagramme

    def Projekt_1(self):
         # Aktualisieren der Daten
         self.daten_verkauf = {"Produkt A": 100, "Produkt B": 150, "Produkt C": 200, "Produkt D": 120, "Produkt E": 250}
         self.daten_bestand = {"Produkt A": 50, "Produkt B": 75, "Produkt C": 100, "Produkt D": 150, "Produkt E": 60}
         self.daten_produkt = {"Produkt A": 30, "Produkt B": 40, "Produkt C": 30, "Produkt D": 50, "Produkt E": 60}
         self.daten_jahresumsatz = {"2021": 1000, "2022": 800, "2023": 1200}
         self.daten_bestand_monat = {"Jan": 90, "Feb": 110, "Mär": 130, "Apr": 150, "May": 160,
                                     "Jun": 170, "Jul": 190, "Aug": 200, "Sep": 210, "Oct": 200, "Nov": 190, "Dez": 180}


         self.update_charts()

    def Projekt_2(self):
        # Aktualisieren der Daten
        self.daten_verkauf = {"Produkt A": 200, "Produkt B": 350, "Produkt C": 100, "Produkt D": 420, "Produkt E": 350}
        self.daten_bestand = {"Produkt A": 80, "Produkt B": 100, "Produkt C": 75, "Produkt D": 120, "Produkt E": 80}
        self.daten_produkt = {"Produkt A": 50, "Produkt B": 30, "Produkt C": 40, "Produkt D": 60, "Produkt E": 50}
        self.daten_jahresumsatz = {"2021": 800, "2022": 900, "2023": 1100}
        self.daten_bestand_monat = {"Jan": 120, "Feb": 130, "Mär": 140, "Apr": 150, "May": 180,
                                    "Jun": 190, "Jul": 200, "Aug": 200, "Sep": 210, "Oct": 210, "Nov": 220, "Dez": 230}


        self.update_charts()

    def Projekt_3(self):
            # Aktualisieren der Daten
            self.daten_verkauf = {"Produkt A": 110, "Produkt B": 140, "Produkt C": 170, "Produkt D": 190,"Produkt E": 230}
            self.daten_bestand = {"Produkt A": 30, "Produkt B": 75, "Produkt C": 100, "Produkt D": 150, "Produkt E": 60}
            self.daten_produkt = {"Produkt A": 30, "Produkt B": 40, "Produkt C": 30, "Produkt D": 50, "Produkt E": 60}
            self.daten_jahresumsatz = {"2021": 1000, "2022": 800, "2023": 1200}
            self.daten_bestand_monat = {"Jan": 90, "Feb": 110, "Mär": 130, "Apr": 150, "May": 160,
                                        "Jun": 170, "Jul": 190, "Aug": 200, "Sep": 210, "Oct": 200, "Nov": 190,"Dez": 180}


            self.update_charts()

    def Projekt_4(self):
            # Aktualisieren der Daten
            self.daten_verkauf = {"Produkt A": 100, "Produkt B": 150, "Produkt C": 200, "Produkt D": 120, "Produkt E": 250}
            self.daten_bestand = {"Produkt A": 50, "Produkt B": 75, "Produkt C": 100, "Produkt D": 150, "Produkt E": 60}
            self.daten_produkt = {"Produkt A": 30, "Produkt B": 40, "Produkt C": 30, "Produkt D": 50, "Produkt E": 60}
            self.daten_jahresumsatz = {"2021": 1000, "2022": 800, "2023": 1200}
            self.daten_bestand_monat = {"Jan": 90, "Feb": 110, "Mär": 120, "Apr": 140, "May": 150,
                                        "Jun": 170, "Jul": 200, "Aug": 240, "Sep": 220, "Oct": 200, "Nov": 160,"Dez": 150}


            self.update_charts()

    def update_charts(self):
        # Löschen der aktuellen Diagramme
        self.ax1.clear()
        self.ax2.clear()
        self.ax3.clear()
        self.ax4.clear()
        self.ax5.clear()

        # Update der neuen Diagramme mit neuen Daten
        self.ax1.bar(self.daten_verkauf.keys(), self.daten_verkauf.values())
        self.ax1.set_title("Verkäufe pro Produkt")
        self.ax1.set_xlabel("Produkt")
        self.ax1.set_ylabel("Verkäufe")
        self.canvas1.draw()

        self.ax2.barh(list(self.daten_bestand.keys()), self.daten_bestand.values())
        self.ax2.set_title("Bestand pro Produkt")
        self.ax2.set_xlabel("Bestand")
        self.ax2.set_ylabel("Produkt")
        self.canvas2.draw()

        self.ax3.pie(self.daten_produkt.values(), labels=self.daten_produkt.keys(), autopct='%1.1f%%')
        self.ax3.set_title("Produkt \nVerteilung")
        self.canvas3.draw()

        self.ax4.plot(list(self.daten_jahresumsatz.keys()), list(self.daten_jahresumsatz.values()))
        self.ax4.set_title("Jahresumsatz")
        self.ax4.set_xlabel("Jahr")
        self.ax4.set_ylabel("Verkäufe")
        self.canvas4.draw()

        self.ax5.fill_between(self.daten_bestand_monat.keys(), self.daten_bestand_monat.values())
        self.ax5.set_title("Bestand pro Monat")
        self.ax5.set_xlabel("Monat")
        self.ax5.set_ylabel("Bestand")
        self.canvas5.draw()

    # Öffnet einen Datei-Dialog, um Python-Dateien (*.py) auszuwählen
    def load_file(self):
        file_paths = filedialog.askopenfilenames(filetypes=[("Python files", "*.py"),
                                                            ("CSV files", "*.csv"),
                                                            ("JSON files", "*.json"),("all files", "*.*") ])

        for file_path in file_paths:
            if file_path.endswith('.py'):

                module_name = os.path.splitext(os.path.basename(file_path))[0]
                try:
                    module = __import__(module_name)
                except ImportError:
                    messagebox.showerror("Error", f"Failed to import module {module_name}")
                    return

                    # Überprüft, ob die erforderlichen Variablen im Modul vorhanden sind
                required_variables = ['daten_verkauf', 'daten_bestand', 'daten_produkt',
                                          'daten_jahresumsatz', 'daten_bestand_monat']
                if all(hasattr(module, var) for var in required_variables):
                    # Wenn alle erforderlichen Variablen vorhanden sind, werden sie in die entsprechenden Instanzvariablen geladen
                    self.daten_verkauf = module.daten_verkauf
                    self.daten_bestand = module.daten_bestand
                    self.daten_produkt = module.daten_produkt
                    self.daten_jahresumsatz = module.daten_jahresumsatz
                    self.daten_bestand_monat = module.daten_bestand_monat

                    self.update_charts()
                else:
                     messagebox.showerror("Error", f"Module {module_name} is missing required variables.")
            elif file_path.endswith('.csv'):
                try:
                    with open(file_path, 'r') as csv_file:
                        reader = csv.DictReader(csv_file)
                        data = {col: [] for col in reader.fieldnames}

                        for row in reader:
                             for col in reader.fieldnames:
                                data[col].append(row[col])

                    # Überprüfung ob Columns in der CSV file vorhanden
                    required_columns = ['Product', 'Sales', 'Inventory', 'Product_Quantities', 'Year', 'Month']
                    if all(col in data for col in required_columns):
                        # Update der daten
                        self.daten_verkauf = {product: int(sales) for product, sales in
                                           zip(data['Product'], data['Sales'])}
                        self.daten_bestand = {product: int(inventory) for product, inventory in
                                               zip(data['Product'], data['Inventory'])}
                        self.daten_produkt = {product: int(quantities) for product, quantities in
                                             zip(data['Product'], data['Product_Quantities'])}
                        self.daten_jahresumsatz = {year: int(sales) for year, sales in zip(data['Year'], data['Sales'])}
                        self.daten_bestand_monat = {month: int(inventory) for month, inventory in
                                                     zip(data['Month'], data['Inventory'])}

                        self.update_charts()
                    else:
                        messagebox.showerror("Error", "CSV file is missing required columns.")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to read CSV file: {str(e)}")
            elif file_path.endswith('.json'):
                try:
                    with open(file_path, 'r') as json_file:
                        json_data = json.load(json_file)

                    # Überprüfung ob Columns in der JSON file vorhanden
                    required_keys = ['daten_verkauf', 'daten_bestand', 'daten_produkt',
                                          'daten_jahresumsatz', 'daten_bestand_monat']
                    if all(key in json_data for key in required_keys):
                        # Update the data with the loaded JSON data
                        self.daten_verkauf = json_data['daten_verkauf']
                        self.daten_bestand = json_data['daten_bestand']
                        self.daten_produkt = json_data['daten_produkt']
                        self.daten_jahresumsatz = json_data['daten_jahresumsatz']
                        self.daten_bestand_monat = json_data['daten_bestand_monat']

                        self.update_charts()
                    else:
                        messagebox.showerror("Error", "JSON file is missing required keys.")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to read JSON file: {str(e)}")
            else:
                messagebox.showerror("Error", "Unsupported file format. Please select a Python, CSV, or JSON file.")

# Öffnen eines Verzeichnisdialogs, um den Speicherort für die Diagramme auszuwählen
    def save_plots(self):
        save_path = filedialog.askdirectory(initialdir="", title="Select Save Folder")

    # Überprüfen, ob ein Speicherpfad ausgewählt wurde
    # Speichern der einzelnen Diagramme an den ausgewählten Speicherort in pdf
    # Anzeigen einer Nachrichtenbox, die bestätigt, dass die Diagramme erfolgreich gespeichert wurden
        if save_path:
            self.save_plot(self.fig1, os.path.join(save_path, "Verkäufe pro Produkt.pdf"))
            self.save_plot(self.fig2, os.path.join(save_path, "Bestand pro Produkt.pdf"))
            self.save_plot(self.fig3, os.path.join(save_path, "Produkt Verteilung.pdf"))
            self.save_plot(self.fig4, os.path.join(save_path, "Jahresumsatz.pdf"))
            self.save_plot(self.fig5, os.path.join(save_path, "Bestand pro Monat.pdf"))
        messagebox.showinfo("Save Plots", "Plots saved successfully!")

 # Speichern des übergebenen Diagramms am angegebenen Dateipfad
    def save_plot(self, fig, file_path):
        fig.savefig(file_path)

if __name__ == "__main__":
    root = tk.Tk()  # Erstellen eines neuen tkinter-Fensters
    app = Projekt_Dashboard(root)  # Erstellen einer neuen Instanz der Dashboard-Klasse und Übergabe des tkinter-Fensters als Argument
    root.mainloop()  # Starten der Ereignisschleife des tkinter-Fensters



