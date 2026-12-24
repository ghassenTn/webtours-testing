"""ET - Erreurs d'authentification et d'inscription."""
import pytest

from conftest import WebToursClient, unique_username

pytestmark = pytest.mark.et


def test_mot_de_passe_incorrect(client):
    """TC-ET-01 : mauvais mot de passe -> frameset vers error.pl?error=badPassword."""
    user = client.username
    c = WebToursClient()
    r = c.login(user, "mauvais-mot-de-passe")
    assert r.status_code == 200
    assert "error.pl?error=badPassword" in r.text
    err = c.get("/cgi-bin/error.pl", params={"error": "badPassword"})
    assert "Incorrect Password" in err.text
    assert "username/password combination you've entered is invalid" in err.text


def test_utilisateur_inexistant(anon):
    """TC-ET-02 : connexion d'un compte jamais inscrit -> même page d'erreur."""
    r = anon.login(unique_username("fantome"), "secret123")
    assert "error.pl?error=badPassword" in r.text


def test_mot_de_passe_vide(anon, client):
    """TC-ET-03 : mot de passe vide -> refusé, aucune session ouverte."""
    r = anon.login(client.username, "")
    assert "error.pl?error=badPassword" in r.text
    assert "MTUserInfo" not in anon.session.cookies or \
        "username&" not in anon.session.cookies.get("MTUserInfo", "")


def test_inscription_confirmation_mot_de_passe_differente(anon):
    """TC-ET-04 : password != passwordConfirm -> 'password is invalid', compte non créé."""
    user = unique_username("et")
    r = anon.register(username=user, password="secret123", confirm="autre123")
    assert "Your password is invalid" in r.text
    # le compte ne doit pas permettre de se connecter ensuite
    r2 = anon.login(user, "secret123")
    assert "error.pl?error=badPassword" in r2.text


def test_inscription_mot_de_passe_vide(anon):
    """TC-ET-05 : inscription sans mot de passe -> refusée."""
    r = anon.register(username=unique_username("et"), password="", confirm="")
    assert "Your password is invalid" in r.text


def test_inscription_username_deja_pris(anon, client):
    """TC-ET-06 : réinscrire un username existant -> 'username is taken'."""
    r = anon.register(username=client.username, password="secret123")
    assert "Your username is taken" in r.text


def test_inscription_username_caracteres_speciaux(anon):
    """TC-ET-07 : username avec caractères non alphanumériques -> 'username is invalid'."""
    r = anon.register(username="mauvais user!", password="secret123")
    assert "Your username is invalid" in r.text


def test_connexion_sans_jeton_usersession(anon, client):
    """TC-ET-08 : login sans le jeton userSession -> page Illegal Access."""
    r = anon.login(client.username, client.password, user_session="")
    assert "Illegal Access" in r.text
    assert "bad user session" in r.text


def test_connexion_jeton_falsifie(anon, client):
    """TC-ET-09 : userSession trafiqué (checksum faux) -> Illegal Access."""
    r = anon.login(client.username, client.password, user_session="999999.faux")
    assert "Illegal Access" in r.text


def test_pages_erreur_error_pl(anon):
    """TC-ET-10 : error.pl sert les pages usernameTaken / missingEntry / invalidData."""
    r = anon.get("/cgi-bin/error.pl", params={"error": "usernameTaken"})
    assert "Username Taken" in r.text
    r = anon.get("/cgi-bin/error.pl", params={"error": "missingEntry"})
    assert "Missing Entry" in r.text
    r = anon.get("/cgi-bin/error.pl", params={"error": "quelquechose"})
    assert "Server Validation Error" in r.text
