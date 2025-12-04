from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

BASE_URL = "https://rahulshettyacademy.com/AutomationPractice/"
BROKEN_LINK_TEXT = "Broken Link"  # Lien volontairement cassé
WAIT_TIME = 10

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, WAIT_TIME)

def test_iframe_interaction():
    print("\n--- TC-IF-01 : Test iFrame ---")
    driver.get(BASE_URL)
    try:
        iframe = wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "courses-iframe")))
        # On cherche un élément visible dans l'iFrame
        element = wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        print("SUCCÈS : Interaction dans l'iFrame réussie.")
    except TimeoutException:
        print("ÉCHEC : Impossible d'interagir dans l'iFrame.")
    finally:
        driver.switch_to.default_content()

def test_broken_link():
    print("\n--- TC-NL-01 : Test Broken Link ---")
    driver.get(BASE_URL)
    try:
        broken_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, BROKEN_LINK_TEXT)))
        broken_link.click()
        time.sleep(2)
        if "404" in driver.page_source or "Not Found" in driver.title:
            print("SUCCÈS : Le lien cassé retourne bien une erreur.")
        else:
            print("ÉCHEC : Le lien cassé ne retourne pas d'erreur comme prévu.")
    except TimeoutException:
        print("ÉCHEC : Le lien cassé n'a pas été trouvé.")

def test_return_to_parent():
    print("\n--- TC-NL-02 : Retour au Parent ---")
    driver.get(BASE_URL)
    try:
        wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "courses-iframe")))
        driver.switch_to.default_content()
        print("SUCCÈS : Retour au contenu parent.")
    except TimeoutException:
        print("ÉCHEC : Impossible de revenir au contenu parent.")

if __name__ == "__main__":
    test_iframe_interaction()
    test_broken_link()
    test_return_to_parent()
    print("\nFIN DES TESTS.")
    driver.quit()
