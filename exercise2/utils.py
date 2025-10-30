def validate_pesel(pesel):
    if len(pesel) != 11 or not pesel.isdigit():
        return False, None, None

    weights = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]
    checksum = sum(int(pesel[i]) * weights[i] for i in range(10))
    control_digit = (10 - (checksum % 10)) % 10

    if control_digit != int(pesel[-1]):
        return False, None, None

    year = int(pesel[0:2])
    month = int(pesel[2:4])
    day = int(pesel[4:6])

    if 80 < month <= 92:
        year += 1800
        month -= 80
    elif 0 < month <= 12:
        year += 1900
    elif 20 < month <= 32:
        year += 2000
        month -= 20
    elif 40 < month <= 52:
        year += 2100
        month -= 40
    elif 60 < month <= 72:
        year += 2200
        month -= 60
    else:
        return False, None, None

    gender = "Kobieta" if int(pesel[9]) % 2 == 0 else "Mężczyzna"

    return True, f"{day:02d}-{month:02d}-{year}", gender