# Actionneur hydraulique de train d'atterrissage – Siemens AMESim

![AMESim](https://img.shields.io/badge/Simcenter-AMESim-009999) ![Python](https://img.shields.io/badge/Python-calculs-3776AB?logo=python&logoColor=white) ![IPSA](https://img.shields.io/badge/IPSA-AU421%20Syst%C3%A8mes%20multi--physiques-0b3d91)

Modélisation **multi-physique** (hydraulique + mécanique) du système de manœuvre d'un train d'atterrissage d'avion léger. Le projet couvre le dimensionnement du vérin, la simulation en **boucle ouverte**, puis l'asservissement en position par un **correcteur PID**, testé avec une consigne en échelon et une consigne sinusoïdale.

> Projet académique, cours AU421 *Multi-Physics Dynamic Systems*, IPSA, 4ᵉ année (avril 2026), par Khaled Rahmani.

## Système étudié

La chaîne de transmission de puissance comporte quatre éléments :

<p align="center"><img src="figures/schema_blocs.png" width="90%" alt="Schéma blocs"></p>

| Sous-système | Domaine | Variables effort / flux |
|---|---|---|
| Vérin + servovalve | Hydraulique | P [Pa] / Q [m³/s] |
| Balancier (rocker) | Mécanique (rotation) | Couple / vitesse angulaire |
| Contrefiche (drag strut) | Mécanique (translation) | F [N] / v [m/s] |
| Jambe de train | Mécanique | F [N] / déplacement |

## Dimensionnement du vérin

Cahier des charges : effort de **25 kN**, pression d'alimentation de **206 bar**, vitesse maximale de **800 mm/s**, course de **1 m**, et un vérin différentiel avec D = 3d.

| Grandeur | Formule | Résultat |
|---|---|---|
| Section utile | S = F / Pₛ | 1 214 mm² |
| Alésage | D = √(36 S / 8π) | **41,7 mm** |
| Tige | d = D / 3 | **13,9 mm** |
| Débit | Q = v_max · S | **58,3 L/min** |

Ces valeurs sont recalculées par [`scripts/dimensionnement_verin.py`](scripts/dimensionnement_verin.py).

## Modèles AMESim

<p align="center">
  <img src="figures/modele_boucle_ouverte.png" width="48%" alt="Modèle boucle ouverte">
  <img src="figures/modele_boucle_fermee.png" width="48%" alt="Modèle boucle fermée">
</p>
<p align="center"><em>À gauche : boucle ouverte. À droite : boucle fermée avec capteur de position et PID (Kp = 30, Ki = 1).</em></p>

## Résultats

### Boucle ouverte
Le système est stable mais **lent et imprécis**. Le déplacement plafonne à environ 0,65 m après environ 30 s, sans suivre la consigne. La différence de pression entre les chambres (206 bar d'un côté, environ 0 de l'autre) pilote le mouvement.

<p align="center">
  <img src="figures/bo_deplacement.png" width="48%" alt="Déplacement boucle ouverte">
  <img src="figures/bo_pressions.png" width="48%" alt="Pressions chambres">
</p>

### Boucle fermée PID
- **Échelon :** réponse monotone, sans dépassement ni erreur statique ; consigne atteinte en environ 5 s.
- **Sinusoïde (0,1 Hz) :** bon suivi, avec un léger déphasage et une faible atténuation dus à l'inertie et à la bande passante du correcteur.

<p align="center">
  <img src="figures/bf_echelon.png" width="48%" alt="Réponse à un échelon">
  <img src="figures/bf_sinus.png" width="48%" alt="Réponse sinusoïdale">
</p>

## Compétences mobilisées
- Modélisation multi-domaine (formalisme effort / flux, bond graph)
- Dimensionnement d'un actionneur hydraulique
- Asservissement PID : comparaison entre boucle ouverte et boucle fermée
- Analyse temporelle : temps de réponse, erreur statique, suivi de trajectoire

## Contenu du dépôt
```
├── figures/                          # Schémas et courbes AMESim
├── rapport/                          # Rapport complet (PDF, en anglais)
└── scripts/dimensionnement_verin.py  # Calculs de dimensionnement
```

```bash
python scripts/dimensionnement_verin.py
```

**Outils :** Simcenter AMESim · Python
