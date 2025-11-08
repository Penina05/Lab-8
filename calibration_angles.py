# ==============================================================
# Fichier : calibration_angles.py
# Cours : SED1515 - Conception de logiciels embarques
# Laboratoire 8 : Calibration des servomoteurs (SIMULATION)
# Etudiante : Penina Godeme
# --------------------------------------------------------------
# Objectif :
# Simuler la calibration des servomoteurs du bras robotique a deux articulations.
# Le programme envoie des angles de 0 a 180 et genere des mesures simulees.
# Les erreurs sont enregistrees dans "calibration_donnees_X.txt".
# ==============================================================

import time
import random

# --------------------------------------------------------------
# CONFIGURATION
# --------------------------------------------------------------
SIMULATION = True
FICHIER_SORTIE = "calibration_donnees_X.txt"
ANGLES = list(range(0, 181, 10))  # 0, 10, 20, ..., 180


# --------------------------------------------------------------
# ENVOI D’UN ANGLE (SIMULATION)
# --------------------------------------------------------------
def envoyer_servo(angle, nom_servo):
    """Simule l'envoi d'un angle au servomoteur."""
    print(f" Envoi de {angle} au servo {nom_servo}")
    time.sleep(0.15)


# --------------------------------------------------------------
# MESURE SIMULEE
# --------------------------------------------------------------
def mesurer_angle_reel(angle_desire, nom_servo):
    """Simule la mesure de l'angle reel avec une erreur realiste."""
    if nom_servo == "epaule":
        erreur = 6 - 0.035 * angle_desire + random.uniform(-0.3, 0.3)
    else:
        erreur = 4 - 0.025 * angle_desire + random.uniform(-0.4, 0.4)

    angle_reel = angle_desire + erreur
    print(f"Mesure simulee ({nom_servo}): {angle_reel:.2f} (erreur {erreur:+.2f})")
    return angle_reel


# --------------------------------------------------------------
# CALIBRATION PRINCIPALE
# --------------------------------------------------------------
def calibration():
    print("=== DEBUT DE LA CALIBRATION (MODE SIMULATION) ===")
    print("Angles testes :", ANGLES)
    print("--------------------------------------------------")

    lignes = ["# Angle_desire  Erreur_epaule  Erreur_coude\n"]

    for angle in ANGLES:
        print(f"\n--- Test simule pour {angle} ---")

        # Simulation d'envoi
        envoyer_servo(angle, "epaule")
        envoyer_servo(angle, "coude")

        # Mesures simulees
        angle_reel_epaule = mesurer_angle_reel(angle, "epaule")
        angle_reel_coude = mesurer_angle_reel(angle, "coude")

        # Calcul des erreurs
        erreur_epaule = angle_reel_epaule - angle
        erreur_coude = angle_reel_coude - angle

        # Ligne de resultat
        lignes.append(f"{angle:<7.1f} {erreur_epaule:<15.3f} {erreur_coude:<15.3f}\n")

    # Sauvegarde du fichier
    try:
        with open(FICHIER_SORTIE, "w", encoding="utf-8") as fichier:
            for ligne in lignes:
                fichier.write(ligne)
        print("\nCalibration simulee terminee avec succes.")
        print(f"Les resultats ont ete enregistres dans '{FICHIER_SORTIE}'.")
    except Exception as e:
        print("Erreur lors de l'enregistrement du fichier :", e)

    print("--------------------------------------------------")
    
if __name__ == "__main__":
    calibration()
