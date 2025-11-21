import tkinter as tk
from tkinter import *
from tkinter import ttk


def main():
    root = tk.Tk()
    Window(root, "Car Manager", "900x850")
    root.mainloop()


class Window:
    def __init__(self, root, title, geometry):
        self.available_cars = []  
        self.root = root
        self.root.title(title)
        self.root.geometry(geometry)
        self.root.configure(bg="#f4f4f4")

        # Header
        heading_frame = tk.Frame(self.root, height=100, bg="#2c3e50")
        label_heading = tk.Label(
            heading_frame,
            text="Car Manager",
            font=("Arial", 32, "bold"),
            fg="white",
            bg="#2c3e50",
            pady=20
        )
        label_heading.pack(expand=True)
        heading_frame.pack(fill=tk.BOTH, side=tk.TOP)

        # Body
        body_frame = tk.Frame(self.root, bg="#ecf0f1")
        body_frame.pack(fill=tk.BOTH, expand=True)

        # Add Car Button
        addCar_button = tk.Button(
            body_frame,
            text="Add Vehicle",
            command=self.car_input_window,
            background="#3498db",
            fg="white",
            font=("Arial", 14, "bold"),
            height=2,
            width=20
        )
        addCar_button.pack(pady=20)

        # Area where cards will be shown
        self.card_area = tk.Frame(body_frame, bg="#ecf0f1")
        self.card_area.pack(fill=tk.BOTH, expand=True)

    #  VEHICLE INPUT WINDOW
    def car_input_window(self, car_obj=None, card_widget=None):
        """Opens the input window. If car_obj is given, this is edit mode."""
        self.top = Toplevel(self.root)
        self.top.geometry("600x600")
        self.top.title("Vehicle Information")
        self.top.configure(bg="#f2f4f4")

        editing = car_obj is not None

        # Header
        heading_frame = Frame(self.top, height=80, bg="#2c3e50")
        title_label = Label(
            heading_frame,
            text="Edit Vehicle" if editing else "Input Vehicle Information",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#2c3e50"
        )
        title_label.pack(expand=True)
        heading_frame.pack(fill=tk.BOTH, side=tk.TOP)

        body_frame = Frame(self.top, bg="#ecf0f1")
        body_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Make
        Label(body_frame, text="Make:", font=("Arial", 14, "bold"), bg="#ecf0f1").grid(row=0, column=0, padx=10, pady=10)
        self.make_input = ttk.Combobox(body_frame, values=["Ford", "Toyota", "Porsche", "Mercedes"], font=("Arial", 12))
        self.make_input.grid(row=0, column=1, padx=10, pady=10)

        # Colour
        Label(body_frame, text="Colour:", font=("Arial", 14, "bold"), bg="#ecf0f1").grid(row=1, column=0, padx=10, pady=10)
        self.colour_input = ttk.Combobox(body_frame, values=["Black", "White", "Red", "Blue"], font=("Arial", 12))
        self.colour_input.grid(row=1, column=1, padx=10, pady=10)

        # Year
        Label(body_frame, text="Year:", font=("Arial", 14, "bold"), bg="#ecf0f1").grid(row=2, column=0, padx=10, pady=10)
        self.year_input = Entry(body_frame, font=("Arial", 12))
        self.year_input.grid(row=2, column=1, padx=10, pady=10)

        # Price
        Label(body_frame, text="Price:", font=("Arial", 14, "bold"), bg="#ecf0f1").grid(row=3, column=0, padx=10, pady=10)
        self.price_entry = Entry(body_frame, font=("Arial", 12))
        self.price_entry.grid(row=3, column=1, padx=10, pady=10)

        # If editing, preload fields
        if editing:
            self.make_input.set(car_obj.make)
            self.colour_input.set(car_obj.colour)
            self.year_input.insert(0, car_obj.year)
            self.price_entry.insert(0, car_obj.price)

        # Submit button
        Button(
            body_frame,
            text="Save" if editing else "Submit",
            command=lambda: self.submit_vehicle(car_obj, card_widget),
            font=("Arial", 14, "bold"),
            bg="#27ae60",
            fg="white",
            width=15
        ).grid(row=4, column=1, pady=20)

    #  SUBMIT NEW OR EDIT VEHICLE
    def submit_vehicle(self, car_obj=None, card_widget=None):
        make = self.make_input.get()
        colour = self.colour_input.get()
        try:
            year = int(self.year_input.get())
            price = int(self.price_entry.get())
        except ValueError:
            print("Year and Price must be numbers.")
            return

        if car_obj:  
            # Update existing car
            car_obj.make = make
            car_obj.colour = colour
            car_obj.year = year
            car_obj.price = price
        else:
            # Add new car
            new_car = Car(make, year, colour, price)
            self.available_cars.append(new_car)

        self.refresh_cards()
        self.top.destroy()

    #  DELETE VEHICLE
    def delete_vehicle(self, car_obj):
        self.available_cars.remove(car_obj)
        self.refresh_cards()

    #  REFRESH CARD DISPLAY
    def refresh_cards(self):
        for widget in self.card_area.winfo_children():
            widget.destroy()

        columns = 3
        for index, car in enumerate(self.available_cars):
            row = index // columns
            col = index % columns
            self.create_car_card(car, row, col)

    #  CREATE A SINGLE CAR CARD
    def create_car_card(self, car, row, col):
        card = Frame(self.card_area, bg="white", bd=2, relief="ridge", padx=10, pady=10)
        card.grid(row=row, column=col, padx=15, pady=15)

        Label(card, text=f"Make: {car.make}", font=("Arial", 12), bg="white").pack(anchor="w")
        Label(card, text=f"Year: {car.year}", font=("Arial", 12), bg="white").pack(anchor="w")
        Label(card, text=f"Colour: {car.colour}", font=("Arial", 12), bg="white").pack(anchor="w")
        Label(card, text=f"Price: £{car.price}", font=("Arial", 12), bg="white").pack(anchor="w")

        # Button container
        btn_frame = Frame(card, bg="white")
        btn_frame.pack(pady=10)

        Button(
            btn_frame,
            text="Edit",
            command=lambda: self.car_input_window(car, card),
            bg="#f1c40f",
            fg="black",
            width=8
        ).grid(row=0, column=0, padx=5)

        Button(
            btn_frame,
            text="Delete",
            command=lambda: self.delete_vehicle(car),
            bg="#e74c3c",
            fg="white",
            width=8
        ).grid(row=0, column=1, padx=5)


class Car:
    def __init__(self, make: str, year: int, colour: str, price: int):
        self.make = make
        self.year = year
        self.colour = colour
        self.price = price


main()
