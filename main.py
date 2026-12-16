from src.constants import q, k_B, k_B_eV, epsilon_0_SI, epsilon_0, h, hbar, m_0, T_ref, CM_TO_M, M_TO_CM, EV_TO_J, J_TO_EV

# calculate thermal voltage
V_T = k_B * T_ref / q  # thermal voltage, V

print("Physical Constants Verification")
print("--------------------------------")
print(f"Temperature: {T_ref:.1f} K")
print(f"Thermal voltage: {V_T:.6f} V")
print(f"Thermal voltage: {V_T * 1000:.4f} mV")
print(f"Boltzmann constant: {k_B_eV:.10e} eV/K")