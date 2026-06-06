from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "local-bus-secret-key"

# ----------------------------------------------------------
# MOCK DATABASE
# This project uses Python lists instead of a real database.
# It is easy for beginners to understand and modify.
# ----------------------------------------------------------

buses = [
    {
        "id": 1,
        "name": "Victor Classic",
        "route": "Mirpur 10 - Motijheel",
        "plate": "DHAKA-METRO BA-15-2245",
        "driver": "Md. Rahim",
        "helper": "Sabbir",
        "seats": 42,
        "fare": 45,
        "location": "Farmgate",
        "status": "Available",
    },
    {
        "id": 2,
        "name": "Shikor Paribahan",
        "route": "Uttara - Sadarghat",
        "plate": "DHAKA-METRO BA-11-7812",
        "driver": "Abdul Karim",
        "helper": "Nayeem",
        "seats": 40,
        "fare": 55,
        "location": "Mohakhali",
        "status": "Running",
    },
    {
        "id": 3,
        "name": "Raida Paribahan",
        "route": "Badda - Azimpur",
        "plate": "DHAKA-METRO BA-18-9090",
        "driver": "Md. Sohel",
        "helper": "Rafiq",
        "seats": 38,
        "fare": 40,
        "location": "Rampura",
        "status": "Available",
    },
    {
        "id": 4,
        "name": "Anabil Super",
        "route": "Savar - Gulistan",
        "plate": "DHAKA-METRO BA-13-5566",
        "driver": "Hasan Ali",
        "helper": "Jewel",
        "seats": 44,
        "fare": 65,
        "location": "Gabtoli",
        "status": "Maintenance",
    },
    {
        "id": 5,
        "name": "Turag Transport",
        "route": "Abdullahpur - Jatrabari",
        "plate": "DHAKA-METRO BA-17-1122",
        "driver": "Md. Masud",
        "helper": "Ripon",
        "seats": 42,
        "fare": 60,
        "location": "Khilkhet",
        "status": "Running",
    },
]

bookings = [
    {
        "id": 1,
        "passenger": "Tanvir Ahmed",
        "phone": "01712345678",
        "from_place": "Mirpur 10",
        "to_place": "Motijheel",
        "route": "Mirpur 10 - Motijheel",
        "seats": 1,
        "status": "Pending",
        "assigned_bus": "None",
    }
]

routes = [
    {"name": "Mirpur 10 - Motijheel", "fare": 45, "stops": "Mirpur 10, Farmgate, Shahbag, Paltan, Motijheel"},
    {"name": "Uttara - Sadarghat", "fare": 55, "stops": "Uttara, Airport, Mohakhali, Gulistan, Sadarghat"},
    {"name": "Badda - Azimpur", "fare": 40, "stops": "Badda, Rampura, Malibagh, Shahbag, Azimpur"},
    {"name": "Savar - Gulistan", "fare": 65, "stops": "Savar, Hemayetpur, Gabtoli, Farmgate, Gulistan"},
    {"name": "Abdullahpur - Jatrabari", "fare": 60, "stops": "Abdullahpur, Khilkhet, Rampura, Malibagh, Jatrabari"},
]


# ----------------------------------------------------------
# HELPER FUNCTIONS
# ----------------------------------------------------------

def get_next_id(items):
    """Returns the next id number for a list of dictionaries."""
    if len(items) == 0:
        return 1
    return items[-1]["id"] + 1


def find_bus(bus_id):
    """Find one bus by id."""
    for bus in buses:
        if bus["id"] == bus_id:
            return bus
    return None


def find_booking(booking_id):
    """Find one booking by id."""
    for booking in bookings:
        if booking["id"] == booking_id:
            return booking
    return None


# ----------------------------------------------------------
# ROUTES
# ----------------------------------------------------------

# 1. Home Page: Passenger Booking Form
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        passenger = request.form.get("passenger")
        phone = request.form.get("phone")
        from_place = request.form.get("from_place")
        to_place = request.form.get("to_place")
        route = request.form.get("route")
        seats = request.form.get("seats")

        if not passenger or not phone or not from_place or not to_place or not route or not seats:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("index"))

        new_booking = {
            "id": get_next_id(bookings),
            "passenger": passenger,
            "phone": phone,
            "from_place": from_place,
            "to_place": to_place,
            "route": route,
            "seats": int(seats),
            "status": "Pending",
            "assigned_bus": "None",
        }

        bookings.append(new_booking)
        flash("Your local bus ticket request has been submitted successfully!", "success")
        return redirect(url_for("index"))

    return render_template("index.html", buses=buses, routes=routes, bookings=bookings)


