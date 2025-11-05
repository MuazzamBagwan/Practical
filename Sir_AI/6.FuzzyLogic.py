import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
# import matplotlib.pyplot as plt   ----remove comment to show graph

# -----------------------------
# Define Input and Output Variables
# -----------------------------
temperature = ctrl.Antecedent(np.arange(0, 51, 1), 'temperature')
fan_speed = ctrl.Consequent(np.arange(0, 101, 1), 'fan_speed')

# -----------------------------
# Define Membership Functions
# -----------------------------
temperature['cold'] = fuzz.trimf(temperature.universe, [0, 0, 20])
temperature['warm'] = fuzz.trimf(temperature.universe, [15, 25, 35])
temperature['hot'] = fuzz.trimf(temperature.universe, [30, 50, 50])

fan_speed['low'] = fuzz.trimf(fan_speed.universe, [0, 0, 50])
fan_speed['medium'] = fuzz.trimf(fan_speed.universe, [25, 50, 75])
fan_speed['high'] = fuzz.trimf(fan_speed.universe, [50, 100, 100])

# -----------------------------
# Define Fuzzy Rules
# -----------------------------
rule1 = ctrl.Rule(temperature['cold'], fan_speed['low'])
rule2 = ctrl.Rule(temperature['warm'], fan_speed['medium'])
rule3 = ctrl.Rule(temperature['hot'], fan_speed['high'])

# -----------------------------
# Create Control System and Simulation
# -----------------------------
system = ctrl.ControlSystem([rule1, rule2, rule3])
sim = ctrl.ControlSystemSimulation(system)

# -----------------------------
# Provide Input and Compute Output
# -----------------------------
sim.input['temperature'] = 30
sim.compute()

# -----------------------------
# Display Results
# -----------------------------
print("Fan Speed:", sim.output['fan_speed'])

# Visualize the fuzzy output--- remove comments of this show graph
# fan_speed.view(sim=sim)
# plt.show()