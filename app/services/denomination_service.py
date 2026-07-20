def calculate_denominations(balance, available_denominations):

    # We deal only with rupees
    balance = int(round(balance))

    result = {}

    for value in sorted(
        available_denominations.keys(),
        reverse=True
    ):

        available = available_denominations[value]

        required = balance // value

        use = min(required, available)

        if use > 0:
            result[value] = use
            balance -= use * value

    if balance != 0:
        return None

    return result