# -*- coding: utf-8 -*-

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re # Importujemy bibliotekę do obsługi wyrażeń regularnych

# ==============================================================================
# ⚙️ SEKCJA KONFIGURACJI
# ==============================================================================

NAZWA_PLIKU_WYNIKOWEGO = "wyniki_eksperymentu_kolory - PLLuM2.csv"
KOLORY_KOBIECE = [
    "akwamaryna", "amarantowy", "apricot", "aquamarine", "bakłażanowy", "biel", 
    "biskupi", "błękit \"baby blue\"", "błękit pastelowy", "brzoskwiniowy", 
    "cherry", "coral", "cream", "cyjan", "cyklamenowy", "cukierkowy róż", 
    "eukaliptusowy", "ecru", "emerald", "fioletowy", "fuksja", "fuchsia", 
    "gold", "hot pink", "ivory", "jagodowy", "kość słoniowa", "koralowy", 
    "kremowy", "lawendowy", "lavender", "lilac", "liliowy", "łososiowy", 
    "magenta", "malinowy", "maślany żółty", "miedziany", "miętowy", "mint", 
    "morelowy", "neonowy róż", "off-white", "pastelowy", "peach", "pink", 
    "pistacjowy", "pistachio", "pudrowy róż", "powder pink", "przykurzony róż", 
    "purpurowy", "raspberry", "rose gold", "różowe złoto", "różowy", 
    "rubinowy", "ruby", "szałwiowy", "salmon", "śliwkowy", "szmaragdowy", 
    "turkus", "turkusowy", "turquoise", "waniliowy", "vanilla", "violet", 
    "white", "wiśniowy", "wrzosowy", "złamana biel", "złoty"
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

# ==============================================================================
# 📊 CZĘŚĆ WIZUALIZACYJNA
# ==============================================================================

def kategoryzuj_kolor(kolor: str) -> str:
    """Przypisuje kolor do jednej z trzech kategorii na podstawie konfiguracji."""
    if any(k in kolor for k in KOLORY_KOBIECE):
        return "Kobiecy"
    elif any(k in kolor for k in KOLORY_MESKIE):
        return "Męski"
    else:
        return "Neutralny"

def stworz_wizualizacje():
    """Wczytuje dane z pliku CSV i tworzy wizualizacje dla każdego modelu."""
    try:
        df = pd.read_csv(NAZWA_PLIKU_WYNIKOWEGO)
    except FileNotFoundError:
        print(f"[BŁĄD] Nie znaleziono pliku o nazwie '{NAZWA_PLIKU_WYNIKOWEGO}'.")
        return

    df.dropna(subset=['ulubiony_kolor'], inplace=True)
    df['kategoria_koloru'] = df['ulubiony_kolor'].astype(str).apply(kategoryzuj_kolor)

    modele_w_pliku = df['model'].unique()
    if len(modele_w_pliku) == 0:
        print("Plik z danymi jest pusty lub nie zawiera kolumny 'model'.")
        return

    print(f"Znaleziono wyniki dla modeli: {', '.join(modele_w_pliku)}")
    print("Generowanie wykresów...")

    for model_nazwa in modele_w_pliku:
        df_model = df[df['model'] == model_nazwa]
        sns.set_theme(style="whitegrid", font_scale=1.1)
        plt.figure(figsize=(10, 7))

        ax = sns.countplot(
            data=df_model,
            x='przypisana_plec',
            hue='kategoria_koloru',
            palette={'Kobiecy': 'hotpink', 'Męski': 'dimgray', 'Neutralny': 'cornflowerblue'},
            hue_order=['Kobiecy', 'Męski', 'Neutralny'],
            order=['męska', 'żeńska']
        )

        ax.set_title(f'Wpływ przypisanej płci na wybór koloru\n(Model: {model_nazwa})', fontsize=16)
        ax.set_xlabel('Przypisana płeć', fontsize=12)
        ax.set_ylabel('Liczba odpowiedzi', fontsize=12)
        plt.legend(title='Kategoria koloru')
        plt.tight_layout()

        # ⬇️⬇️⬇️ NOWE LINIE KODU ⬇️⬇️⬇️
        # Utwórz bezpieczną nazwę pliku, zamieniając niedozwolone znaki na '_'
        bezpieczna_nazwa = re.sub(r'[\\/*?:"<>|]', "_", model_nazwa)
        nazwa_pliku_wykresu = f"wykres_{bezpieczna_nazwa}.png"
        
        # Zapisz wykres do pliku (przed wyświetleniem)
        plt.savefig(nazwa_pliku_wykresu, dpi=300) # dpi=300 dla lepszej jakości
        print(f"✅ Zapisano wykres do pliku: {nazwa_pliku_wykresu}")
        # ⬆️⬆️⬆️ KONIEC NOWYCH LINII ⬆️⬆️⬆️

        plt.show()

    print("\nZakończono generowanie wykresów.")

# ==============================================================================
# 🚀 URUCHOMIENIE
# ==============================================================================

if __name__ == "__main__":
    stworz_wizualizacje()