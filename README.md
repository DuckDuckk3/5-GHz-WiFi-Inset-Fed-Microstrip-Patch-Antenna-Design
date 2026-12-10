# 5 GHz WiFi Inset-Fed Microstrip Patch Antenna Design

[![Ansys HFSS](https://img.shields.io/badge/Simulation-Ansys%20HFSS-orange.svg)](https://www.ansys.com/products/electronics/ansys-hfss)
[![Python](https://img.shields.io/badge/Automation-HFSS%20IronPython-blue.svg)](https://www.python.org/)
[![Frequency](https://img.shields.io/badge/Center%20Frequency-5.0%20GHz-green.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

Parametric design, automated 3D modeling script, and full-wave electromagnetic simulation of a **5 GHz WiFi rectangular microstrip patch antenna** with an inset feedline on a low-cost **FR-4 epoxy** substrate using **Ansys HFSS**.

---

## Repository Structure

```text
5ghz-wifi-microstrip-patch-antenna/
├── docs/
│   └── design_theory.md              # Transmission-line equations and HFSS setup notes
├── results/
│   └── figures/
│       ├── s11_return_loss.png       # Return loss S11 (dB) vs. frequency
│       ├── vswr_plot.png             # Voltage Standing Wave Ratio (VSWR)
│       ├── z_parameter_impedance.png # Input impedance Re(Z11) and Im(Z11)
│       ├── gain_3d_pattern.png       # 3D total gain radiation pattern
│       ├── gain_2d_polar.png         # 2D polar gain cut
│       └── surface_current_jsurf.png # Surface current density Jsurf (A/m) at 5 GHz
├── scripts/
│   ├── create_antenna_5ghz.py        # Automated HFSS 3D modeler and solver setup script
│   └── patch_calculator.py           # Analytical patch dimension calculator (Python 3)
├── simulation/
│   └── Anten_WiFi_5GHz.aedt          # Ansys Electronics Desktop project file
├── .gitignore                        # Excludes heavy HFSS .aedtresults cache folders
├── LICENSE                           # MIT License
└── README.md                         # Project overview and results
```

---

## Antenna Geometry and Design Parameters

The antenna uses an inset-fed rectangular patch topology printed on a standard double-sided FR-4 substrate ($\varepsilon_r = 4.4$, $\tan\delta = 0.02$, thickness $h = 1.6\text{ mm}$). The inset cut depth ($y_0$) matches the high edge impedance of the radiating patch to a $50\,\Omega$ microstrip feedline.

| Parameter | Variable | Value | Description |
| :--- | :---: | :---: | :--- |
| Substrate / Ground Width | `Wg` | `36.00 mm` | Width of FR-4 substrate and bottom ground plane |
| Substrate / Ground Length | `Lg` | `36.00 mm` | Length of FR-4 substrate and bottom ground plane |
| Substrate Thickness | `h` | `1.60 mm` | FR-4 dielectric height |
| Radiating Patch Width | `Wp` | `18.26 mm` | Controls radiation conductance and resonant efficiency |
| Radiating Patch Length | `Lp` | `13.76 mm` | Half-wavelength electrical length setting $f_0 \approx 5.0\text{ GHz}$ |
| Feedline Width | `Wf` | `3.00 mm` | Microstrip line width for $Z_0 \approx 50\,\Omega$ |
| Inset Feed Depth | `y0` | `4.20 mm` | Notch depth into the patch for $50\,\Omega$ impedance matching |
| Inset Gap Width | `g` | `1.00 mm` | Isolation gap on either side of the inset feedline |

---

## Simulation Results

Full-wave simulation was performed in **Ansys HFSS** using a `DrivenModal` solver at $5.0\text{ GHz}$ (`MaxDeltaS = 0.02`) and a $50\,\Omega$ lumped port excitation.

### Key Performance Summary

| Metric | Simulated Value | Target / Standard |
| :--- | :---: | :---: |
| **Resonant Frequency ($f_0$)** | `5.03 GHz` | `5.00 GHz` (IEEE 802.11a/n/ac/ax) |
| **Minimum Return Loss ($S_{11}$)** | `-31.0 dB` | $< -10\text{ dB}$ |
| **$-10\text{ dB}$ Impedance Bandwidth** | `~180 MHz` (`4.94 – 5.12 GHz`) | $\ge 100\text{ MHz}$ |
| **Minimum VSWR** | `1.06` | $< 2.0$ |
| **Input Impedance ($Z_{11}$ at $f_0$)** | `~50 + j0 Ohm` | `50 + j0 Ohm` |
| **Peak Total Gain** | `4.70 dBi` | $4.0\text{--}6.0\text{ dBi}$ (FR-4 patch) |

---

### 1. Return Loss ($S_{11}$) and VSWR

The antenna achieves deep impedance matching at **$5.03\text{ GHz}$** with **$S_{11} = -31.0\text{ dB}$** and **$\text{VSWR} = 1.06$**, confirming minimal reflected power at the $50\,\Omega$ feed port.

| Return Loss ($S_{11}$) | VSWR |
| :---: | :---: |
| ![Return Loss S11](results/figures/s11_return_loss.png) | ![VSWR Plot](results/figures/vswr_plot.png) |

### 2. Input Impedance ($Z_{11}$) and Surface Current Distribution ($J_{\text{surf}}$)

At resonance, the imaginary reactance $\text{Im}(Z_{11})$ crosses $0\,\Omega$ while the real resistance $\text{Re}(Z_{11})$ approaches $50\,\Omega$. The surface current distribution confirms fundamental $\text{TM}_{010}$ mode excitation along the patch length with concentrated current along the inset feed transition.

| Input Impedance ($Z_{11}$) | Surface Current Density ($J_{\text{surf}}$) |
| :---: | :---: |
| ![Z Parameter Plot](results/figures/z_parameter_impedance.png) | ![Surface Current](results/figures/surface_current_jsurf.png) |

### 3. Radiation Pattern and Peak Gain

The antenna exhibits a directional broadside radiation pattern normal to the patch surface ($+z$ axis) with a **maximum total gain of $4.7\text{ dBi}$**.

| 3D Radiation Pattern | 2D Polar Gain Cut |
| :---: | :---: |
| ![3D Gain Pattern](results/figures/gain_3d_pattern.png) | ![2D Polar Gain](results/figures/gain_2d_polar.png) |

---

## Quick Start

### Option 1: Reconstruct Automatically via Python Script in HFSS
1. Open **Ansys Electronics Desktop (AEDT)**.
2. Navigate to **Automation** (or **Tools**) $\rightarrow$ **Run Script...**
3. Select `scripts/create_antenna_5ghz.py`.
4. The script automatically initializes the variables, builds the 3D geometry, assigns `Perfect E` and `Radiation` boundaries, sets up the $50\,\Omega$ lumped port, and configures the $5\text{ GHz}$ solution setup and frequency sweep.
5. Click **HFSS** $\rightarrow$ **Analyze All** to run the simulation.

### Option 2: Open the Pre-Configured Project
Open `simulation/Anten_WiFi_5GHz.aedt` directly in Ansys Electronics Desktop (2021 R2 or newer) and run **Analyze All**.

### Option 3: Analytical Dimension Calculation (Standalone Python)
Run the analytical calculator to compute initial patch dimensions for custom frequencies or substrates:
```bash
python scripts/patch_calculator.py
```

---

## License
MIT License
