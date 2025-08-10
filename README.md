# Synthetic Data Generation for 1D Quantum Potentials using FDM

This project numerically solves the 1D time-independent Schrödinger equation using the **Finite Difference Method (FDM)** to generate accurate synthetic datasets for standard quantum potentials.

## Objective

To generate high-quality wavefunction and energy data for:
- Infinite Square Well
- Finite Square Well
- Quantum Harmonic Oscillator

These datasets can be used to train or evaluate machine learning models such as:
- Physics-Informed Neural Networks (PINNs)
- Variational Autoencoders (VAEs)
- Surrogate models

---

## Theoretical Background

The Schrödinger equation:

$\frac{\hbar^2}{2m} \frac{d^2\psi(x)}{dx^2} + V(x)\psi(x) = E\psi(x)$

Discretized using central differences and transformed into a matrix eigenvalue problem:

$H \psi = E \psi$

---

## Potentials Implemented

### 1. Infinite Square Well
- $V(x) = 0$ inside the well; infinite at boundaries
- Known solution:

$\psi_n(x) = \sqrt{\frac{2}{L}} \sin\left( \frac{n\pi x}{L} \right), \quad E_n = \frac{n^2 \pi^2 \hbar^2}{2mL^2}$

### 2. Finite Square Well
- $V(x) = 0$ in the center, $V_0$ outside
- No closed-form solution; solved numerically

### 3. Harmonic Oscillator
- $V(x) = \frac{1}{2} k x^2$
- Known solution (Hermite polynomials):

$E_n = \left(n + \frac{1}{2} \right) \hbar \omega, \quad \omega = \sqrt{\frac{k}{m}}$

---

## Results

- Numerical solutions show very low RMSE for Infinite Well.
- Good RMSE for Harmonic Oscillator.
- Finite Well successfully solved, with no analytic comparison.

---

## Data Export

Each potential's dataset is saved in CSV:
- `infinite_well_schrodinger_data.csv`
- `finite_well_schrodinger_data.csv`
- `harmonic_oscillator_schrodinger_data.csv`

Each file includes:

- Position `x`
- Potential `V(x)`
- Wavefunctions `psi_n`
- Corresponding energy levels `E_n`

---

## Next Step: Streamlit Dashboard

To visualize these results interactively.

---

## How to Run

```bash
# Clone repo
git clone https://github.com/shilpa9087/schrodinger_FDM.git
cd schrodinger_FDM

# Install dependencies
pip install numpy scipy matplotlib pandas streamlit

# Run solver
python main.py

# Run dashboard
streamlit run app.py 

