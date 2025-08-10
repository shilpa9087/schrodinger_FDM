import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("1D Schrödinger Equation Visualizer")
st.write("Explore synthetic quantum wavefunctions generated using Finite Difference Method")

# Available potentials
potential_options = {
    "Infinite Square Well": "infinite_well_schrodinger_data.csv",
    "Finite Square Well": "finite_well_schrodinger_data.csv",
    "Harmonic Oscillator": "harmonic_oscillator_schrodinger_data.csv"
}

# Select potential
selected_potential = st.selectbox("Select Potential", list(potential_options.keys()))
csv_file = potential_options[selected_potential]

# Load data
data = pd.read_csv(csv_file)
x = data["X"]
V = data["V"]

# Determine number of states available
n_states = len([col for col in data.columns if "psi_" in col])

# Select quantum level
selected_n = st.slider("Select Quantum Number n", 0, n_states - 1, 0)

# Plot wavefunction and potential
psi_col = f"psi_{selected_n}"
E_col = f"E_{selected_n}"
psi = data[psi_col]
E = data[E_col][0]

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(x, V, 'k--', label='Potential V(x)', alpha=0.5)
ax.plot(x, psi + E, label=f'ψ_{selected_n}(x) + E')
ax.set_xlabel("x")
ax.set_ylabel("ψ(x) + E")
ax.set_title(f"{selected_potential} - Quantum State n={selected_n}")
ax.legend()
ax.grid()

st.pyplot(fig)
