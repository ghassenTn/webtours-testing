"""FT - Inscription, connexion, déconnexion."""
import pytest

from conftest import WebToursClient, unique_username

pytestmark = pytest.mark.ft


def test_inscription_nouveau_compte(anon):
    """TC-FT-07 : inscription d'un nouveau visiteur -> page de bienvenue + cookie."""
    user = unique_username("ft")
    r = anon.register(username=user, password="secret123",
                      first_name="Sami", last_name="Trabelsi")
    assert r.status_code == 200
    assert "for registering and welcome to the Web Tours family" in r.text
    cookie = anon.session.cookies.get("MTUserInfo", "")
    assert f"username&{user}" in cookie
    assert "firstName&Sami" in cookie


def test_connexion_compte_existant(client):
    """TC-FT-08 : connexion avec le bon couple -> menu + page d'accueil membre."""
    user, pwd = client.username, client.password
    client.signoff()
    client.welcome()
    r = client.login(user, pwd)
    assert r.status_code == 200
    assert "nav.pl?page=menu&in=home" in r.text
    assert "login.pl?intro=true" in r.text
    intro = client.get("/cgi-bin/login.pl", params={"intro": "true"})
    assert f"Welcome, <b>{user}</b>" in intro.text


def test_menu_apres_connexion(client):
    """TC-FT-09 : welcome.pl?page=menus charge le menu (flights/itinerary/home)."""
    r = client.get("/cgi-bin/welcome.pl", params={"page": "menus"})
    assert r.status_code == 200
    assert "nav.pl?page=menu&in=home" in r.text
    assert "login.pl?intro=true" in r.text
    menu = client.get("/cgi-bin/nav.pl", params={"page": "menu", "in": "home"})
    assert "flights.gif" in menu.text
    assert "itinerary.gif" in menu.text
    assert "signoff.gif" in menu.text


def test_deconnexion_signoff(client):
    """TC-FT-10 : signOff expire le cookie utilisateur, l'itinéraire redevient vide."""
    r = client.buy_one_flight(passengers="1")
    assert "Reservation Made" in r.text
    client.signoff()
    # le cookie MTUserInfo doit être vidé par welcome.pl?signOff=true
    assert client.session.cookies.get("MTUserInfo", "") in ("", None)
    itin = client.itinerary()
    assert "No flights have been reserved" in itin.text


def test_creation_compte_puis_reconnexion_meme_session():
    """TC-FT-11 : inscription puis déconnexion/connexion dans la même session."""
    c = WebToursClient()
    user = unique_username("ft")
    r = c.register(username=user, password="motdepasse1")
    assert "for registering" in r.text
    c.signoff()
    r = c.login(user, "motdepasse1")
    assert "nav.pl?page=menu&in=home" in r.text
