"""Dimensionnement du vérin hydraulique de manœuvre du train d'atterrissage.

Hypothèses (cahier des charges du TP) :
  - effort statique maximal F = 25 kN
  - pression d'alimentation Ps = 206 bar
  - vitesse maximale de tige v = 800 mm/s
  - vérin différentiel avec D_cyl = 3 * d_tige (effort calculé côté tige)

Usage : python scripts/dimensionnement_verin.py
"""
import math

F = 25_000.0        # N
PS = 206e5          # Pa
V_MAX = 0.8         # m/s
RATIO = 3.0         # D_cyl / d_tige

# Section utile côté tige : S = pi/4 * (D² - d²) = pi/4 * D² * (1 - 1/ratio²)
S = F / PS
D = math.sqrt(4 * S / (math.pi * (1 - 1 / RATIO**2)))
d = D / RATIO
Q = V_MAX * S

print(f"Section utile      S = {S * 1e6:8.1f} mm²")
print(f"Diamètre alésage   D = {D * 1e3:8.2f} mm")
print(f"Diamètre de tige   d = {d * 1e3:8.2f} mm")
print(f"Débit nécessaire   Q = {Q * 1e3 * 60:8.1f} L/min")
print(f"Puissance hydr.    P = {PS * Q / 1e3:8.1f} kW")
