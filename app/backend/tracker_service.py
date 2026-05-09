import collections
import time


class TrackerService:
    def __init__(self):
        self.active_trackers = {}

    def update(self, obj_id, plate):
        current_time = time.time()

        if obj_id not in self.active_trackers:
            self.active_trackers[obj_id] = {
                "plates": [],
                "last": current_time
            }

        self.active_trackers[obj_id]["plates"].append(plate)

        self.active_trackers[obj_id]["last"] = current_time

    def get_finished_plates(self):
        current_time = time.time()

        finished = []

        to_delete = []

        for tracker_id, data in self.active_trackers.items():

            should_finalize = (
                len(data["plates"]) >= 1 or
                (current_time - data["last"] > 1.5)
            )

            if should_finalize:

                if data["plates"]:
                    best_plate = collections.Counter(
                        data["plates"]
                    ).most_common(1)[0][0]

                    finished.append(best_plate)

                to_delete.append(tracker_id)

        for tracker_id in to_delete:
            del self.active_trackers[tracker_id]

        return finished