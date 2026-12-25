FOODS = [("Samosa (1 pc)", 262), ("Masala dosa", 420), ("Biryani plate", 650),
         ("Chocolate bar 45g", 240), ("Sweet lassi 300ml", 280), ("Pizza slice", 285),
         ("Banana", 105), ("Burger + fries", 890)]
ACTIVITIES = [("Walking 5 km/h", 3.5), ("Cycling 16 km/h", 6.8),
              ("Running 10 km/h", 10.0), ("Swimming laps", 8.3), ("Skipping rope", 11.0)]
WEIGHT_KG = 65

def kcal_per_min(met, weight=WEIGHT_KG):
    return met * 3.5 * weight / 200  # standard MET formula

def minutes_to_burn(kcal, met):
    return kcal / kcal_per_min(met)

def main():
    print(f"For a {WEIGHT_KG} kg person:")
    header = f"{'Food':<20}{'kcal':>6}" + "".join(f"{a.split()[0]:>11}" for a, _ in ACTIVITIES)
    print(header)
    for food, kcal in FOODS:
        cells = "".join(f"{minutes_to_burn(kcal, met):9.0f}m " for _, met in ACTIVITIES)
        print(f"{food:<20}{kcal:>6}{cells}")
    print("\nSnack-budget check (300 kcal):")
    for food, kcal in FOODS:
        fit = "fits" if kcal <= 300 else f"over by {kcal-300} kcal"
        print(f"  {food:<20} {fit}")
    print("\nNote: exercise equivalents are for awareness, not punishment -")
    print("total daily balance matters far more than any single food.")

if __name__ == "__main__":
    main()
