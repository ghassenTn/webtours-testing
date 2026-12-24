"""BT - Valeurs limites : nombre de passagers.

Le champ HTML a maxlength=8 mais aucune validation serveur : le client
HTTP peut envoyer n'importe quoi (0, négatif, texte, très grand nombre).
"""
import pytest

pytestmark = [pytest.mark.bt, pytest.mark.bug]


@pytest.mark.xfail(reason="Bug WT-55: 0 passager accepte et facture emise a 0 $.")
def test_zero_passager_facture_refusee(client):
    """TC-BT-01 : numPassengers=0 -> achat refuse (actuel : facture a 0 $)."""
    r = client.buy_one_flight(passengers="0")
    assert "Reservation Made" not in r.text


@pytest.mark.xfail(reason="Bug WT-55: passagers negatifs acceptes, total facture NEGATIF (-1400 $).")
def test_passagers_negatifs_refuses(client):
    """TC-BT-02 : numPassengers=-2 -> achat refuse (actuel : total -1400 $)."""
    r = client.buy_one_flight(passengers="-2")
    assert "Reservation Made" not in r.text


@pytest.mark.xfail(reason="Bug WT-55: valeur non numerique 'abc' acceptee comme nombre de passagers.")
def test_passagers_non_numeriques_refuses(client):
    """TC-BT-03 : numPassengers='abc' -> rejete a la recherche."""
    r = client.search_flights(passengers="abc")
    outbound, _ = client.extract_flights(r.text)
    assert outbound == []


@pytest.mark.xfail(reason="Bug WT-55: 9999 passagers acceptes a la recherche (devrait etre plafonne).")
def test_passagers_tres_grand_nombre(client):
    """TC-BT-04 : numPassengers=9999 -> rejete/plafonne (actuel : accepte)."""
    r = client.search_flights(passengers="9999")
    outbound, _ = client.extract_flights(r.text)
    assert outbound == []


@pytest.mark.xfail(reason="Bug WT-55: 9 chiffres acceptes alors que le champ limite a maxlength=8.")
def test_passagers_depassent_maxlength(client):
    """TC-BT-05 : '999999999' (9 caracteres > maxlength 8) -> rejete cote serveur."""
    r = client.search_flights(passengers="999999999")
    outbound, _ = client.extract_flights(r.text)
    assert outbound == []


def test_un_passager_borne_valide(client):
    """TC-BT-06 : borne basse valide = 1 passager -> facture normale a 350 $."""
    r = client.buy_one_flight(passengers="1", roundtrip=False)
    assert "Reservation Made" in r.text
    assert "$350" in r.text
