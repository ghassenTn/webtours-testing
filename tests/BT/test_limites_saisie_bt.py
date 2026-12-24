"""BT - Valeurs limites : saisie inscription / paiement."""
import pytest

from conftest import unique_username

pytestmark = [pytest.mark.bt, pytest.mark.bug]


@pytest.mark.xfail(reason="Bug WT-62: username de 40 caracteres accepte alors que le "
                           "formulaire de connexion limite a maxlength=14.")
def test_username_tres_long(anon):
    """TC-BT-11 : username de 40 caracteres -> rejete (incoherence avec maxlength=14)."""
    long_user = ("u" + unique_username("x") + "x" * 40)[:40]
    assert len(long_user) == 40
    r = anon.register(username=long_user, password="secret123")
    assert "Your username is invalid" in r.text or \
        "username is taken" in r.text


@pytest.mark.xfail(reason="Bug WT-58: carte de 30 caracteres acceptee alors que le champ "
                           "creditCard a maxlength=20.")
def test_carte_bancaire_trop_longue(client):
    """TC-BT-12 : creditCard de 30 caracteres (> maxlength 20) -> achat refuse."""
    r = client.buy_one_flight(passengers="1", credit_card="1" * 30)
    assert "Reservation Made" not in r.text


@pytest.mark.xfail(reason="Bug WT-62: nom de passager de 600 caracteres accepte et stocke sans limite.")
def test_nom_passager_tres_long(client):
    """TC-BT-13 : pass1 de 600 caracteres -> rejete (actuel : accepte)."""
    long_name = "A" * 600
    r = client.buy_one_flight(passengers="1", passengers_names=[long_name])
    assert "Reservation Made" not in r.text


def test_username_borne_courte_valide(anon):
    """TC-BT-14 : username court (3 caracteres) -> inscription valide."""
    user = unique_username("a")[:3] + "7"
    r = anon.register(username=user, password="secret123")
    assert "for registering" in r.text
