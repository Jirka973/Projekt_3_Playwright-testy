from playwright.sync_api import Page, expect


def odmitnout_cookies(page: Page):
    # Pokus o kliknutí na tlačítko "Odmítnout" pro cookies. 
    btn_odmitnout = page.locator("#c-t-bn")

    if btn_odmitnout.is_visible():
        btn_odmitnout.click()


def test_datart_notebooky_url(page: Page):
    page.goto("https://www.datart.cz")
    odmitnout_cookies(page)

    # Najdeme první odkaz na notebooky a klikneme na něj.
    notebooky_link = page.get_by_role("link", name="Notebooky").first

    if notebooky_link.is_visible():
        notebooky_link.click()

    # Ověřime, že URL stránky a nadpis obsahují slovo "notebooky" .
    assert "notebooky" in page.url

    h1_locator = page.locator("h1").first
    if h1_locator.is_visible():
        assert "Notebook" in h1_locator.inner_text()



def test_datart_filtr_nove_notebooky(page: Page):
    page.goto("https://www.datart.cz/notebooky.html")
    odmitnout_cookies(page)

    # Klikneme na tlačítko "Filtrovat".
    filtrovat_button = page.get_by_role("button", name="Filtrovat").first
    if filtrovat_button.is_visible():
        filtrovat_button.click()

    # Najdeme checkbox "Nové" a zaškrtneme ho.
    nove_checkbox = page.get_by_role("checkbox", name="Nové").first
    if nove_checkbox.is_visible():
        nove_checkbox.check()

    # Klikneme na tlačítko "Zobrazit výsledky".
    zobrazit_vysledky_button = page.get_by_role("button", name="Zobrazit výsledky").first
    if zobrazit_vysledky_button.is_visible():
        zobrazit_vysledky_button.click()

    # Počkáme na změnu URL. (V případě, že by to trvalo déle, ale nejspíš to není ani potřeba. Je to jen jistota.)
    page.wait_for_timeout(2000)

    # Ověříme, že se změnila URL a obsahuje "/filter/v:-8:1". (v:-8:1 je hodnota, která se přidá do URL po zaškrtnutí checkboxu "Nové" a kliknutí na tlačítko "Zobrazit výsledky".)
    assert "/filter/v:-8:1" in page.url


def test_datart_pridani_do_kosiku(page: Page):
    page.goto("https://www.datart.cz/notebooky.html")
    odmitnout_cookies(page)

    # Klikneme na první produkt v seznamu se slovem Lenovo v názvu.
    product_link = page.get_by_text("Lenovo").first

    if product_link.is_visible():
        product_link.click()

    # Najdeme tlačítko "Do košíku" a klikneme na něj. 
    pridat_do_kosiku_btn = page.locator("button").filter(has_text="Do košíku").first

    if pridat_do_kosiku_btn.is_visible():
        pridat_do_kosiku_btn.click()

    # Po kliknutí na tlačítko Do košíku, se objeví popup s dalším tlačítkem "Do košíku", na to klikneme znovu.
    # Poté by se v košíku měl objevit vybraný produkt a s ním i tlačítko Pokračovat. Ověříme, že je tlačítko Pokračovat viditelné.
    popup_kosik_btn = page.get_by_role("link", name="Do košíku").first
    expect(popup_kosik_btn).to_be_visible()
    popup_kosik_btn.click() 

    pokracovat_btn = page.get_by_text("Pokračovat").first
    assert pokracovat_btn.is_visible()