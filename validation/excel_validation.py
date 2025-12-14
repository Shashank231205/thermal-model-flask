from model.thermal_model import *

print("---- Thermal Model Validation ----")
print(f"R_jc        : {calc_r_jc():.6f}")
print(f"R_TIM       : {calc_r_tim():.6f}")
print(f"R_conduction: {calc_r_conduction():.6f}")
print(f"R_convection: {calc_r_convection():.6f}")
print(f"R_total     : {calc_r_total():.6f}")
print(f"T_junction  : {calc_junction_temp():.6f}")
