# Automatizované testy webu Datart.cz

Tento projekt obsahuje tři automatizované testy webové stránky Datart.cz (https://www.datart.cz) vytvořené pomocí frameworku Playwright v Pythonu.  
Testy jsou psané za použití pluginu "pytest-playwright".

# Obsah projektu
Soubor projektu:
- "Test_datart.py" – obsahuje 3 automatizované testy

# Použité technologie
- Python
- Pytest
- Playwright
- pytest-playwright

# Instalace
Nejprve je potřeba nainstalovat potřebné balíčky:
pip install pytest-playwright
playwright install

# Spuštění testůw
Testy lze spustit příkazem:
"pytest" nebo "python -m pytest"

Pokud chci vidět průběh testů přímo v prohlížeči, mohu použít:
"pytest --headed --slowmo 1000"

# Popis testů
Projekt obsahuje tyto 3 testy:

1. **Ověření URL adresy po prokliknutí do sekce notebooků**  
   Test otevře hlavní stránku Datart.cz, zavře cookies lištu, klikne na sekci notebooků a ověří, že se v URL adrese nachází slovo `notebooky`.

2. **Filtrování produktů v kategorii notebooků**  
   Test otevře stránku s notebooky, klikne na tlačítko "Filtrovat", zaškrtne konkrétní checkbox (Nové) a po kliknutí na tlačítko "Zobrazit výsledky" ověří změnu URL adresy.

3. **Přidání produktu do košíku**  
   Test vybere jeden produkt a rozklikne ho, klikne na tlačítko "Do košíku", následně přejde do košíku a ověří, že byl produkt přidán.

# Poznámka
Testy byly vytvořeny na základě veřejně dostupného webu, jehož struktura se může v čase měnit.  
V případě změny HTML struktury nebo textů na stránce může být potřeba upravit použité lokátory.
