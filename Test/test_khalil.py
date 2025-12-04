from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import time

# --- URL du site testé (À adapter si nécessaire) ---
TEST_URL = "https://rahulshettyacademy.com/AutomationPractice/" 

# --- Fonctions de Test ---

def test_checkboxes(driver):
    """
    Vérifie TC-CB-01 (Multi-choix) et TC-CB-02 (Désélection).
    """
    print("--- Démarrage Tests Checkboxes ---")
    try:
        # Localisation des Checkboxes
        opt1 = driver.find_element(By.ID, "checkBoxOption1")
        opt2 = driver.find_element(By.XPATH, "//input[@id='checkBoxOption2']") 
        opt3 = driver.find_element(By.XPATH, "//input[@id='checkBoxOption3']") 

        # TC-CB-01 : Multi-choix (Cocher Opt1, Opt2)
        if not opt1.is_selected(): opt1.click()
        if not opt2.is_selected(): opt2.click()
        
        # Vérification Attendu : Les deux cases sont cochées simultanément.
        assert opt1.is_selected() and opt2.is_selected(), "FAIL: TC-CB-01 - Les deux options ne sont pas cochées."
        print("TC-CB-01 PASS: Multi-choix simultané fonctionnel.")

        # TC-CB-02 : Désélection (Décocher Opt3)
        if not opt3.is_selected(): opt3.click()
        opt3.click()
        
        # Vérification Attendu : Opt3 est décochée.
        assert not opt3.is_selected(), "FAIL: TC-CB-02 - L'option 3 n'est pas décochée."
        print("TC-CB-02 PASS: Désélection fonctionnelle.")

    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Checkbox non trouvé (vérifiez les XPATH/IDs).")


def test_element_visibility(driver):
    """
    Vérifie TC-EV-01 (Afficher) et TC-EV-02 (Masquer) l'élément.
    """
    print("\n--- Démarrage Tests Visibilité ---")
    try:
        # Localisation des éléments Show/Hide
        show_hide_input = driver.find_element(By.ID, "displayed-text")
        hide_button = driver.find_element(By.ID, "hide-textbox")
        show_button = driver.find_element(By.ID, "show-textbox")
        
        # TC-EV-02 : Masquer l'élément
        hide_button.click()
        assert not show_hide_input.is_displayed(), "FAIL: TC-EV-02 - L'élément n'a pas disparu après avoir cliqué sur 'Hide'."
        print("TC-EV-02 PASS: Masquage fonctionnel.")

        # TC-EV-01 : Afficher l'élément
        show_button.click()
        assert show_hide_input.is_displayed(), "FAIL: TC-EV-01 - L'élément n'est pas apparu après avoir cliqué sur 'Show'."
        print("TC-EV-01 PASS: Affichage fonctionnel.")

    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Show/Hide non trouvé.")


# --- Bloc d'Exécution Principal (Critique pour le lancement) ---
if __name__ == "__main__":
    driver = None
    try:
        # 1. Configuration et Lancement du WebDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        driver.implicitly_wait(10) 

        # 2. Navigation
        driver.get(TEST_URL)

        # 3. Exécution des Tests
        test_checkboxes(driver)
        test_element_visibility(driver)

    except Exception as e:
        # LIGNE CORRIGÉE : Le 'f' a été retiré pour corriger S3457
        print("\n--- ERREUR CRITIQUE DANS L'INITIALISATION OU L'EXÉCUTION ---") 
        print(f"Le code n'a pas pu démarrer ou s'est terminé de manière inattendue : {e}")

    finally:
        # 4. Fermeture du Navigateur
        if driver:
            print("\nFermeture du navigateur dans 3 secondes...")
            time.sleep(3)
            driver.quit()