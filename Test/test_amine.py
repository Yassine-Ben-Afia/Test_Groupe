from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException, NoAlertPresentException
from webdriver_manager.chrome import ChromeDriverManager
import time

# --- URL du site testé (À adapter si nécessaire) ---
TEST_URL = "https://rahulshettyacademy.com/AutomationPractice/" 

# --- Fonctions de Test ---

def test_alerts_popups(driver):
    """
    Vérifie TC-AP-01 (Alert simple) et TC-AP-02 (Confirmation).
    """
    print("--- Démarrage Tests Alerts & Popups ---")
    
    # TC-AP-01 : Alert simple
    try:
        input_field = driver.find_element(By.ID, "name")
        input_field.send_keys("Amine") # 1. Entrer "Amine"
        
        alert_btn = driver.find_element(By.ID, "alertbtn")
        alert_btn.click() # 2. Cliquer sur le bouton "Alert"
        
        # Basculer vers l'alerte
        alert = driver.switch_to.alert
        
        # Vérification Attendu : Le pop-up Alert s'affiche avec le nom.
        assert "Amine" in alert.text, "FAIL: TC-AP-01 - Le nom n'est pas affiché dans l'alerte."
        alert.accept() # Accepter l'alerte
        print("TC-AP-01 PASS: Alert simple fonctionnel.")
        
    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Alert non trouvé.")
    except NoAlertPresentException:
        print("Erreur: Alert non trouvé après le clic.")
        
    # TC-AP-02 : Confirmation
    try:
        confirm_btn = driver.find_element(By.ID, "confirmbtn")
        confirm_btn.click() # 1. Cliquer sur "Confirm"
        
        # Basculer vers la boîte de dialogue
        confirm = driver.switch_to.alert
        
        # 2. Cliquer "Cancel"
        confirm.dismiss() 
        
        # Vérification Attendu : La boîte se ferme sans action.
        print("TC-AP-02 PASS: Confirmation annulée et boîte fermée.")

    except NoAlertPresentException:
        print("Erreur: Confirmation Box non trouvée après le clic.")
    except NoSuchElementException:
        print("Erreur: Élément Confirm Button non trouvé.")


def test_switch_window(driver):
    """
    Vérifie TC-SW-01 (Nouvelle fenêtre) et TC-SW-02 (Bascule).
    """
    print("\n--- Démarrage Tests Switch Window ---")
    
    # Stocker le handle de la fenêtre principale avant l'ouverture
    original_window_handle = driver.current_window_handle
    
    # TC-SW-01 : Nouvelle fenêtre
    try:
        open_window_btn = driver.find_element(By.ID, "openwindow")
        open_window_btn.click() # 1. Cliquer sur le bouton "Open Window"
        
        # Vérification Attendu : Une nouvelle fenêtre/onglet s'ouvre.
        assert len(driver.window_handles) > 1, "FAIL: TC-SW-01 - Nouvelle fenêtre non détectée."
        print("TC-SW-01 PASS: Nouvelle fenêtre détectée.")
        
        # TC-SW-02 : Bascule
        new_window_handle = None
        for handle in driver.window_handles:
            if handle != original_window_handle:
                new_window_handle = handle
                break

        # Basculer vers la nouvelle fenêtre
        driver.switch_to.window(new_window_handle)
        
        # Vérification Attendu : Le focus est sur le nouveau contenu (on vérifie le titre)
        assert "QAClick" in driver.title, f"FAIL: TC-SW-02 - Bascule échouée (Titre: {driver.title})."
        print("TC-SW-02 PASS: Bascule vers le nouveau handle réussie.")

    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Open Window non trouvé.")
        
    finally:
        # Revenir à la fenêtre principale et la fermer
        if original_window_handle:
            driver.switch_to.window(original_window_handle)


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
        test_alerts_popups(driver)
        test_switch_window(driver)

    except Exception as e:
        # CORRECTION S3457 : Le 'f' a été retiré de cette chaîne statique.
        print("\n--- ERREUR CRITIQUE DANS L'INITIALISATION ---") 
        print(f"Le code n'a pas pu démarrer : {e}") # Cette ligne utilise correctement le f-string

    finally:
        if driver:
            print("\nFermeture du navigateur...")
            time.sleep(3)
            driver.quit()