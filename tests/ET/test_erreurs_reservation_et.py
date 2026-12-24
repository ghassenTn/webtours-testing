"""ET - Erreurs dans le parcours de réservation."""
import pytest

pytestmark = pytest.mark.et


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-56: une date invalide (99/99/9999) tronque la page "
                           "au lieu d'afficher un message d'erreur clair.")
def test_date_invalide_message_erreur_propre(client):
    """TC-ET-11 : date invalide -> message d'erreur explicite (page tronquée = bug)."""
    r = client.search_flights(depart_date="99/99/9999")
    assert r.status_code == 200
    assert client.extract_flights(r.text)[0] == []
    assert any(m in r.text.lower() for m in
               ("invalid", "erreur", "error", "date")) and \
        ("</html>" in r.text.lower())


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-56: les dates passees sont acceptees "
                           "(recherche sur le passe).")
def test_date_passee_refusee(client):
    """TC-ET-12 : départ dans le passé (01/01/2020) -> doit être refusé."""
    r = client.search_flights(depart_date="01/01/2020",
                              return_date="01/08/2020")
    outbound, _ = client.extract_flights(r.text)
    assert outbound == []


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-58: achat accepte sans aucune information de paiement "
                           "(carte vide, expiration vide).")
def test_achat_sans_carte_bancaire(client):
    """TC-ET-13 : acheter avec creditCard/expDate vides -> doit être refusé."""
    r = client.buy_one_flight(passengers="1", credit_card="", exp_date="")
    assert "Reservation Made" not in r.text


@pytest.mark.bug
@pytest.mark.xfail(reason="Bug WT-58: carte bancaire non numerique (abc) et expiration "
                           "99/99 acceptees a l'achat.")
def test_achat_carte_invalide(client):
    """TC-ET-14 : creditCard='abc' + expDate='99/99' -> doit être refusé."""
    r = client.buy_one_flight(passengers="1", credit_card="abc", exp_date="99/99")
    assert "Reservation Made" not in r.text


def test_recherche_ville_inconnue(client):
    """TC-ET-15 : ville hors liste -> le serveur retombe sur un prix 0 / aucun vol valide."""
    r = client.search_flights(depart="Atlantis", arrive="Paris")
    # comportement observe : pas de crash 500, page repondue
    assert r.status_code == 200
