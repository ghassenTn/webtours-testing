"""PT - Permissions : accès sans connexion, isolation entre comptes, injection."""
import pytest

from conftest import WebToursClient, unique_username

pytestmark = pytest.mark.pt


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug critique WT-53: admin.pl (configuration serveur) accessible "
                           "sans aucun login, code 200 avec la page d'administration.")
def test_admin_sans_authentification(anon):
    """TC-PT-01 : admin.pl sans session -> 401/redirection attendu (actuel : 200)."""
    r = anon.get("/cgi-bin/admin.pl")
    assert r.status_code in (401, 302, 403)
    assert "Web Tours Admin Page" not in r.text


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-54: reservations.pl (recherche de vols) accessible sans login.")
def test_recherche_sans_authentification(anon):
    """TC-PT-02 : formulaire de recherche sans compte -> doit etre protege."""
    r = anon.search_form()
    assert "Find Flight" not in r.text


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-54: achat complet (buyFlights) possible sans compte, "
                           "facture 'Reservation Made' emise alors que rien n'est sauvegarde.")
def test_achat_sans_authentification(anon):
    """TC-PT-03 : buyFlights sans cookie utilisateur -> refuse (actuel : facture emise)."""
    r = anon.buy_one_flight(passengers="1")
    assert "Reservation Made" not in r.text


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-54: itinerary.pl repond 200 sans authentification "
                           "(devrait rediriger vers le login).")
def test_itineraire_sans_authentification(anon):
    """TC-PT-04 : itinerary.pl sans cookie MTUserInfo -> redirection login attendue."""
    r = anon.itinerary()
    assert r.status_code in (302, 401, 403) or "Login" in r.text or \
        "sign" in r.text.lower()


def test_isolation_entre_comptes(anon, client):
    """TC-PT-05 : l'utilisateur B ne voit pas les reservations de l'utilisateur A."""
    client.buy_one_flight(passengers="1",
                          passengers_names=["Client Confidentiel"])
    autre = WebToursClient()
    autre.register(username=unique_username("autre"), password="secret123")
    itin = autre.itinerary()
    assert "Client Confidentiel" not in itin.text


def test_cookie_forge_autre_utilisateur(anon, client):
    """TC-PT-06 : cookie MTUserInfo forge (username d'autrui, hash faux)
    -> donnees de la victime absentes de l'itineraire."""
    client.buy_one_flight(passengers="1",
                          passengers_names=["Victime Secret"])
    forge = WebToursClient()
    forge.session.cookies.set(
        "MTUserInfo",
        f"username&{client.username}&hash&999&firstName&Eve&lastName&X")
    itin = forge.itinerary()
    assert "Victime Secret" not in itin.text


def test_apres_deconnexion_donnees_inaccessibles(client):
    """TC-PT-07 : apres signOff, les reservations ne sont plus affichees."""
    client.buy_one_flight(passengers="1",
                          passengers_names=["Apres Deconnexion"])
    client.signoff()
    itin = client.itinerary()
    assert "Apres Deconnexion" not in itin.text


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug securite WT-60: le mot de passe errone est recopie en clair "
                           "dans l'URL (Location/frame src) de la page d'erreur.")
def test_mot_de_passe_pas_dans_url(client, anon):
    """TC-PT-08 : echec de login -> le mot de passe ne doit jamais apparaitre dans l'URL."""
    r = anon.login(client.username, "motdepasseFaux123")
    assert "motdepasseFaux123" not in r.text


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug critique WT-59 (XSS stockee): un prenom <script> est recopie "
                           "brut dans la facture ET dans l'itineraire.")
def test_xss_prenom_non_echappe(client):
    """TC-PT-09 : firstName='<script>alert(1)</script>' -> doit etre echappe (actuel : brut)."""
    payload = "<script>alert(1)</script>"
    r = client.buy_one_flight(passengers="1", first_name=payload)
    assert payload not in r.text
    itin = client.itinerary()
    assert payload not in itin.text
