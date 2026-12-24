"""FT - Achat (facture) et itinéraire."""
import pytest

pytestmark = pytest.mark.ft


def test_achat_aller_retour_facture(client):
    """TC-FT-17 : achat 2 passagers aller-retour -> facture totale 1400 $."""
    r = client.buy_one_flight(passengers="2",
                              passengers_names=["Ghassen Saidi", "Amin Saidi"])
    assert r.status_code == 200
    assert "Reservation Made!" in r.text
    assert "GhassenSaidi's Flight Invoice" in r.text
    assert "2 Coach Class tickets" in r.text
    assert "$1400" in r.text
    assert "1234567812345678" in r.text or "Total Charged" in r.text


def test_achat_aller_simple(client):
    """TC-FT-18 : achat aller simple 1 passager -> facture 350 $."""
    r = client.buy_one_flight(passengers="1", roundtrip=False)
    assert "Reservation Made!" in r.text
    assert "A Coach Class ticket" in r.text
    assert "$350" in r.text


def test_reservation_apparait_dans_itineraire(client):
    """TC-FT-19 : après achat, l'itinéraire affiche la réservation et les passagers."""
    client.buy_one_flight(passengers="2",
                          passengers_names=["Ghassen Saidi", "Amin Saidi"])
    r = client.itinerary()
    assert r.status_code == 200
    assert "Flight Transaction Summary" in r.text
    assert "Ghassen Saidi" in r.text
    assert "Amin Saidi" in r.text
    assert "2 Coach class tickets" in r.text


def test_suppression_reservation_itineraire(client):
    """TC-FT-20 : cocher un vol et supprimer -> itinéraire de nouveau vide."""
    client.buy_one_flight(passengers="1")
    itin = client.itinerary()
    assert "Flight Transaction Summary" in itin.text
    r = client.remove_first_flight(itin.text)
    assert r.status_code == 200
    assert "No flights have been reserved" in r.text


def test_deux_achats_cumules_dans_itineraire(client):
    """TC-FT-21 : deux achats successifs -> deux lignes dans l'itinéraire."""
    client.buy_one_flight(passengers="1")
    client.buy_one_flight(passengers="1", arrive="London")
    r = client.itinerary()
    assert r.text.count("Flight Transaction Summary") >= 1
    # chaque bloc "ticket" contient une checkbox numérotée
    assert 'name="1"' in r.text
    assert 'name="2"' in r.text
