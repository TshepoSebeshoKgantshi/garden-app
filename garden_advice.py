def get_season_advice(season):
    """Return gardening advice for the selected season."""
    if season == "summer":
        return "Water your plants regularly and provide some shade."
    if season == "winter":
        return "Protect your plants from frost with covers."
    return "No advice for this season."


def get_plant_advice(plant_type):
    """Return gardening advice for the selected plant type."""
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    if plant_type == "vegetable":
        return "Keep an eye out for pests!"
    return "No advice for this type of plant."


def main():
    # Normalize input so matching still works with extra spaces or capitals.
    season = input("Enter the season: ").strip().lower()
    plant_type = input("Enter the plant type: ").strip().lower()

    advice = [
        get_season_advice(season),
        get_plant_advice(plant_type),
    ]

    print("\n".join(advice))


if __name__ == "__main__":
    main()
