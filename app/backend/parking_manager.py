class ParkingManager:
    def __init__(self, max_spaces=30):
        self.max_spaces = max_spaces

        self.seen_plates = set()

    def add_plate(self, plate):
        if plate in self.seen_plates:
            return False

        self.seen_plates.add(plate)

        return True

    def clear(self):
        self.seen_plates.clear()

    def get_count(self):
        return len(self.seen_plates)

    def is_full(self):
        return len(self.seen_plates) >= self.max_spaces