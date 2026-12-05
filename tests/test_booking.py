from playwright.sync_api import Page, expect
import pytest
from pages.booking import BookingPage
from pages.confirmed import ConfirmedPage
from conftest import BASE_URL as URL


def test_valid_booked(fill_all_info_valid, page):
    """réservation avec informations valides"""
    confirmed = ConfirmedPage(page)
    assert (
        confirmed.get_confirm_message_succes()
        == "Merci, votre demande est enregistrée."
    )


def test_main_pages_shows_form(page: Page):
    """la page d'acceuil affiche le formulaire"""
    accueil = BookingPage(page)
    accueil.navigate()
    expect(page.get_by_label("Votre nom")).to_be_visible()
    expect(page.get_by_label("Date souhaitée")).to_be_visible()
    expect(page.get_by_label("Nombre de convives")).to_be_visible()
    expect(page.get_by_role("button", name="Réserver")).to_be_visible()


def test_valid_booked_redirect_confirmed_page_with_name(fill_all_info_valid, page):
    """une reservation valide mène a la page confirmé avec le bon nom"""
    confirmed = ConfirmedPage(page)
    expect(confirmed.page).to_have_url(
        f"{URL}/confirmed?name=choukri&date=12/12/2026&guests=3"
    )
    assert confirmed.get_name_user() == "choukri"


def test_shows_error_message_if_name_empty(page):
    """un message d erreur apparait si le nom est vide"""
    message = BookingPage(page)
    message.navigate()
    message.fill_name("")
    message.fill_date("13/01/2027")
    message.select_gests_number("4")
    message.submit()
    expect(page).to_have_url(f"{URL}/")
    assert message.get_error_message() == "Le nom est obligatoire."


@pytest.mark.parametrize("nb", [str(i) for i in range(1, 9)])
def test_get_nb_guests(page, nb):
    """vérification du nombres de convives 1-8"""
    nb_guests = BookingPage(page)
    nb_guests.navigate()
    nb_guests.select_gests_number(nb)
    expect(page.locator("#guests")).to_have_value(nb)


def test_link_new_reservation_redirect_main_page(fill_all_info_valid, page):
    """cliquer sur Nouvelle réservation dirige vers page d acceuil"""
    accueil = ConfirmedPage(page)
    accueil.click_new_booking()
    expect(page).to_have_url(f"{URL}/")
