"""Client HTTP pour Web Tours + fixtures partagées.

Web Tours est une application historique à frames (1999) : chaque "page"
est en fait un frameset qui charge 2 frames (navigation + contenu).
Les tests reproduisent donc le enchaînement exact du navigateur :

  welcome.pl  -> cookie MSO (SID)
  nav.pl      -> formulaire de connexion avec le champ caché userSession
  login.pl    -> connexion / inscription (cookie MTUserInfo)
  welcome.pl?page=search -> reservations.pl (formulaire de recherche)
  reservations.pl -> choix des vols -> paiement -> facture
  itinerary.pl -> résumé des réservations

Organisation des tests (dossiers) :
  FT/  Functional Testing
  ET/  Error Testing
  BT/  Boundary Testing
  PT/  Permission Testing
"""
import os
import re
import uuid
from datetime import date, timedelta

import pytest
import requests

BASE_URL = os.environ.get("WT_BASE_URL", "http://127.0.0.1:1080").rstrip("/")

USER_RE = re.compile(r'name="userSession"\s+value="([^"]+)"')
FLIGHT_RE = re.compile(r'name="(outboundFlight|returnFlight)"\s+value="([^"]+)"')


def future_dates(depart_in_days=30, retour_in_days=37):
    today = date.today()
    dep = today + timedelta(days=depart_in_days)
    ret = today + timedelta(days=retour_in_days)
    fmt = "%m/%d/%Y"
    return dep.strftime(fmt), ret.strftime(fmt)


def unique_username(prefix="u"):
    return prefix + uuid.uuid4().hex[:10]


class WebToursClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "WebTours-Tests (pytest)"
        self.username = None
        self.password = None

    # -- navigation générale -------------------------------------------------
    def get(self, path, **kw):
        kw.setdefault("timeout", 15)
        return self.session.get(BASE_URL + path, **kw)

    def post(self, path, data=None, **kw):
        kw.setdefault("timeout", 15)
        return self.session.post(BASE_URL + path, data=data or {}, **kw)

    def welcome(self):
        """Charge welcome.pl : crée le cookie MSO (SID)."""
        return self.get("/cgi-bin/welcome.pl", params={"signOff": "true"})

    def signoff(self):
        return self.welcome()

    def user_session(self):
        """Récupère le jeton userSession caché dans le formulaire nav.pl."""
        r = self.get("/cgi-bin/nav.pl", params={"in": "home"})
        m = USER_RE.search(r.text)
        assert m, "champ userSession introuvable dans nav.pl"
        return m.group(1)

    # -- authentification ----------------------------------------------------
    def register(self, username=None, password="secret123", confirm=None,
                 first_name="Ghassen", last_name="Saidi",
                 address1="Rue de Tunis", address2="Tunis 1000"):
        self.username = username or unique_username()
        self.password = password
        self.welcome()
        return self.post("/cgi-bin/login.pl", data={
            "register.x": "30", "register.y": "10",
            "username": self.username,
            "password": password,
            "passwordConfirm": password if confirm is None else confirm,
            "firstName": first_name, "lastName": last_name,
            "address1": address1, "address2": address2,
        })

    def login(self, username, password, user_session=None):
        self.welcome()
        us = self.user_session() if user_session is None else user_session
        data = {"login.x": "35", "login.y": "12",
                "username": username, "password": password}
        if us is not None:
            data["userSession"] = us
        return self.post("/cgi-bin/login.pl", data=data)

    # -- recherche de vols ---------------------------------------------------
    def search_form(self):
        return self.get("/cgi-bin/reservations.pl", params={"page": "welcome"})

    def search_flights(self, depart="Denver", arrive="Paris",
                       depart_date=None, return_date=None, passengers="1",
                       roundtrip=True, seat_type="Coach", seat_pref="Window"):
        dep, ret = future_dates()
        data = {
            "depart": depart, "arrive": arrive,
            "departDate": depart_date or dep,
            "returnDate": return_date or ret,
            "numPassengers": passengers,
            "seatPref": seat_pref, "seatType": seat_type,
            "advanceDiscount": "0",
            "findFlights.x": "48", "findFlights.y": "15",
        }
        if roundtrip:
            data["roundtrip"] = "on"
        return self.post("/cgi-bin/reservations.pl", data=data)

    @staticmethod
    def extract_flights(html):
        out, ret = [], []
        for kind, val in FLIGHT_RE.findall(html):
            (out if kind == "outboundFlight" else ret).append(val)
        return out, ret

    def choose_flights(self, outbound, retour, passengers="1",
                       seat_type="Coach", seat_pref="Window"):
        return self.post("/cgi-bin/reservations.pl", data={
            "reserveFlights.x": "40", "reserveFlights.y": "11",
            "outboundFlight": outbound, "returnFlight": retour,
            "numPassengers": passengers, "seatType": seat_type,
            "seatPref": seat_pref, "advanceDiscount": "0",
        })

    def buy(self, outbound, retour, passengers="1", seat_type="Coach",
            seat_pref="Window", first_name="Ghassen", last_name="Saidi",
            address1="Rue de Tunis", address2="Tunis 1000",
            credit_card="1234567812345678", exp_date="12/30",
            passengers_names=None):
        names = passengers_names or ["Passager Un"]
        data = {
            "buyFlights.x": "52", "buyFlights.y": "14",
            "outboundFlight": outbound, "returnFlight": retour,
            "numPassengers": passengers, "seatType": seat_type,
            "seatPref": seat_pref, "advanceDiscount": "0",
            "firstName": first_name, "lastName": last_name,
            "address1": address1, "address2": address2,
            "creditCard": credit_card, "expDate": exp_date,
            "JSFormSubmit": "off",
        }
        for i, name in enumerate(names, start=1):
            data[f"pass{i}"] = name
        return self.post("/cgi-bin/reservations.pl", data=data)

    def buy_one_flight(self, passengers="1", **kw):
        """Recherche + achat direct du 1er vol aller (et retour si proposé).

        Les kwargs de recherche (depart, arrive, dates, roundtrip, seat_type,
        seat_pref) sont consommés ici ; les autres vont à l'achat.
        """
        search_kw = {}
        for key in ("depart", "arrive", "depart_date", "return_date",
                    "seat_type", "seat_pref"):
            if key in kw:
                search_kw[key] = kw.pop(key)
        r = self.search_flights(passengers=passengers,
                                roundtrip=kw.pop("roundtrip", True),
                                **search_kw)
        for key in ("seat_type", "seat_pref"):
            if key in search_kw:
                kw.setdefault(key, search_kw[key])
        outbound, retours = self.extract_flights(r.text)
        assert outbound, "aucun vol aller proposé"
        retour = retours[0] if retours else ""
        names = kw.pop("passengers_names", None)
        if names is None:
            try:
                n = int(passengers)
            except ValueError:
                n = 1
            names = [f"Passager {i}" for i in range(1, max(n, 1) + 1)]
        return self.buy(outbound[0], retour, passengers=passengers,
                        passengers_names=names, **kw)

    # -- itinéraire ----------------------------------------------------------
    def itinerary(self):
        return self.get("/cgi-bin/itinerary.pl")

    def remove_first_flight(self, html):
        m = re.search(r'name="flightID"\s+value="([^"]+)"', html)
        data = {"removeFlights.x": "10", "1": "on"}
        if m:
            data["flightID"] = m.group(1)
        return self.post("/cgi-bin/itinerary.pl", data=data)


@pytest.fixture()
def anon():
    c = WebToursClient()
    c.welcome()
    return c


@pytest.fixture()
def client():
    """Utilisateur fraîchement inscrit (compte unique par test)."""
    c = WebToursClient()
    r = c.register()
    assert r.status_code == 200
    assert "Welcome to Web Tours" in r.text
    return c
