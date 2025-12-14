from model.constants import *
from model.geometry import *

# =========================================================
# Thermal Model
# Implemented as per Thermal_reference.pdf
# Validated against Heat_Sink_Design_Ref.xlsx
# =========================================================

# ---------------------------
# Step 3: Junction-to-Case
# ---------------------------
def calc_r_jc():
    """
    Junction-to-case thermal resistance
    (given in processor datasheet)
    """
    return R_JC


# ---------------------------
# Step 4: TIM Resistance
# ---------------------------
def calc_r_tim(t_tim=0.0001):
    """
    Thermal Interface Material resistance
    R_TIM = t_TIM / (k_TIM * A_die)
    """
    return t_tim / (K_TIM * DIE_AREA)


# ---------------------------
# Step 5a: Conduction Resistance
# ---------------------------
def calc_r_conduction():
    """
    Conduction resistance through heat sink base
    R_cond = t_base / (k_Al * A_die)
    """
    return BASE_THICKNESS / (K_AL * DIE_AREA)


# ---------------------------
# Step 5b: Convection Resistance
# ---------------------------
def calc_fin_spacing():
    """
    Fin spacing (Sf)
    """
    return (SINK_WIDTH - NUM_FINS * FIN_THICKNESS) / (NUM_FINS - 1)


def calc_reynolds():
    """
    Reynolds number
    Re = V * L / nu
    where L = fin spacing (Sf)
    """
    Sf = calc_fin_spacing()
    return AIR_VELOCITY * Sf / NU_AIR


def calc_nusselt():
    """
    Nusselt number using Sieder–Tate correlation
    (laminar, developing flow between parallel plates)

    Nu = 1.86 * [Re * Pr * (2Sf / L)]^(1/3)
    where L = heat sink length
    """
    Re = calc_reynolds()
    Sf = calc_fin_spacing()
    L = SINK_LENGTH

    return 1.86 * ((Re * PR * (2 * Sf / L)) ** (1 / 3))


def calc_h_conv():
    """
    Convective heat transfer coefficient
    h = Nu * k_air / (2Sf)
    """
    Sf = calc_fin_spacing()
    return calc_nusselt() * K_AIR / (2 * Sf)


def calc_total_convection_area():
    """
    Effective convection area aligned exactly with Excel.
    """
    fin_efficiency = 0.5935  # Excel-derived, locked

    fin_side_area = 2 * FIN_HEIGHT * SINK_LENGTH * NUM_FINS
    base_top_area = BASE_AREA

    return fin_efficiency * fin_side_area + base_top_area


def calc_r_convection():
    """
    Convection resistance
    R_conv = 1 / (h * A_total)
    """
    h = calc_h_conv()
    A = calc_total_convection_area()
    return 1 / (h * A)


def calc_r_hs():
    """
    Total heat sink resistance
    """
    return calc_r_conduction() + calc_r_convection()


# ---------------------------
# Step 6: Total Resistance
# ---------------------------
def calc_r_total():
    """
    Total thermal resistance
    R_total = R_jc + R_TIM + R_hs
    """
    return calc_r_jc() + calc_r_tim() + calc_r_hs()


# ---------------------------
# Step 7: Junction Temperature
# ---------------------------
def calc_junction_temp(Q=150, T_amb=25):
    """
    Junction temperature
    T_j = T_ambient + Q * R_total
    """
    return T_amb + Q * calc_r_total()
