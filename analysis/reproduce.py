from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];d=pd.read_csv(R/'verification/transient.csv');r=pd.DataFrame(json.loads((R/'verification/simulation_results.json').read_text()))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
s=d[(d.time_s>=2)&(d.time_s<=5)];fig,axs=plt.subplots(2,1,figsize=(10,6),sharex=True,layout='constrained')
axs[0].plot(s.time_s,s.timing_V,color='#008c91',lw=2,label='Timing capacitor')
axs[0].plot(s.time_s,s.output_V,color='#17324d',lw=1.8,label='Timer output');axs[0].set(ylabel='Voltage (V)',title='RedHalo | One oscillator, twelve synchronized LEDs');axs[0].legend(frameon=False,ncol=2)
axs[1].plot(s.time_s,s.LED1_current_mA,color='#d64949',lw=2);axs[1].fill_between(s.time_s,s.LED1_current_mA,alpha=.15,color='#d64949');axs[1].set(ylabel='Per-LED current (mA)',xlabel='Simulation time (s)')
for ax in axs:ax.grid(alpha=.15)
fig.savefig(R/'assets/timer-waveforms.png',dpi=180);plt.close(fig)
nom=r[(r.cap_uF==1)&(r.R_scale==1)];fig,axs=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
axs[0].plot(nom.battery_V,nom.frequency_Hz,'o-',color='#008c91',lw=2);axs[0].set(xlabel='Battery input (V)',ylabel='Simulated frequency (Hz)',ylim=(.98,1.05),title='Timing across battery voltage')
axs[1].plot(nom.battery_V,nom.LED_on_current_mA,'o-',color='#d64949',lw=2);axs[1].set(xlabel='Battery input (V)',ylabel='LED current while on (mA)',title='Current through each LED')
for ax in axs:ax.grid(alpha=.15)
fig.savefig(R/'assets/supply-sweep.png',dpi=180);plt.close(fig)
assert all(r.result=='PASS');print('Generated timing and supply-sweep figures; all six stored simulation cases pass.')
