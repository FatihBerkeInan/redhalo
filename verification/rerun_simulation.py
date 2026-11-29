"""Independent ngspice behavioral transient verification, not a vendor IC model."""
import ctypes as c, ctypes.util, os, math, csv, json
from pathlib import Path
P=Path(__file__).resolve().parent
library=os.environ.get('NGSPICE_LIBRARY')
_dll_directory=None
if not library and os.name=='nt':
    binary_dir=Path(os.environ.get('KICAD_BIN',r'C:\Program Files\KiCad\9.0\bin'))
    if binary_dir.is_dir():
        _dll_directory=os.add_dll_directory(str(binary_dir))
    library=str(binary_dir/'ngspice.dll')
if not library:
    library=c.util.find_library('ngspice')
if not library:
    raise RuntimeError('Set NGSPICE_LIBRARY to the installed ngspice shared library.')
ng=c.CDLL(library)
messages=[]
CALLBACK=c.CFUNCTYPE(c.c_int,c.c_char_p,c.c_int,c.c_void_p)
@CALLBACK
def output(msg,ident,user):messages.append(msg.decode(errors='replace'));return 0
ng.ngSpice_Init.argtypes=[c.c_void_p]*7
ng.ngSpice_Init(output,None,None,None,None,None,None)
ng.ngSpice_Command.argtypes=[c.c_char_p]
ng.ngSpice_Circ.argtypes=[c.POINTER(c.c_char_p)]
class Vec(c.Structure):
 _fields_=[('name',c.c_char_p),('type',c.c_int),('flags',c.c_short),('real',c.POINTER(c.c_double)),('complex',c.c_void_p),('length',c.c_int)]
ng.ngGet_Vec_Info.argtypes=[c.c_char_p];ng.ngGet_Vec_Info.restype=c.POINTER(Vec)
def vector(name):
 v=ng.ngGet_Vec_Info(name.encode()).contents
 return [v.real[i] for i in range(v.length)]
def simulate(battery,cap=1e-6,scale=1):
 lines=['Red Halo behavioral 555 transient validation',f'VB BAT 0 {battery}',
 # Diodes Inc. SD103AW manufacturer model parameters:
 # https://www.diodes.com/spice/download/450/SD103AW.spice.txt
 'DPROT BAT VCC SCHOTTKY','.model SCHOTTKY D(Is=8.65u N=1.7 Rs=.12 BV=40 IBV=5u CJO=53p M=.333 TT=14.4n)',
 'CDEC VCC 0 10u','CLOCAL VCC 0 100n','IQ VCC 0 DC 300u',f'RA VCC DISCH {100000*scale}',f'RB DISCH TIMING {680000*scale}',f'CT TIMING 0 {cap} IC=0',
 'BNORM NORM 0 V=V(TIMING)/max(V(VCC),0.1)',
 'SDIS DISCH 0 NORM 0 TIMER_SW', '.model TIMER_SW SW(Ron=20 Roff=1e12 Vt=.5 Vh=.166666667)',
 'BOUT OUT 0 V=V(DISCH)>V(VCC)*.5 ? V(VCC) : 0',
 'RGATE OUT 0 100k', 'SQ DRAIN 0 OUT 0 FET_SW','.model FET_SW SW(Ron=5.3 Roff=1e9 Vt=2.5 Vh=.1)',
 '.model RED D(Is=6e-20 N=2 Rs=5)']
 for i in range(1,13):lines.extend([f'R{i} VCC A{i} 2200',f'D{i} A{i} DRAIN RED'])
 lines+=['.options reltol=.0001 method=gear','.tran .001 12 0 .002 uic','.end']
 if battery==9 and cap==1e-6 and scale==1:(P/'RedHalo_behavioral.cir').write_text('\n'.join(lines)+'\n')
 arr=(c.c_char_p*(len(lines)+1))(*[s.encode() for s in lines],None)
 assert ng.ngSpice_Circ(arr)==0
 assert ng.ngSpice_Command(b'run')==0
 ts=vector('time'); out=vector('v(out)'); vc=vector('v(timing)'); rail=vector('v(vcc)'); drain=vector('v(drain)');led=vector('v(a1)')
 rising=[ts[i] for i in range(1,len(ts)) if ts[i]>2 and out[i]>2.5 and out[i-1]<=2.5]
 falling=[ts[i] for i in range(1,len(ts)) if ts[i]>2 and out[i]<=2.5 and out[i-1]>2.5]
 periods=[b-a for a,b in zip(rising,rising[1:])];period=sum(periods)/len(periods)
 current=[(rail[i]-led[i])/2200 for i in range(len(ts)) if ts[i]>2 and out[i]>2.5]
 assert len(rising)>=5 and .5<1/period<2
 assert max(current)<.005 and min(current)>.001
 # All LED branches must match, not merely share a timer label.
 for j in range(2,13):assert max(abs(a-b) for a,b in zip(led,vector(f'v(a{j})')))<1e-6
 row={'battery_V':battery,'cap_uF':cap*1e6,'R_scale':scale,'frequency_Hz':1/period,'LED_on_current_mA':sum(current)/len(current)*1000,'max_bank_current_mA':max(current)*12000,'cycles_checked':len(periods),'result':'PASS'}
 if battery==9 and cap==1e-6 and scale==1:
  with (P/'transient.csv').open('w',newline='') as f:
   w=csv.writer(f);w.writerow(['time_s','timing_V','output_V','supply_V','drain_V','LED1_current_mA'])
   for i in range(0,len(ts),5):w.writerow([ts[i],vc[i],out[i],rail[i],drain[i],(rail[i]-led[i])/2.2])
 ng.ngSpice_Command(b'destroy all')
 return row
rows=[]
for b in [6,7.5,9,9.6]:rows.append(simulate(b))
for cap,scale in [(.7e-6,.99),(1.2e-6,1.01)]:rows.append(simulate(9,cap,scale))
(P/'simulation_results.json').write_text(json.dumps(rows,indent=2))
(P/'ngspice.log').write_text('\n'.join(messages))
print(json.dumps(rows,indent=2))
