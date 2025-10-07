def filter_by_course(rows, course: str) -> list:
    """Kthen vetëm rreshtat me kursin e kërkuar (p.sh., 'Python')."""
    return [r for r in rows if r[3] == course]

def filter_by_city(rows, city: str) -> list:
    """Kthen vetëm rreshtat me qytetin e kërkuar (p.sh., 'Tiranë')."""
    return [r for r in rows if r[2] == city]

def sum_payments(rows) -> float:
    """Shuma e fushës pagesa."""
    return sum(r[4] for r in rows)

def avg_age(rows) -> float:
    """Mesatarja e moshës, ose -1 nëse lista bosh."""
    if not rows:
        return -1
    return round(sum(r[1] for r in rows) / len(rows), 2)

if __name__ == "__main__":
    from A_data import RAW, parse_csv
    from B_clean import clean_rows

    te_dhenat = clean_rows(parse_csv(RAW))

    python_rows = filter_by_course(te_dhenat, "Python")
    excel_rows = filter_by_course(te_dhenat, "Excel")
    tirane_rows = filter_by_city(te_dhenat, "Tiranë")

    print(f"Python: {len(python_rows)} regjistrime | Shuma: {sum_payments(python_rows)} EUR")
    print(f"Excel: {len(excel_rows)} regjistrime | Shuma: {sum_payments(excel_rows)} EUR")

    mesatarja = avg_age(tirane_rows)
    if mesatarja == -1:
        print("Tiranë | Mesha e moshës: Nuk ka të dhëna")
    else:
        print(f"Tiranë | Mesha e moshës: {mesatarja}")
