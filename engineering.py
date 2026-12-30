
def concrete_volume(length, width, height):
    if min(length, width, height) <= 0:
        raise ValueError("Dimensions must be positive")
    return length * width * height


def rebar_weight(diameter, length):
    if diameter <= 0 or length <= 0:
        raise ValueError("Values must be positive")
    return (diameter ** 2 / 162) * length


def rectangle_area(length, width):
    if length <= 0 or width <= 0:
        raise ValueError("Dimensions must be positive")
    return length * width
