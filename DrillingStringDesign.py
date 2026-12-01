import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

L_dp = 10000 #ft

w_dp = 19.5 #lbm/ft

L_dc = 600 #ft

w_dc = 147 #lbm/ft

mud_w = 15 #lbm/gal or ppg

BF = 1 - (15/65.5)

W_air = L_dp*w_dp + L_dc*w_dc

W_buoyed = W_air*BF

print(W_buoyed)

#Hydrostatic Pressure at the TOp of Drill collars - 

p1 = 0.052*mud_w*L_dp

depth = np.arange(12000,-1,-2000)

stress = np.arange(-500,501,100) #x1000

#hydrostatic at the bottom of the drill collars is -

p2 = 0.052*mud_w*(L_dp+L_dc)

#Cross Sectional Area of a 19.5 lbm/ft steel (490lbm/ft) DP is - 

A_dp = (w_dp/490)*144  #sq. in 

#CSA of Drill collars 

A_dc = (w_dc/490)*144  #sq. in

#Hence following equations can be derived - 

# A. For 0 < d < 10,000 - F = 218300 - 19.5*depth

#B. For d>=10000 - F = 1201000 - 147*depth

# F = []

# for d in depth:

#   if d< 10000:

#     f = 218300 - 19.5*d

#     F.append(f)

#   if d == 10000:

#     f = 0 

#     F.append(f)
  
#   if d>10000:

#     f = 1201000 - 147*d

#     F.append(f)

d_dp = np.arange(10001,-1,-100)

d_dc = np.arange (12001,10001,-100)

F_dp = 218300 - 19.5*d_dp

F_dc = 1201000 - 147*d_dc

d_0 = [10000,10000,10000]

F_0 = [F_dp[0], 0 , F_dc[-1]]

plt.style.use('default')

plt.figure(figsize=(8,6))

plt.title('Axial Tensions in a Drill String as a Function of Depth')

plt.plot(F_dp,d_dp, label = 'Tension')

plt.plot(F_0,d_0, label = 'Neutral')

plt.plot(F_dc,d_dc, label = 'Compression')

plt.xlabel('Axial Stress, lbf')

plt.ylabel('Depth, ft')

plt.legend()

plt.ylim(12000,0)

plt.grid()

plt.style.available
