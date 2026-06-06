// ----------------------------------------------------------
// Simple JavaScript for the Local Bus Management System
// Beginner friendly and easy to modify
// ----------------------------------------------------------

function toggleMenu() {
    const navLinks = document.getElementById("navLinks");
    if (navLinks) {
        navLinks.classList.toggle("show");
    }
}

function calculateFare() {
    const routeSelect = document.getElementById("route");
    const seatsInput = document.getElementById("seats");
    const fareAmount = document.getElementById("fareAmount");

    if (!routeSelect || !seatsInput || !fareAmount) {
        return;
    }

    const selectedOption = routeSelect.options[routeSelect.selectedIndex];
    const fare = selectedOption.getAttribute("data-fare");
    const seats = seatsInput.value;

    if (fare && seats) {
        const totalFare = Number(fare) * Number(seats);
        fareAmount.innerText = "৳" + totalFare;
    } else {
        fareAmount.innerText = "৳0";
    }
}

function validateBookingForm() {
    const phone = document.getElementById("phone").value.trim();
    const seats = document.getElementById("seats").value;

    if (phone.length < 10) {
        alert("Please enter a valid phone number.");
        return false;
    }

    if (Number(seats) < 1 || Number(seats) > 6) {
        alert("You can book between 1 and 6 seats only.");
        return false;
    }

    return true;
}

function searchBusTable() {
    const input = document.getElementById("busSearch");
    const table = document.getElementById("busTable");

    if (!input || !table) {
        return;
    }

    const filter = input.value.toLowerCase();
    const rows = table.getElementsByTagName("tr");

    for (let i = 1; i < rows.length; i++) {
        const rowText = rows[i].innerText.toLowerCase();

        if (rowText.includes(filter)) {
            rows[i].style.display = "";
        } else {
            rows[i].style.display = "none";
        }
    }
}

function confirmDelete() {
    return confirm("Are you sure you want to delete this bus?");
}

function updateClock() {
    const clock = document.getElementById("liveClock");

    if (!clock) {
        return;
    }

    const now = new Date();
    const time = now.toLocaleTimeString();
    clock.innerText = time;
}

setInterval(updateClock, 1000);
updateClock();
calculateFare();
