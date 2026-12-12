import math


RATES_PER_HOUR = {
    "BIKE": 15.0,
    "CAR": 30.0,
    "SUV": 50.0,
}


class ParkingLot:
    def __init__(self, bike_slots=5, car_slots=4, suv_slots=2):
        self.capacity = {
            "BIKE": int(bike_slots),
            "CAR": int(car_slots),
            "SUV": int(suv_slots),
        }
        self.active_tickets = {}
        self.completed_logs = []
        self._ticket_counter = 101

    def occupied_count(self, v_type):
        return sum(1 for t in self.active_tickets.values() if t["type"] == v_type)

    def available_slots(self, v_type):
        return self.capacity[v_type] - self.occupied_count(v_type)

    def park_vehicle(self, plate_number, v_type):
        clean_plate = plate_number.strip().upper()
        clean_type = v_type.strip().upper()

        if not clean_plate:
            return None, "Vehicle number cannot be empty."
        if clean_type not in RATES_PER_HOUR:
            return None, "Invalid vehicle type. Use BIKE, CAR, or SUV."
        if self.available_slots(clean_type) <= 0:
            return None, f"No {clean_type} slots available right now."

        for ticket_id, info in self.active_tickets.items():
            if info["plate"] == clean_plate:
                return None, f"Vehicle '{clean_plate}' is already parked (Ticket #{ticket_id})."

        ticket_id = self._ticket_counter
        self._ticket_counter += 1
        self.active_tickets[ticket_id] = {
            "ticket_id": ticket_id,
            "plate": clean_plate,
            "type": clean_type,
        }
        return ticket_id, f"Parked '{clean_plate}' ({clean_type}). Ticket ID: #{ticket_id}"

    def calculate_fee(self, v_type, hours):
        billable_hours = max(1, math.ceil(float(hours)))
        rate = RATES_PER_HOUR[v_type]
        return billable_hours, billable_hours * rate

    def exit_vehicle(self, ticket_id, hours_parked):
        if ticket_id not in self.active_tickets:
            return None, f"Ticket #{ticket_id} not found or already checked out."

        info = self.active_tickets.pop(ticket_id)
        billable_hrs, fee = self.calculate_fee(info["type"], hours_parked)
        record = {
            "ticket_id": ticket_id,
            "plate": info["plate"],
            "type": info["type"],
            "hours": billable_hrs,
            "fee": fee,
        }
        self.completed_logs.append(record)
        return record, f"Checked out '{info['plate']}'. Billable Hrs: {billable_hrs} | Fee: {fee:.2f}"

    def total_revenue(self):
        return sum(item["fee"] for item in self.completed_logs)


def read_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            val = float(raw)
            if val > 0:
                return val
            print("Enter a number greater than 0.")
        except ValueError:
            print("Invalid number! Please try again.")


def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
            if val > 0:
                return val
            print("Enter a positive whole number.")
        except ValueError:
            print("Invalid integer! Please try again.")


def main():
    lot = ParkingLot(bike_slots=5, car_slots=4, suv_slots=2)
    print("=== Smart Parking Lot & Billing System ===")

    while True:
        print("\n1. Park Vehicle")
        print("2. Exit Vehicle & Generate Bill")
        print("3. View Active Parked Vehicles")
        print("4. View Slot Availability & Revenue")
        print("5. Exit System")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            plate = input("Enter vehicle number plate: ").strip()
            v_type = input("Enter vehicle type (BIKE / CAR / SUV): ").strip()
            _, msg = lot.park_vehicle(plate, v_type)
            print(msg)

        elif choice == "2":
            if not lot.active_tickets:
                print("No active parked vehicles to check out.")
                continue
            tid = read_positive_int("Enter Ticket ID (e.g., 101): ")
            hrs = read_positive_float("Enter hours parked (e.g., 1.5 or 3): ")
            _, msg = lot.exit_vehicle(tid, hrs)
            print(msg)

        elif choice == "3":
            if not lot.active_tickets:
                print("\nNo vehicles currently parked.")
            else:
                print("\n--- Active Parked Vehicles ---")
                for tid, info in lot.active_tickets.items():
                    print(f"Ticket #{tid} | Plate: {info['plate']} | Type: {info['type']}")

        elif choice == "4":
            print("\n--- Slot Availability ---")
            for v_type in ["BIKE", "CAR", "SUV"]:
                avail = lot.available_slots(v_type)
                cap = lot.capacity[v_type]
                rate = RATES_PER_HOUR[v_type]
                print(f"{v_type:4s}: {avail}/{cap} free | Rate: {rate:.2f}/hr")
            print(f"Completed Checkouts : {len(lot.completed_logs)}")
            print(f"Total Revenue       : {lot.total_revenue():.2f}")

        elif choice == "5":
            print("Exiting Parking System.")
            break

        else:
            print("Invalid choice! Select 1 to 5.")


if __name__ == "__main__":
    main()
