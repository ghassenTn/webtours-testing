"""Smoke test navigateur réel (Selenium + Chrome headless).

Web Tours est une application à frames imbriquées :
  index.htm (header + body)
    body = welcome.pl (navbar + info)
      navbar = nav.pl (formulaire de connexion)
      info   = home.html / login.pl?intro=true ...

Ce test vérifie que l'application se rend correctement dans un vrai
navigateur et que la connexion par l'interface fonctionne de bout en bout.
Il est ignoré si Selenium ou Chrome ne sont pas installés (cas Jenkins :
la suite principale pytest/requests couvre les mêmes parcours en HTTP).

Lancer manuellement :
    pip install -r requirements-selenium.txt
    python -m pytest tests/selenium -v
"""
import shutil

import pytest

# "selenium.webdriver" (et non "selenium") : ce dossier tests/selenium/ peut
# masquer le package réel quand Selenium n'est pas installé (cas Jenkins).
selenium = pytest.importorskip("selenium.webdriver",
                               reason="Selenium non installé")
pytestmark = pytest.mark.skipif(
    shutil.which("google-chrome") is None
    and shutil.which("chromium") is None,
    reason="Chrome/Chromium introuvable")

from selenium import webdriver  # noqa: E402
from selenium.webdriver.chrome.options import Options  # noqa: E402
from selenium.webdriver.common.by import By  # noqa: E402
from selenium.webdriver.support.ui import WebDriverWait  # noqa: E402

from conftest import BASE_URL, WebToursClient, unique_username  # noqa: E402


@pytest.fixture(scope="module")
def driver():
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1280,900")
    d = webdriver.Chrome(options=opts)
    d.implicitly_wait(5)
    yield d
    d.quit()


def test_navigation_frames_et_connexion_ui(driver):
    """Smoke UI : frames imbriquées affichées, connexion par le formulaire."""
    # compte créé via HTTP (le parcours UI est testé ensuite dans le navigateur)
    http = WebToursClient()
    user = unique_username("sel")
    http.register(username=user, password="secret123")

    driver.get(BASE_URL + "/WebTours/index.htm")
    assert driver.title == "Web Tours"

    # body -> info : message de bienvenue de home.html
    driver.switch_to.frame("body")
    driver.switch_to.frame("info")
    assert "Welcome to the Web Tours site." in driver.page_source

    # body -> navbar : formulaire Username/Password
    driver.switch_to.default_content()
    driver.switch_to.frame("body")
    driver.switch_to.frame("navbar")
    driver.find_element(By.NAME, "username").send_keys(user)
    driver.find_element(By.NAME, "password").send_keys("secret123")
    driver.find_element(By.NAME, "login").click()

    # après login, body devient un frameset navbar(menu) + info(intro):
    # il faut sonder la frame info (le document parent ne la contient pas).
    def welcome_visible(d):
        try:
            d.switch_to.default_content()
            d.switch_to.frame("body")
            d.switch_to.frame("info")
            src = d.page_source.replace("<b>", "").replace("</b>", "")
            return f"Welcome, {user}" in src
        except Exception:
            return False

    assert WebDriverWait(driver, 15).until(welcome_visible), \
        "page d'accueil membre introuvable après connexion UI"
    driver.switch_to.default_content()
    driver.switch_to.frame("body")
    driver.switch_to.frame("navbar")
    assert "Search Flights Button" in driver.page_source
