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

# Level off: 60 celsius (20+(1x40))
# At 20 seconds: about 45.2 celsius (40x63%=25.2 and 20+25.2 = 45.2)

# 1.2k runs in loop below (120s / 0.1s) Each pass performing 3 things:
# 1. target = ambient + (gain *  heater %)
# 2. temp += (target - temp) / tau * dt
# 3. append temp to temps 

ll = 1200 #loop length 1.2k runs for 120 seconds devided by 0.1 second steps
for i in range(ll):
    target = ambient + (gain*heater)
    temp += (target - temp) / tau*dt
    temps.append(temp)

print(temps[199])
print(temps[-1])
plt.plot(temps)
plt.show()