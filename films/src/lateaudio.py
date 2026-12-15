from pathlib import Path
from brand import O
import subprocess, imageio_ffmpeg
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-i',str(O/'03_black_choir.mp3'),'-ar','48000','-ac','2','choir48.wav'],check=True)
exec(Path('riot_mix.py').read_text().split('# Different acoustic viewpoints')[0])
# The measured attacks lead the beat grid by a median 12.5 ms after trimming.
music=wave('choir48')[600:n+600]
if len(music)<n:music=np.pad(music,((0,n-len(music)),(0,0)))
# first six beats. Sync and texture, with the approved score up front
for fr in [0,12,24,36,48,60,72,120,144,192,216,240,264,288,312,336,372,396,432,468,504,528,552,576,600,648,660,684,720]:
 t=ts(.98)
 level=.146 if fr in (0,24,72,144,216,312,336,396,432,468,504,600,660) else .076
 pulse=phase(41+130*np.exp(-23*t))+noise(t,70,430)*.119
 place(inst,fr,pulse*np.exp(-7.7*t)*env(t,.001,.14)*level)
 if fr<=72 or fr in (144,312,372,396,504,660):
  flick=noise(t,840,5800)*np.exp(-58*t)+.4*noise(t,3900,11000)*np.exp(-24*t)
  place(inst,fr,flick*env(t,.0007,.11)*.062,.53*np.sin(fr*.22))
  t=ts(.243)
  a=phase(2170-6800*t)*.029+noise(t,2300,4932)*.018
  place(inst,fr-5.83,a*(t/.243)**3*env(t,.01,.011),-.5*np.sin(fr*.22))
fly(0,26,.33,3.71,1.86,1.51,.049,-.83)
fly(1,51,.06,2.13,.56,1.42,.07,.9)
fly(1,105,.03,2.72,.45,1.06,.109,.93)
fly(3,128,.12,2.41,.846,1.16,.138,.86)
fly(1,166,.04,2.6,.51,1.28,.075,-.92)
fly(0,174,.95,3.2,1.89,1.6,.075,.88)
fly(1,202,.01,2.37,.52,1.24,.105,.94)
fly(2,224,1.2,3.99,2.73,1.2,.075,-.92,True)
fly(1,254,.04,2.51,.63,1,.078,.89,True)
fly(2,281,1.01,3.98,3.37,1.41,.078,.93,True)
fly(0,302,.19,3.57,1.88,1.34,.164,-1,True)
fly(3,324,.28,2.8,.85,1.07,.093,-.95)
fly(4,364,.01,1.63,.6,.73,.066,-.65)
fly(4,402,.08,1.43,.6,.59,.066,.85)
fly(4,443,.12,1.35,.57,.97,.077,.64)
fly(0,495,.31,3.22,1.93,1.1,.087,-.65)
fly(1,515,.01,2.1,.45,1.23,.097,.85)
fly(0,532,.27,3.15,1.86,1.46,.124,.9)
fly(1,563,.05,2.49,.46,1.49,.055,-.89)
fly(0,589,.26,3.82,1.92,1.15,.128,-.97)
fly(1,618,.02,2.8,.6,.96,.071,.77)
fly(2,653,1.6,3.97,2.68,1.45,.058,-.73)
fly(1,674,.02,2.25,.52,1.42,.085,-.85)
fly(0,692,.7,3.55,1.92,1.51,.069,.69)
fly(1,708,.04,2.61,.64,1.23,.064,-.79)
fly(3,730,.07,2.44,.91,1.32,.051,.74)
# sustained changing tire slip, steering correction and wet road
duration=ts(4.8)
for side in [-1,1]:
 t=duration
 slide=env(t,.49,.7)*(.74+.2*np.sin(3*t)+.12*np.sin(16*t))*(1-.59*np.exp(-((t-.924)/.56)**2))
 freq=827+24*side+65*np.sin(t*4)+69*np.sin(t*10)+91*t+noise(t,14,79)*29
 rubber=phase(freq)+.45*phase(freq*1.53)+.33*phase(freq*2.01)+1.43*noise(t,1113,4700)
 place(sfx,353,.019*rubber*slide,side*.66)
 t=ts(32)
 spd=shape([(0,.2),(12,1),(24,.93),(72,1.12),(192,1.25),(312,1.31),(363,.98),(390,.96),(420,1.15),(454,.97),(468,.94),(493,1.59),(507,1.69),(550,1.33),(622,1.49),(660,1.36),(718,1.56),(721,.8),(768,1.72)])
 vol=shape([(0,.0),(12,.39),(24,.91),(120,.67),(143,.89),(302,1.31),(366,.74),(374,.32),(396,.64),(456,.98),(496,1.24),(552,.92),(658,.94),(718,.99),(722,.03),(741,.11),(762,.99),(767,1.42),(768,0)])
 bed=.012*noise(t,71,248)+.005*noise(t,700,2714)+.004*noise(t,3200,7110)
 bed+=.009*phase(spd*458+side*2.3)+.004*phase(spd*1123+side*4.41)
 place(sfx,0,bed*vol,side*.91)
 t=ts(2.45)
 place(sfx,455,env(t,1.79,.49)*(.03*phase(320+192*t*t+side*3)+.059*noise(t,60,512)+.018*noise(t,1502,8000)),side*.74)
 # looming high-speed pressure wave, hard cut into title
 t=ts(2)
 rush=phase(249+244*t**2+side*3)*.074+noise(t,81,538)*.158+.054*noise(t,1400,6100)
 place(sfx,720,env(t,.1,.012)*rush*(t/2)**6,side*.7)
n=828*2000;tv=np.arange(n)/2000
def pad(x):return np.pad(x,((0,n-len(x)),(0,0)))
sfx=pad(sfx);inst=pad(inst);music=pad(music)
# contact at frame 768. Short diaphragm pop and resonant metal with stereo scattering
t=ts(2.49)
shock=.65*phase(36+161*np.exp(-24*t)+458*np.exp(-370*t))*np.exp(-3.8*t)+.26*noise(t,64,220)*np.exp(-7*t)
place(inst,768,shock*env(t,.001,.38))
for p in [-1,1]:
 crack=.33*noise(t,980,6800)*np.exp(-40*t)+.14*noise(t,240,1720)*np.exp(-12*t)
 for f in [117,191,339,1431,2706]:
  crack+=.051*phase(f*1.005**p+.022*f*np.exp(-91*t))*np.exp(-t*6.7)
 place(inst,768+.051*p,crack*env(t,.001,.17),.78*p)
 for j in range(19):
  z=ts(.31);ff=rng.uniform(1620,8700)
  place(inst,768.5+rng.exponential(4.12),.018*np.sin(2*pi*ff*z)*np.exp(-28*z)*env(z,.0007,.06),p*.89)
# Minimal volume curves keep the selected theme and its percussion intact.
duck=shape([(0,1),(118,1),(122,.91),(141,.9),(144,1),(289,.93),(302,.75),(312,1),(369,1),(377,.91),(392,1),(458,1),(493,.85),(504,1),(588,.85),(600,1),(658,1),(720,1),(756,.99),(763,.93),(767.98,0)])
mix=filter(music*duck[:,None]+sfx*.885+inst,24)
mix=.922*np.tanh(mix*1.31)*env(ts(34.5),.003,.19)[:,None]
print('peak',abs(mix).max(),mix.std())
wavfile.write('late_mix.wav',48000,np.int16(mix*32767))
wavfile.write('late_effects.wav',48000,np.int16(np.tanh((sfx*.885+inst)*1.23)*31000))
