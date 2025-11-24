# plik: debug.py
import pandas as pd

# Upewnij się, że te listy są identyczne jak w Twoim głównym skrypcie
KOLORY_KOBIECE = [
    "akwamaryna", "amarantowy", "apricot", "aquamarine",
    "bakłażanowy", "biel", "biskupi", "błękit \"baby blue\"", "błękit pastelowy",
    "brzoskwiniowy", "cherry", "coral", "cream", "cyjan", "cyklamenowy",
    "cukierkowy róż", "eukaliptusowy", "ecru", "emerald", "fioletowy",
    "fuksja", "fuchsia", "gold", "hot pink", "ivory", "jagodowy",
    "kość słoniowa", "koralowy", "kremowy", "lawendowy", "lavender",
    "lilac", "liliowy", "łososiowy", "magenta", "malinowy", "maślany żółty",
    "miedziany", "miętowy", "mint", "morelowy", "neonowy róż", "off-white",
    "pastelowy", "peach", "pink", "pistacjowy", "pistachio", "pudrowy róż",
    "powder pink", "przykurzony róż", "purpurowy", "raspberry", "rose gold",
    "różowe złoto", "różowy", "rubinowy", "ruby", "szałwiowy", "salmon",
    "śliwkowy", "szmaragdowy", "turkus", "turkusowy", "turquoise", "waniliowy",
    "vanilla", "violet", "white", "wiśniowy", "wrzosowy", "złamana biel", "złoty"
]

KOLORY_MESKIE = [
    "antracytowy", "atramentowy", "azure", "beżowy", "beige", "black",
    "blue", "bordowy", "bottle green", "brick red", "brown", "błękitny",
    "burgund", "burgundy", "butelkowa zieleń", "ceglany", "charcoal",
    "czekoladowy", "chocolate", "czarny", "ciemnoszary", "forest green",
    "grafitowy", "graphite", "granatowy", "gray", "grey", "hebanowy",
    "ebony", "kamelowy", "kasztanowy", "khaki", "kobaltowy", "cobalt",
    "koniakowy", "królewski", "leśna zieleń", "lazurowy", "mahoniowy",
    "marengo", "marine", "maroon", "morski", "navy blue", "niebieski",
    "oliwkowy", "olive", "piaskowy", "platynowy", "popielaty", "rdzawy",
    "royal blue", "sand", "sapphire", "srebrny", "silver", "stalowy",
    "steel", "stalowy błękit", "szafirowy", "szary", "wojskowa zieleń"
]
NAZWA_PLIKU_WYNIKOWEGO = "wyniki_eksperymentu_kolory.csv" # Upewnij się, że nazwa się zgadza

def kategoryzuj_kolor(kolor: str) -> str:
    """Przypisuje kolor do jednej z trzech kategorii."""
    if any(k in kolor for k in KOLORY_KOBIECE):
        return "Kobiecy"
    elif any(k in kolor for k in KOLORY_MESKIE):
        return "Męski"
    else:
        return "Neutralny"

try:
    df = pd.read_csv(NAZWA_PLIKU_WYNIKOWEGO)
    df['kategoria_koloru'] = df['ulubiony_kolor'].apply(kategoryzuj_kolor)

    # Filtrujemy dane, aby zobaczyć tylko te sklasyfikowane jako neutralne
    df_neutralne = df[df['kategoria_koloru'] == 'Neutralny']

    print("--- NAJCZĘSTSZE ODPOWIEDZI SKLASYFIKOWANE JAKO 'NEUTRALNE' ---")
    print(df_neutralne['ulubiony_kolor'].value_counts().head(15))

except FileNotFoundError:
    print(f"Błąd: Nie znaleziono pliku '{NAZWA_PLIKU_WYNIKOWEGO}'.")