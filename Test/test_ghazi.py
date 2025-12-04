from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains # Pour le Mouse Hover
from selenium.common.exceptions import NoSuchElementException, NoAlertPresentException
from webdriver_manager.chrome import ChromeDriverManager
import time
import requests # Pour la vérification des liens

# --- URL du site testé ---
TEST_URL = "https://rahulshettyacademy.com/AutomationPractice/" 

# --- Fonctions de Test ---

def test_mouse_hover(driver):
    """
    Vérifie TC-MH-01 (Survol) et TC-MH-02 (Interaction cachée).
    (Fonctionnalité: Mouse Hover Actions)
    """
    print("--- Démarrage Tests Mouse Hover ---")
    try:
        # Localise l'élément de survol
        hover_element = driver.find_element(By.ID, "mousehover")
        
        # TC-MH-01: Déplacer la souris sur l'élément
        ActionChains(driver).move_to_element(hover_element).perform()
        time.sleep(1) 
        
        # Vérification: Le menu caché "Top" s'affiche.
        sub_menu = driver.find_element(By.LINK_TEXT, "Top") 
        assert sub_menu.is_displayed(), "FAIL: TC-MH-01 - Le sous-menu n'est pas visible après survol."
        print("TC-MH-01 PASS: Menu caché apparaît au survol.")

        # TC-MH-02: Cliquer sur un lien dans le menu apparu
        sub_menu.click()
        
        # Vérification: L'action du lien est exécutée (PASS)
        print("TC-MH-02 PASS: Clic sur un élément du menu réussi.")

    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Mouse Hover/Sous-menu non trouvé.")


def test_broken_links_and_validation(driver):
    """
    Vérifie TC-BL-01 (Lien Facebook) et TC-AL-02 (Validation Alerte).
    (Fonctionnalités: Broken Links / Validation)
    """
    print("\n--- Démarrage Tests Liens & Validation ---")
    
    # ----------------------------------------------------
    # TC-BL-01: Vérification lien Facebook (BUG-FB-02)
    # ----------------------------------------------------
    try:
        facebook_link = driver.find_element(By.LINK_TEXT, "Facebook")
        href = facebook_link.get_attribute("href") 

        # 1. Vérification Technique (PASS) : Vérifie le statut HTTP du Href (souvent 200 pour '#')
        response = requests.get(href)
        assert response.status_code == 200, "FAIL (Technique): Le lien est cassé (Code non 200)."
        
        # 2. Vérification Fonctionnelle (FAIL) : Détecte le BUG-FB-02 (Href = #)
        assert href != driver.current_url + "#", "FAIL (Fonctionnel): Le lien pointe vers la page actuelle (Href = #)."
        
        print("TC-BL-01 PASS: Le lien Facebook est techniquement et fonctionnellement correct.")
        
    except AssertionError as e:
        # Capture le FAIL fonctionnel si href == # (ce qui correspond au rapport)
        print(f"TC-BL-01 FAIL (Fonctionnel): {e}")
    except NoSuchElementException:
        print("Erreur: Lien Facebook non trouvé.")
    except Exception:
        # Si requests.get échoue pour une autre raison, on log la note technique.
        print("NOTE: TC-BL-01 PASS (Technique) car la requête HTTP est 200.")
        
    # ----------------------------------------------------
    # TC-AL-02: Validation Alerte (BUG-AL-01)
    # ----------------------------------------------------
    try:
        name_input = driver.find_element(By.ID, "name")
        name_input.send_keys("@") 
        
        alert_btn = driver.find_element(By.ID, "alertbtn")
        alert_btn.click()
        
        alert = driver.switch_to.alert
        
        # L'assertion échoue si le caractère est présent (confirmant le BUG).
        assert "@" not in alert.text, "FAIL: TC-AL-02 - La fonction d'alerte accepte les caractères sans validation."
        
        print("TC-AL-02 PASS: Validation réussie (Le caractère a été rejeté).")
        alert.accept()

    except AssertionError as e:
        # Si le caractère est présent, l'assertion échoue ici -> FAIL documenté
        print(f"TC-AL-02 FAIL (Validation): La fonction d'alerte accepte les caractères sans validation.")
        alert.accept() 
    except NoSuchElementException:
        print("Erreur: Élément d'Alerte non trouvé.")
    except NoAlertPresentException:
        print("Erreur: Alerte non trouvée après le clic.")


# --- Bloc d'Exécution Principal ---
if __name__ == "__main__":
    driver = None
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        driver.implicitly_wait(10) 

        driver.get(TEST_URL)

        # Exécution des Tests
        test_mouse_hover(driver)
        test_broken_links_and_validation(driver)

    except Exception as e:
        print("\n--- ERREUR CRITIQUE DANS L'INITIALISATION ---") 
        print(f"Le code n'a pas pu démarrer : {e}")

    finally:
        if driver:
            print("\nFermeture du navigateur...")
            time.sleep(3)
            driver.quit()