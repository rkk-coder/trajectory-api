def predict_position(car, t):
    return {
        "id": car.id,
        "x": car.x + car.vx * t,
        "y": car.y + car.vy * t
    }

def predict_all(cars, t=3):
    return [predict_position(car, t) for car in cars]

def detect_collisions(predicted):
    warnings = []

    for i in range(len(predicted)):
        for j in range(i + 1, len(predicted)):
            d = ((predicted[i]["x"] - predicted[j]["x"])**2 +
                 (predicted[i]["y"] - predicted[j]["y"])**2) ** 0.5

            if d < 3:
                warnings.append(
                    f"Cars {predicted[i]['id']} and {predicted[j]['id']} may collide"
                )

    return warnings
