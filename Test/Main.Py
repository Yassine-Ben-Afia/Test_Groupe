import time
import subprocess
import os
from datetime import datetime

# --- Constante pour la Qualité de Code (Remplace la chaîne répétée) ---
BORDER_LINE = "=" * 37

# Liste des fichiers de test à exécuter
TEST_FILES = [
    "test_yassine.py",
    "test_khalil.py",
    "test_oussema.py",
    "test_amine.py",
    "test_ghazi.py",
    "test_aziz.py",
]

def run_test_file(filename):
    """
    Exécute un fichier Python en tant que processus séparé.
    Retourne (code_statut, message_rapport).
    """
    python_executable = "python" # Utilisez 'python3' si nécessaire
    
    print(f"\n--- Démarrage de l'exécution pour {filename} ---")
    
    try:
        # Exécute le script et attend qu'il se termine
        # check=True: lève CalledProcessError si le script retourne != 0
        _ = subprocess.run( # Utilisation de l'underscore pour la variable inutilisée
            [python_executable, filename],
            check=True,
            timeout=180, 
            capture_output=True,
            text=True
        )
        
        # Si le code arrive ici, l'exécution a réussi (code de retour 0)
        return "SUCCES", "[OK] SUCCES (Le script s'est terminé sans crash)"
        
    except subprocess.CalledProcessError as e :
        # Échec suite à une assertion ou une erreur non gérée dans le fichier test
        return "ECHEC", f"[X] ECHEC (Erreur détectée ou assertion failed)"
        
    except subprocess.TimeoutExpired:
        # Le script a dépassé le temps imparti
        return "ECHEC", "[X] ECHEC (Délai d'exécution dépassé)"
        
    except FileNotFoundError:
        # Python ou le fichier de test n'a pas été trouvé
        return "ERREUR FATALE", f"[X] ERREUR FATALE (Fichier '{filename}' non trouvé)"


def generate_report():
    """Lance la campagne de tests et affiche le rapport final."""
    
    # La liste n'est pas utilisée après l'exécution, on utilise le tableau pour le rapport direct
    _ = [] 
    start_time = datetime.now()
    
    print(f"\n{BORDER_LINE} RAPPORT D'EXECUTION DU GROUPE {BORDER_LINE}")
    print(f"Date : {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(BORDER_LINE * 2) # Utilisation de la constante
    
    for filename in TEST_FILES:
        # Remplacement de 'statut' par '_' pour éviter l'avertissement de variable non utilisée
        _, message = run_test_file(filename) 
        
        # Affichage de la ligne de rapport dans le format demandé
        report_line = f"--- Execution de {filename} ---\nStatut : {message}\n"
        print(report_line)
        # Note: on n'utilise plus execution_results, on écrit directement dans la console
        
        time.sleep(1) # Pause d'une seconde pour voir la fenêtre du navigateur se fermer

    end_time = datetime.now()
    duration = end_time - start_time
    
    print(BORDER_LINE * 2) # Utilisation de la constante
    print("FIN DE LA CAMPAGNE DE TEST")
    print(f"Durée totale : {duration.total_seconds():.2f} secondes")
    print(BORDER_LINE * 2) # Utilisation de la constante

if __name__ == "__main__":
    generate_report()