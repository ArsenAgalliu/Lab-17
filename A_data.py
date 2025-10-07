RAW = """Angjelin Kola,17,Tiranë,Python,120
Ardit Bosi,19,Durrës,Excel,80
Arsen Agalliu ,18, Tiranë ,Python, 120
Jon Duka,17,Shkodër,Python,90
Eldi Gjypi,18,Elbasan,Excel,80
,17,Tiranë,Python,120
Deivid L,18,Tiranë,Python,abc"""

def parse_csv(raw: str) -> list[tuple[str, int, str, str, float]]:
    """
    Ndaj rreshtat me '\n', më pas fushat me ','.
    Kthe listë tuplesh: (emri, mosha, qyteti, kursi, pagesa).
    Rreshtat me fusha të munguara ose pagesë jo-numerike – HIDHI poshtë.
    Hape/trim hapësirat e tepërta në fusha string.
    """
    rezultat = []
    rreshtat = raw.strip().split('\n')
    for rresht in rreshtat:
        fusha = rresht.split(',')
        if len(fusha) != 5:
            continue
        emri = fusha[0].strip()
        mosha_str = fusha[1].strip()
        qyteti = fusha[2].strip()
        kursi = fusha[3].strip()
        pagesa_str = fusha[4].strip()

        if emri == "":
            continue
        try:
            mosha = int(mosha_str)
            pagesa = float(pagesa_str)
        except ValueError:
            continue

        rezultat.append((emri, mosha, qyteti, kursi, pagesa))
    return rezultat

if __name__ == "__main__":
    te_dhenat = parse_csv(RAW)
    print(f"Rreshta të vlefshëm: {len(te_dhenat)}")
