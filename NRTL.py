import numpy as np
import matplotlib.pyplot as plt

def nrtl_binary(x1, T, a12, a21, alpha):
    """
    Calcul des coefficients d'activité avec NRTL binaire
    """
    # x1 est la fraction molaire du constituant 1
    x2 = 1 - x1

    # Calcul des tau
    tau12 = a12 / T
    tau21 = a21 / T

    # Calcul des G
    G12 = np.exp(-alpha * tau12)
    G21 = np.exp(-alpha * tau21)

    # Coefficients d'activité (Équations NRTL)
    term1_gamma1 = tau21 * (G21 / (x1 + x2 * G21))**2
    term2_gamma1 = tau12 * G12 / (x2 + x1 * G12)**2
    ln_gamma1 = x2**2 * (term1_gamma1 + term2_gamma1)

    term1_gamma2 = tau12 * (G12 / (x2 + x1 * G12))**2
    term2_gamma2 = tau21 * G21 / (x1 + x2 * G21)**2
    ln_gamma2 = x1**2 * (term1_gamma2 + term2_gamma2)

    gamma1 = np.exp(ln_gamma1)
    gamma2 = np.exp(ln_gamma2)

    return (gamma1, gamma2)

# --- Paramètres pour éthanol(1)-eau(2) ---
T = 298.15 # K (25°C)
a12 = -0.8009 # Attention : vérifiez si vos paramètres sont en K ou J/mol
a21 = 1239.5
alpha = 0.3

# Calcul sur une plage de compositions
x1_range = np.linspace(0.001, 0.999, 100)
gamma1_vals, gamma2_vals = nrtl_binary(x1_range, T, a12, a21, alpha)

# --- Affichage des résultats ---
print("Résultats NRTL pour Éthanol(1)-Eau(2) à T = 25°C")
print("="*60)
print(f"{'x_ethanol':<12} {'gamma_ethanol':<15} {'gamma_eau':<15}")
print("-"*60)

for i in [0, 24, 49, 74, 99]:
    print(f"{x1_range[i]:<12.3f} {gamma1_vals[i]:<15.4f} {gamma2_vals[i]:<15.4f}")

# Coefficients à dilution infinie
gamma1_inf = nrtl_binary(0.0001, T, a12, a21, alpha)[0]
gamma2_inf = nrtl_binary(0.9999, T, a12, a21, alpha)[1]

print("\nCoefficients à dilution infinie:")
print(f"gamma_1^inf (éthanol dans eau) = {gamma1_inf:.4f}")
print(f"gamma_2^inf (eau dans éthanol) = {gamma2_inf:.4f}")

# --- Graphique ---
plt.figure(figsize=(10, 6))
plt.plot(x1_range, gamma1_vals, 'b-', linewidth=2, label='Éthanol (1)')
plt.plot(x1_range, gamma2_vals, 'r-', linewidth=2, label='Eau (2)')
plt.axhline(y=1, color='k', linestyle='--', alpha=0.3)

plt.xlabel('Fraction molaire éthanol (x1)', fontsize=12)
plt.ylabel('Coefficient d\'activité (gamma)', fontsize=12)
plt.title('Coefficients d\'activité - Système Éthanol-Eau (NRTL, 25°C)', fontsize=13, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.xlim(0, 1)
plt.ylim(0, max(max(gamma1_vals), max(gamma2_vals)) * 1.1)

plt.tight_layout()
plt.show()