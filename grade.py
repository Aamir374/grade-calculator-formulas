"""Weighted grade and final exam calculator. Examples at the bottom."""

SCALE = [(97, "A+"), (93, "A"), (90, "A-"), (87, "B+"), (83, "B"), (80, "B-"),
         (77, "C+"), (73, "C"), (70, "C-"), (67, "D+"), (63, "D"), (60, "D-")]


def weighted_grade(items):
    """items: list of (grade %, weight) pairs."""
    total_weight = sum(w for _, w in items)
    return sum(g * w for g, w in items) / total_weight


def needed_on_final(current, final_weight, target):
    """current and target are percentages; final_weight is e.g. 40 for 40%."""
    w = final_weight / 100
    return (target - current * (1 - w)) / w


def letter(score):
    """No rounding. Your school may round or use a different scale."""
    return next((name for cutoff, name in SCALE if score >= cutoff), "F")


if __name__ == "__main__":
    grade = weighted_grade([(92, 20), (85, 15), (78, 25), (95, 40)])
    print(f"Weighted grade: {grade:.2f}% ({letter(grade)})")

    current = weighted_grade([(92, 20), (85, 15), (78, 25)])
    need = needed_on_final(current, 40, 90)
    print(f"Needed on the final for 90%: {need:.2f}%")
