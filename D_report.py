def as_money(v: float) -> str:
    """Kthen string me 2 shifra decimale, p.sh. 160.0 → '160.00'."""
    return f"{v:.2f}"

def city_summary(rows, city: str) -> str:
    """Përdor filter_by_city, sum_payments, avg_age, as_money dhe kthen një rresht raporti."""
    from C_query import filter_by_city, sum_payments, avg_age

    filtered = filter_by_city(rows, city)
    total = as_money(sum_payments(filtered))
    mesatarja = avg_age(filtered)
    mesatarja_str = f"{mesatarja:.2f}" if mesatarja != -1 else "N/A"
    return f"Qyteti: {city} | Regjistrime: {len(filtered)} | Shuma: {total} EUR | Mesha moshës: {mesatarja_str}"

def course_summary(rows, course: str) -> str:
    """Ngjashëm me city_summary por për kursin."""
    from C_query import filter_by_course, sum_payments

    filtered = filter_by_course(rows, course)
    total = as_money(sum_payments(filtered))
    return f"Kursi: {course} | Regjistrime: {len(filtered)} | Shuma: {total} EUR"

if __name__ == "__main__":
    from A_data import RAW, parse_csv
    from B_clean import clean_rows

    te_dhenat = clean_rows(parse_csv(RAW))

    print(course_summary(te_dhenat, "Python"))
    print(course_summary(te_dhenat, "Excel"))
    print(city_summary(te_dhenat, "Tiranë"))
    print(city_summary(te_dhenat, "Durrës"))
