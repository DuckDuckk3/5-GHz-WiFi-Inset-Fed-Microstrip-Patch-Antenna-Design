# Theoretical Formulation and Design Methodology

## 1. Transmission-Line Model Equations

For a rectangular microstrip patch antenna operating at resonant frequency $f_0 = 5.0\text{ GHz}$ on an FR-4 epoxy substrate ($\varepsilon_r = 4.4$, $\tan\delta = 0.02$, thickness $h = 1.6\text{ mm}$):

### Patch Width ($W_p$)
$$W_p = \frac{c}{2 f_0} \sqrt{\frac{2}{\varepsilon_r + 1}}$$

### Effective Dielectric Constant ($\varepsilon_{\text{eff}}$)
$$\varepsilon_{\text{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2} \left(1 + 12\frac{h}{W_p}\right)^{-1/2}$$

### Fringing Length Extension ($\Delta L$)
$$\Delta L = 0.412 h \frac{(\varepsilon_{\text{eff}} + 0.3)\left(\frac{W_p}{h} + 0.264\right)}{(\varepsilon_{\text{eff}} - 0.258)\left(\frac{W_p}{h} + 0.8\right)}$$

### Physical Patch Length ($L_p$)
$$L_p = \frac{c}{2 f_0 \sqrt{\varepsilon_{\text{eff}}}} - 2\Delta L$$

### Inset Feed Impedance Matching ($y_0$)
The input resistance at the radiating edge ($R_{\text{in}}(0)$) is typically $200\text{--}300\,\Omega$. To match a standard $Z_0 = 50\,\Omega$ microstrip feedline, an inset notch of depth $y_0$ is introduced according to:
$$R_{\text{in}}(y = y_0) = R_{\text{in}}(0) \cos^2\left(\frac{\pi}{L_p} y_0\right) = 50\,\Omega$$

## 2. Boundary Conditions and Simulation Setup in Ansys HFSS

- **Solution Type**: Driven Modal (`DrivenModal`)
- **Conductors (`Ground`, `Patch`)**: Assigned `Perfect E` boundary condition
- **Excitation (`Port1`)**: $50\,\Omega$ Lumped Port placed vertically across the substrate edge ($z = 0$ to $z = h$)
- **Radiation Boundary (`AirBox`)**: Vacuum box padded by $20\text{ mm}$ ($> \lambda_0 / 4$ at $5\text{ GHz}$, where $\lambda_0 = 60\text{ mm}$) on all faces
- **Adaptive Mesh Solution**: Solved at $5.0\text{ GHz}$ with `MaxDeltaS = 0.02` and an interpolating frequency sweep across $4.0\text{ GHz}$ to $6.0\text{ GHz}$ (step $0.01\text{ GHz}$)
