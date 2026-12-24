"""BT - Valeurs limites : dates et villes."""
import pytest

pytestmark = [pytest.mark.bt, pytest.mark.bug]


@pytest.mark.xfail(reason="Bug WT-57: depart = arrivee accepte, vols Denver->Denver a 0 $.")
def test_depart_egal_arrivee_refuse(client):
    """TC-BT-07 : même ville de départ et d'arrivée -> aucun vol a 0 $ ne doit etre propose."""
    r = client.search_flights(depart="Denver", arrive="Denver")
    outbound, _ = client.extract_flights(r.text)
    prix = [int(v.split(";")[1]) for v in outbound]
    assert prix == [] or min(prix) > 0


@pytest.mark.xfail(reason="Bug WT-56: date de retour anterieure au depart acceptee.")
def test_retour_avant_depart_refuse(client):
    """TC-BT-08 : returnDate < departDate -> doit etre rejete."""
    r = client.search_flights(depart_date="07/08/2027",
                              return_date="07/01/2027")
    outbound, retours = client.extract_flights(r.text)
    assert outbound == [] and retours == []


@pytest.mark.xfail(reason="Bug WT-56: format de date libre accepte (2027-13-45), "
                           "la page tronque ou propose des vols sans controle.")
def test_format_date_incorrect(client):
    """TC-BT-09 : departDate='2027-13-45' (mauvais format, mois 13) -> rejete proprement."""
    r = client.search_flights(depart_date="2027-13-45")
    outbound, _ = client.extract_flights(r.text)
    assert outbound == []
    assert "</html>" in r.text.lower()


def test_dates_nominales_bornes(client):
    """TC-BT-10 : départ aujourd'hui+30 / retour +37 -> vols proposes (cas nominal)."""
    r = client.search_flights(passengers="1", roundtrip=True)
    outbound, retours = client.extract_flights(r.text)
    assert len(outbound) == 4 and len(retours) == 4
    assert all(int(v.split(";")[1]) > 0 for v in outbound + retours)
