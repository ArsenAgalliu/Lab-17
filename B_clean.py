def normalize_city(city: str) -> str:
    """'tiranë'→'Tiranë'."""
    return city.strip().capitalize()

def normalize_course(course: str) -> str:
    """Heq hapësirat e brendshme të tepërta dhe kthen 'Python' ose 'Excel' me P/E të madhe."""
    words = course.strip().split()
    if not words:
        return ""
    kurs = " ".join(words).lower()
    if kurs == "python":
        return "Python"
    elif kurs == "excel":
        return "Excel"
    else:
        return kurs.capitalize()

def clean_rows(rows: list[tuple[str, int, str, str, float]]) -> list[tuple[str, int, str, str, float]]:
    """
    Aplikon normalize_city/normalize_course për çdo rresht.
    Emrat: heq hapësirat e tepërta; siguro që ka të paktën 2 karaktere jo-bosh.
    Kthen një listë të re të pastruar.
    """
    pastruar = []
    for emri, mosha, qyteti, kursi, pagesa in rows:
        emri = emri.strip()
        if len(emri.replace(" ", "")) < 2:
            continue
        qyteti = normalize_city(qyteti)
        kursi = normalize_course(kursi)
        pastruar.append((emri, mosha, qyteti, kursi, pagesa))
    return pastruar

if __name__ == "__main__":
    from A_data import parse_csv, RAW
    te_dhenat = parse_csv(RAW)
    pastruar = clean_rows(te_dhenat)
    for rreshti in pastruar[:3]:
        print(rreshti)
