import cv2


def draw_bounding_box(frame, box):
    x1, y1, x2, y2 = box

    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        (0, 210, 255),
        2
    )

    return frame