import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="GNR Simulator", layout="centered")

st.title("GTRONICS Project: Graphene Nanoribbon Simulator")
st.markdown("**Modeling quantum confinement and bandgap opening in Graphene Nanoribbons (GNRs)**")
st.write("Analytical calculation tool to evaluate energy band structures based on geometric parameters.")
st.markdown("---")

st.sidebar.header("Input Parameters")
W = st.sidebar.slider("Nanoribbon width (W) in nm:", 0.5, 5.0, 2.0, 0.1)

# Analytical model for 1D quantum confinement (alpha = 0.8 eV*nm)
Eg = 0.8 / W

st.markdown("### Calculation Results")
col1, col2 = st.columns(2)
col1.metric("Channel Width (W)", f"{W} nm")
col2.metric("Calculated Bandgap (Eg)", f"{Eg:.3f} eV")

st.markdown("### Energy Dispersion Diagram (E-k)")

k = np.linspace(-1.5, 1.5, 300)

# Parabolic approximation for the conduction and valence bands
E_conduction = (Eg / 2) + (k**2 * 0.5)
E_valence = -(Eg / 2) - (k**2 * 0.5)

fig, ax = plt.subplots(figsize=(7, 4.5))

ax.plot(k, E_conduction, color="#1f77b4", linewidth=2, label="Conduction Band (CB)")
ax.plot(k, E_valence, color="#d62728", linewidth=2, label="Valence Band (VB)")
ax.fill_between(k, E_conduction, E_valence, color="gray", alpha=0.1, label="Bandgap")

ax.set_xlabel("Wave Vector (k)")
ax.set_ylabel("Energy (E) [eV]")
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-2.5, 2.5)
ax.axhline(0, color="black", linestyle="--", alpha=0.3)
ax.grid(True, linestyle=":", alpha=0.5)
ax.legend(loc="lower right", fontsize=9)

st.pyplot(fig)

st.markdown("---")
st.caption("GTRONICS proposal - IMB-CNM")