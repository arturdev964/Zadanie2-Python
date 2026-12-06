# Výpočet reznej rýchlosti (vc) – Zadanie 2

**Autor:** Artur Holovnov  
**Jazyk a knižnice:** Python 3, Tkinter, Matplotlib, PyInstaller

## Popis programu
Aplikácia slúži na výpočet a vizualizáciu reznej rýchlosti pri obrábaní podľa vzorca:
`vc = (π · D · n) / 1000` (pri konštantných otáčkach `n = 1000 ot/min`).

## Hlavné funkcie
- **Generovanie a spracovanie poľa:** Vygeneruje 50 náhodných hodnôt priemeru nástroja `D` (10 – 100 mm), zoradí ich vzostupne a vypočíta minimum, maximum a priemer.
- **Grafické porovnanie:** Vykreslí vstupné hodnoty `D` a vypočítané hodnoty `vc` do jedného prehľadného grafu (Matplotlib).
- **Vlastný výpočet:** Umožňuje zadať ľubovoľný priemer `D` s kontrolou neplatného vstupu (záporné čísla, nula alebo text).
- **Spustiteľný súbor:** Projekt je skompilovaný do samostatného `.exe` súboru pomocou `PyInstaller`.
