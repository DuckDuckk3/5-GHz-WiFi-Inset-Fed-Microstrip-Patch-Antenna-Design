"""
Analytical Transmission-Line Model Calculator for Rectangular Microstrip Patch Antennas.
Computes initial patch dimensions (Wp, Lp), effective permittivity, and 50-Ohm feed width.
"""

import math

C0 = 299792458.0  # Speed of light in vacuum (m/s)


def calculate_patch_dimensions(f0_ghz: float, er: float, h_mm: float, z0: float = 50.0) -> dict:
    """
    Calculate rectangular microstrip patch antenna dimensions using the Transmission Line Model.

    Args:
        f0_ghz: Operating resonant frequency in GHz.
        er: Relative permittivity (dielectric constant) of the substrate.
        h_mm: Substrate thickness in millimeters.
        z0: Characteristic feed impedance in Ohms (default: 50.0).

    Returns:
        Dictionary containing calculated dimensions in millimeters.
    """
    f0 = f0_ghz * 1e9
    h = h_mm * 1e-3

    # 1. Patch Width (Wp)
    wp = (C0 / (2.0 * f0)) * math.sqrt(2.0 / (er + 1.0))

    # 2. Effective Dielectric Constant (ereff)
    ereff = ((er + 1.0) / 2.0) + ((er - 1.0) / 2.0) * ((1.0 + 12.0 * (h / wp)) ** -0.5)

    # 3. Fringing Field Length Extension (delta_L)
    num = (ereff + 0.3) * ((wp / h) + 0.264)
    den = (ereff - 0.258) * ((wp / h) + 0.8)
    delta_l = 0.412 * h * (num / den)

    # 4. Effective and Physical Patch Length (Lp)
    leff = C0 / (2.0 * f0 * math.sqrt(ereff))
    lp = leff - 2.0 * delta_l

    # 5. Microstrip Feedline Width (Wf) for characteristic impedance Z0
    a = (z0 / 60.0) * math.sqrt((er + 1.0) / 2.0) + ((er - 1.0) / (er + 1.0)) * (0.23 + 0.11 / er)
    b = (377.0 * math.pi) / (2.0 * z0 * math.sqrt(er))

    if a > 1.52:
        w_h = (8.0 * math.exp(a)) / (math.exp(2.0 * a) - 2.0)
    else:
        w_h = (2.0 / math.pi) * (
            b - 1.0 - math.log(2.0 * b - 1.0)
            + ((er - 1.0) / (2.0 * er)) * (math.log(b - 1.0) + 0.39 - (0.61 / er))
        )
    wf = w_h * h

    # 6. Minimum Recommended Ground Plane Dimensions
    wg = wp + 6.0 * h
    lg = lp + 6.0 * h

    return {
        "frequency_GHz": f0_ghz,
        "er": er,
        "ereff": round(ereff, 4),
        "h_mm": h_mm,
        "Wp_mm": round(wp * 1e3, 2),
        "Lp_mm": round(lp * 1e3, 2),
        "Wf_mm": round(wf * 1e3, 2),
        "min_Wg_mm": round(wg * 1e3, 2),
        "min_Lg_mm": round(lg * 1e3, 2),
    }


if __name__ == "__main__":
    params = calculate_patch_dimensions(f0_ghz=5.0, er=4.4, h_mm=1.6)
    print("Analytical Design Parameters for 5.0 GHz FR-4 Patch Antenna:")
    for key, value in params.items():
        print(f"  {key}: {value}")
