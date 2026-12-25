import matplotlib.pyplot as plt

ambient = 20.0   # room temperature, C
gain = 1.0       # degrees gained per 1% heater
tau = 20.0       # time constant, seconds
dt = 0.1         # seconds per step
#
temp = ambient   # tank starts at room temperature
heater = 40.0    # fixed heater power, %
temps = []       # saves every reading for the plot

# ambient = surrounding room temp
# tau = seconds to cover % of change
# gain = degrees gained per 1% of heateer

# 1.2k runs in loop below (120s / 0.1s) Each pass performing 3 things:
# 1. target = ambient + (gain *  heater %)
# 2. temp += (target - temp) / tau * dt
# 3. append temp to temps 