# 2. Admin Dashboard
@app.route("/dashboard")
def dashboard():
    total_buses = len(buses)
    available_buses = len([bus for bus in buses if bus["status"] == "Available"])
    pending_bookings = len([booking for booking in bookings if booking["status"] == "Pending"])
    running_buses = len([bus for bus in buses if bus["status"] == "Running"])

    return render_template(
        "dashboard.html",
        buses=buses,
        bookings=bookings,
        total_buses=total_buses,
        available_buses=available_buses,
        pending_bookings=pending_bookings,
        running_buses=running_buses,
    )


# 3. Route List Page
@app.route("/routes")
def route_list():
    return render_template("routes.html", routes=routes, buses=buses)


# 4. Add New Bus
@app.route("/add-bus", methods=["POST"])
def add_bus():
    name = request.form.get("name")
    route = request.form.get("route")
    plate = request.form.get("plate")
    driver = request.form.get("driver")
    helper = request.form.get("helper")
    seats = request.form.get("seats")
    fare = request.form.get("fare")
    location = request.form.get("location")
    status = request.form.get("status")

    if not name or not route or not plate or not driver or not helper or not seats or not fare or not location or not status:
        flash("Please complete all bus information.", "error")
        return redirect(url_for("dashboard"))

    new_bus = {
        "id": get_next_id(buses),
        "name": name,
        "route": route,
        "plate": plate,
        "driver": driver,
        "helper": helper,
        "seats": int(seats),
        "fare": int(fare),
        "location": location,
        "status": status,
    }

    buses.append(new_bus)
    flash("New local bus added successfully!", "success")
    return redirect(url_for("dashboard"))


# 5. Assign Bus to Booking
@app.route("/assign-bus/<int:booking_id>", methods=["POST"])
def assign_bus(booking_id):
    booking = find_booking(booking_id)
    bus_id = request.form.get("bus_id")

    if booking is None:
        flash("Booking not found.", "error")
        return redirect(url_for("dashboard"))

    if not bus_id:
        flash("Please select a bus first.", "error")
        return redirect(url_for("dashboard"))

    bus = find_bus(int(bus_id))

    if bus is None:
        flash("Selected bus not found.", "error")
        return redirect(url_for("dashboard"))

    booking["assigned_bus"] = bus["name"]
    booking["status"] = "Assigned"
    bus["status"] = "Running"

    flash(f"{bus['name']} has been assigned to {booking['passenger']}.", "success")
    return redirect(url_for("dashboard"))


# 6. Change Bus Status
@app.route("/update-status/<int:bus_id>", methods=["POST"])
def update_status(bus_id):
    bus = find_bus(bus_id)
    new_status = request.form.get("status")

    if bus is None:
        flash("Bus not found.", "error")
        return redirect(url_for("dashboard"))

    bus["status"] = new_status
    flash("Bus status updated successfully.", "success")
    return redirect(url_for("dashboard"))


# 7. Complete a Booking
@app.route("/complete-booking/<int:booking_id>")
def complete_booking(booking_id):
    booking = find_booking(booking_id)

    if booking is None:
        flash("Booking not found.", "error")
        return redirect(url_for("dashboard"))

    booking["status"] = "Completed"
    flash("Booking marked as completed.", "success")
    return redirect(url_for("dashboard"))


# 8. Cancel a Booking
@app.route("/cancel-booking/<int:booking_id>")
def cancel_booking(booking_id):
    booking = find_booking(booking_id)

    if booking is None:
        flash("Booking not found.", "error")
        return redirect(url_for("dashboard"))

    booking["status"] = "Cancelled"
    flash("Booking cancelled successfully.", "success")
    return redirect(url_for("dashboard"))


# 9. Delete a Bus
@app.route("/delete-bus/<int:bus_id>")
def delete_bus(bus_id):
    bus = find_bus(bus_id)

    if bus is None:
        flash("Bus not found.", "error")
        return redirect(url_for("dashboard"))

    buses.remove(bus)
    flash("Bus removed successfully.", "success")
    return redirect(url_for("dashboard"))


# 10. About Page
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
