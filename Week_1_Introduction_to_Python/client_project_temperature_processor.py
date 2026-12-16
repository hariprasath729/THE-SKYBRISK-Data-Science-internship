
"""
Week 1 Client Project: Basic Data Processing Script (Temperature Analysis)
------------------------------------------------------------------------
Processes daily temperature readings (in Celsius), converts them to Fahrenheit,
identifies days above/below average, and prints a formatted summary report.
"""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def process_temperatures(daily_temps_c: list[float]) -> dict:
    """Calculate summary statistics for a list of Celsius temperatures."""
    if not daily_temps_c:
        raise ValueError("Temperature list cannot be empty.")

    total = 0.0
    highest = daily_temps_c[0]
    lowest = daily_temps_c[0]

    for temp in daily_temps_c:
        total += temp
        if temp > highest:
            highest = temp
        if temp < lowest:
            lowest = temp

    avg_c = total / len(daily_temps_c)
    avg_f = celsius_to_fahrenheit(avg_c)

    above_avg_days = []
    for day_idx, temp in enumerate(daily_temps_c, start=1):
        if temp > avg_c:
            above_avg_days.append((day_idx, temp))

    return {
        "count": len(daily_temps_c),
        "average_c": round(avg_c, 2),
        "average_f": round(avg_f, 2),
        "max_c": highest,
        "min_c": lowest,
        "above_average_days": above_avg_days,
    }


def main() -> None:
    weekly_temps_c = [22.5, 24.0, 19.8, 26.3, 25.1, 21.4, 23.7]
    report = process_temperatures(weekly_temps_c)

    print("=== Weekly Temperature Processing Report ===")
    print(f"Days Recorded     : {report['count']}")
    print(f"Average Temp      : {report['average_c']} °C ({report['average_f']} °F)")
    print(f"Highest Temp      : {report['max_c']} °C")
    print(f"Lowest Temp       : {report['min_c']} °C")
    print("Days Above Average:")
    for day, temp in report["above_average_days"]:
        print(f"  - Day {day}: {temp} °C")


if __name__ == "__main__":
    main()
