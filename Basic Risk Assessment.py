def risk_assessment(analyst_name, alert_id, *args, **kwargs):
    total = 0
    average = 0
    scores = 0

    print(f"Risk Assessment by: {analyst_name}")
    print(f"Alert ID: {alert_id}")

    # Calculate total threat score
    for arg in args:
        total += arg

    print("Total threat score:", total)

    # Calculate number of threat scores
    for arg in args:
        scores += 1

    # Calculate average and determine risk
    if scores == 0:
        print("Error: No threat scores provided.")
        print("Risk Level: Not Assessed")

    else:
        average = total / scores
        print("Average threat score:", average)

        if average < 30:
            print("Risk Level: Low")
        elif average <= 60:
            print("Risk Level: Medium")
        else:
            print("Risk Level: High")

    # Display additional information
    for key, value in kwargs.items():
        print(f"{key}: {value}")


risk_assessment("Alice", "ALERT123", 10, 20, 30,
                severity="High", source="External")
