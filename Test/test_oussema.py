from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import time

# --- URL du site testé ---
TEST_URL = "https://rahulshettyacademy.com/AutomationPractice/" 

# --- Fonctions de Test ---

def test_dropdown_list(driver):
    """
    Vérifie TC-DD-02 : Sélection d'une option du Dropdown Statique.
    """
    print("--- Démarrage Test Dropdown (TC-DD-02) ---")
    expected_option = "Option3"
    
    try:
        # Localisation de l'élément Dropdown par son ID
        dropdown_element = driver.find_element(By.ID, "dropdown-class-example")
        select = Select(dropdown_element) # Initialisation de la classe Select
        
        # Sélection de l'option
        select.select_by_visible_text(expected_option)
        
        # Vérification
        selected_text = select.first_selected_option.text
        assert selected_text == expected_option, f"FAIL: TC-DD-02 - Attendu '{expected_option}', observé '{selected_text}'."
        print(f"TC-DD-02 PASS: Sélection Dropdown ('{selected_text}') fonctionnelle.")

    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Dropdown non trouvé.")


def test_auto_suggest(driver):
    """
    Vérifie TC-AS-01, TC-AS-02 et TC-AS-03 (Recherche invalide/BUG).
    """
    print("\n--- Démarrage Tests Auto-Suggest ---")
    wait = WebDriverWait(driver, 5) 
    search_field = driver.find_element(By.ID, "autocomplete")
    
    try:
        # TC-AS-01 : Saisie valide (Déclenchement des suggestions)
        print("TC-AS-01: Saisie valide 'Ind'...")
        search_field.clear()
        search_field.send_keys("Ind")
        
        # Attente que la suggestion "India" apparaisse (XPath plus précis)
        suggestion_xpath = "//div[@class='ui-menu-item-wrapper'][text()='India']"
        suggestion = wait.until(EC.visibility_of_element_located((By.XPATH, suggestion_xpath)))
        assert suggestion.is_displayed(), "FAIL: TC-AS-01 - La suggestion n'a pas été déclenchée."
        print("TC-AS-01 PASS: Saisie et suggestion déclenchées.")

        # TC-AS-02 : Sélection d'une suggestion
        print("TC-AS-02: Sélection de la suggestion...")
        suggestion.click() 
        
        # Vérifie que le champ est bien rempli par la suggestion
        assert search_field.get_attribute("value") == "India", "FAIL: TC-AS-02 - Le champ n'a pas été rempli par la sélection."
        print("TC-AS-02 PASS: Sélection remplit le champ.")

        # TC-AS-03 : Recherche invalide (Reproduction du BUG)
        print("TC-AS-03: Recherche invalide 'xyz' (Test du BUG)...")
        search_field.clear()
        search_field.send_keys("xyz")
        # Ne pas utiliser time.sleep, le code robuste utilise des attentes !
        
        # Logique de détection du BUG: Le résultat attendu est un message d'erreur.
        # L'absence du message est le FAIL.

        # On attend l'absence de la liste de suggestion (si elle disparaît)
        try:
            # Tente de trouver la suggestion "India" (qui ne devrait plus être là)
            wait.until(EC.invisibility_of_element_located((By.XPATH, suggestion_xpath)))
            
            # Si le code arrive ici, la liste a disparu. Le BUG est l'absence de feedback.
            # On considère le test FAIL car l'attente implicite d'un message d'erreur n'a pas été remplie.
            print("TC-AS-03 FAIL: BUG trouvé - L'interface n'affiche pas de message d'avertissement.")
            
        except TimeoutException:
            # Si le timeout est atteint, c'est que l'ancienne suggestion n'a pas disparu, ce qui est aussi un problème.
            print("TC-AS-03 FAIL: Timeout - Les suggestions précédentes n'ont pas disparu (BUG).")


    except AssertionError as e:
        print(f"Erreur d'Assertion: {e}")
    except NoSuchElementException:
        print("Erreur: Élément Auto-Suggest non trouvé.")
    except Exception as e:
         print(f"Erreur inattendue dans Auto-Suggest: {e}")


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
        test_dropdown_list(driver)
        test_auto_suggest(driver)

    except Exception as e:
        print(f"\n--- ERREUR CRITIQUE DANS L'INITIALISATION ---")
        print(f"Le code n'a pas pu démarrer : {e}")

    finally:
        if driver:
            print("\nFermeture du navigateur...")
            time.sleep(3)
            driver.quit()