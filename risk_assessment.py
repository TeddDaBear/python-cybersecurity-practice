def collect_data(name, *args):
    return name, args


def calculate_statistics(*args):
    total = sum(args)
    average = total / len(args) if len(args) > 0 else 0
    highest_score = max(args) if len(args) > 0 else 0
    minimum_score = min(args) if len(args) > 0 else 0
    return total, average, highest_score, minimum_score


def determine_status(total):
    if total < 20:
        return "Low"
    elif total <= 35:
        return "Medium"
    else:
        return "High"


def display(name, total, average, highest_score, minimum_score, status):
    print(f"Employee: {name}")
    print(f"Total Alert Score: {total}")
    print(f"Average Alert Score: {average}")
    print(f"Highest Alert Score: {highest_score}")
    print(f"Lowest Alert Score: {minimum_score}")
    print(f"Risk Level: {status}")


def main(name, *args):
    name, scores = collect_data(name, *args)
    total, average, highest_score, minimum_score = calculate_statistics(
        *scores)
    status = determine_status(total)
    display(name, total, average, highest_score, minimum_score, status)


employee_name = "Daniel"
alert_scores = (8, 6, 10, 9, 7)

main(employee_name, *alert_scores)
