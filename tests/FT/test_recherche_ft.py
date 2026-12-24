"""FT - Recherche et sélection de vols."""
import pytest

pytestmark = pytest.mark.ft

VILLES = ["Denver", "Frankfurt", "London", "Los Angeles", "Paris",
          "Portland", "San Francisco", "Seattle", "Sydney", "Zurich"]


def test_formulaire_recherche_champs(client):
    """TC-FT-12 : le formulaire propose les 10 villes, dates et options de siège."""
    r = client.search_form()
    assert r.status_code == 200
    assert "Find Flight" in r.text
    for name in ("depart", "arrive", "departDate", "returnDate",
                 "numPassengers", "roundtrip", "seatPref", "seatType"):
        assert f'name="{name}"' in r.text, name
    for ville in VILLES:
        assert f'value="{ville}"' in r.text or f">{ville}<" in r.text


def test_recherche_aller_retour_liste_vols(client):
    """TC-FT-13 : Denver -> Paris aller-retour liste 4 vols à l'aller et 4 au retour."""
    r = client.search_flights(passengers="2", roundtrip=True)
    assert r.status_code == 200
    assert "Flight departing from <B>Denver</B> to <B>Paris</B>" in r.text
    outbound, retours = client.extract_flights(r.text)
    assert len(outbound) == 4
    assert len(retours) == 4
    for val in outbound:
        num, price, _date = val.split(";")
        assert num.startswith("04")  # Denver(0) -> Paris(4)
        assert int(price) > 0


def test_prix_coach_deterministe(client):
    """TC-FT-14 : prix Coach Denver->Paris 08:00 = 319 x 1.10 = 350 $ (tarif affiché)."""
    r = client.search_flights(passengers="1", roundtrip=False)
    outbound, retours = client.extract_flights(r.text)
    assert outbound[0].split(";")[1] == "350"
    assert "$ 350" in r.text
    assert retours == []  # sans aller-retour : pas de vols retour proposés


def test_prix_business_superieur_coach(client):
    """TC-FT-15 : la classe Business (x1.45) coûte plus cher que Coach."""
    r_coach = client.search_flights(passengers="1", roundtrip=False,
                                    seat_type="Coach")
    r_biz = client.search_flights(passengers="1", roundtrip=False,
                                  seat_type="Business")
    pc = int(client.extract_flights(r_coach.text)[0][0].split(";")[1])
    pb = int(client.extract_flights(r_biz.text)[0][0].split(";")[1])
    assert pb > pc
    # 319 x 1.10 x 1.45 = 508.8 -> 508
    assert pb == 508


def test_choix_vols_page_paiement(client):
    """TC-FT-16 : après sélection, la page Payment Details affiche le total pour 2."""
    r = client.search_flights(passengers="2", roundtrip=True)
    outbound, retours = client.extract_flights(r.text)
    r2 = client.choose_flights(outbound[0], retours[0], passengers="2")
    assert r2.status_code == 200
    assert "Payment Details" in r2.text
    # (350 + 350) x 2 passagers = 1400
    assert "Total for 2 ticket(s) is = $ 1400" in r2.text
    assert 'name="creditCard"' in r2.text
    assert 'name="pass1"' in r2.text
    assert 'name="pass2"' in r2.text
