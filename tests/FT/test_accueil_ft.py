"""FT - Accueil et navigation générale (WebToursClient.welcome/nav)."""
import pytest

pytestmark = pytest.mark.ft


def test_page_index_frameset(anon):
    """TC-FT-01 : la page d'accueil charge header + welcome.pl."""
    r = anon.get("/WebTours/index.htm")
    assert r.status_code == 200
    assert "<frameset" in r.text
    assert 'src="header.html"' in r.text
    assert "/cgi-bin/welcome.pl?signOff=true" in r.text


def test_page_home_bienvenue(anon):
    """TC-FT-02 : page d'accueil interne avec message de bienvenue."""
    r = anon.get("/WebTours/home.html")
    assert r.status_code == 200
    assert "Welcome to the Web Tours site." in r.text
    assert "sign up now" in r.text


def test_welcome_cree_cookie_mso(anon):
    """TC-FT-03 : welcome.pl crée le cookie de session MSO (SID)."""
    c = anon  # anon.welcome() a déjà été appelé par la fixture
    assert "MSO" in c.session.cookies
    assert "SID" in c.session.cookies["MSO"]
    r = c.get("/cgi-bin/welcome.pl", params={"signOff": "true"})
    assert 'name="navbar"' in r.text
    assert 'name="info"' in r.text


def test_nav_affiche_formulaire_connexion(anon):
    """TC-FT-04 : nav.pl non connecté = formulaire Username/Password + jeton."""
    r = anon.get("/cgi-bin/nav.pl", params={"in": "home"})
    assert r.status_code == 200
    assert 'name="username"' in r.text
    assert 'name="password"' in r.text
    assert 'name="userSession"' in r.text
    assert "Login" in r.text


def test_formulaire_inscription_accessible(anon):
    """TC-FT-05 : lien signup -> formulaire Customer Profile complet."""
    r = anon.get("/cgi-bin/login.pl",
                 params={"username": "", "password": "", "getInfo": "true"})
    assert r.status_code == 200
    assert "Customer Profile" in r.text
    for field in ("username", "password", "passwordConfirm",
                  "firstName", "lastName", "address1", "address2"):
        assert f'name="{field}"' in r.text, field


def test_assets_statiques_accessibles(anon):
    """TC-FT-06 : header.html et images principales servies en 200."""
    for path in ("/WebTours/header.html",):
        r = anon.get(path)
        assert r.status_code == 200
    r = anon.get("/WebTours/images/mer_login.gif")
    assert r.status_code == 200
    assert len(r.content) > 0
