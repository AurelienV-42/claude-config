"""
Récupère et filtre le listing officiel des hébergements touristiques
enregistrés en Wallonie (Tourisme Wallonie / ex-CGT) sur le code postal 5170.

Source officielle, mise à jour mensuellement par Tourisme Wallonie.
URL stable du listing : voir LISTING_URL ci-dessous (peut bouger de mois
en mois -> /YYYY/MM/Listing_Enregistres.xlsx). Si 404, fallback HTML.

Dépendances : requests, pandas, openpyxl
    pip install requests pandas openpyxl
"""

import re
from pathlib import Path
import requests
import pandas as pd
from bs4 import BeautifulSoup

LISTING_PAGE = "https://www.tourismewallonie.be/hebergements-enregistres/"
DEFAULT_LISTING_URL = (
    "https://www.tourismewallonie.be/wp-content/uploads/"
    "2026/02/Listing_Enregistres.xlsx"
)
TARGET_CP = "5170"  # Profondeville
OUT_DIR = Path("./out")
OUT_DIR.mkdir(exist_ok=True)


def find_listing_url() -> str:
    """Récupère le lien xlsx courant depuis la page officielle.
    Le nom du fichier change quand Tourisme Wallonie republie une version
    (chemin /YYYY/MM/...), donc on ne hardcode pas.
    """
    try:
        r = requests.get(LISTING_PAGE, timeout=15)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        for a in soup.find_all("a", href=True):
            if a["href"].lower().endswith(".xlsx") and "listing" in a["href"].lower():
                return a["href"]
    except Exception as e:
        print(f"[warn] scraping page échoué ({e}), fallback URL connue")
    return DEFAULT_LISTING_URL


def download(url: str) -> Path:
    print(f"[*] download {url}")
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    out = OUT_DIR / "Listing_Enregistres.xlsx"
    out.write_bytes(r.content)
    print(f"[*] {len(r.content):,} bytes -> {out}")
    return out


def find_postal_col(df: pd.DataFrame) -> str:
    """Le fichier officiel n'a pas de schéma figé. On cherche heuristiquement
    la colonne code postal (nom contenant 'postal' ou 'cp', ou colonne dont
    le contenu ressemble à 4 chiffres belges)."""
    candidates = [
        c for c in df.columns
        if re.search(r"(postal|^cp$|code\s*postal|zip)", str(c), re.I)
    ]
    if candidates:
        return candidates[0]
    # fallback : colonne dont >50% des valeurs matchent ^[1-9]\d{3}$
    for c in df.columns:
        sample = df[c].dropna().astype(str).head(200)
        if len(sample) and (sample.str.match(r"^[1-9]\d{3}$").mean() > 0.5):
            return c
    raise ValueError("Colonne code postal introuvable. Colonnes : "
                     + ", ".join(map(str, df.columns)))


def main():
    url = find_listing_url()
    xlsx = download(url)

    # Le fichier peut avoir plusieurs feuilles (par type d'hébergement).
    # On lit tout et on concatène.
    sheets = pd.read_excel(xlsx, sheet_name=None, dtype=str)
    print(f"[*] feuilles : {list(sheets.keys())}")

    parts = []
    for name, df in sheets.items():
        if df.empty:
            continue
        df = df.copy()
        df["__sheet__"] = name
        parts.append(df)
    full = pd.concat(parts, ignore_index=True, sort=False)
    print(f"[*] total lignes Wallonie : {len(full):,}")

    cp_col = find_postal_col(full)
    print(f"[*] colonne CP détectée : {cp_col!r}")

    # Normalisation : on garde 4 chiffres, strip espaces
    full[cp_col] = full[cp_col].astype(str).str.extract(r"(\d{4})", expand=False)
    hits = full[full[cp_col] == TARGET_CP].copy()

    print(f"[*] hits CP {TARGET_CP} : {len(hits)}")
    if hits.empty:
        return

    # Sauvegarde
    out_csv = OUT_DIR / f"hebergements_{TARGET_CP}.csv"
    out_xlsx = OUT_DIR / f"hebergements_{TARGET_CP}.xlsx"
    hits.to_csv(out_csv, index=False)
    hits.to_excel(out_xlsx, index=False)

    # Aperçu : si une colonne 'Localité' / 'Commune' existe on affiche un
    # breakdown (5170 couvre Profondeville, Bois-de-Villers, Lustin, Arbre,
    # Lesve, Rivière).
    loc_col = next(
        (c for c in hits.columns
         if re.search(r"(localit|commune|ville)", str(c), re.I)),
        None,
    )
    if loc_col:
        print("\nRépartition par localité :")
        print(hits[loc_col].value_counts().to_string())

    print(f"\nFichiers écrits : {out_csv}, {out_xlsx}")


if __name__ == "__main__":
    main()
