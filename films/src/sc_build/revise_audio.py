from audition import *
for i,offset in enumerate([.011],1):
 x=read(f'score_{i}.mp3')[round(offset*sr):][:35*sr]
 assert len(x)==35*sr
 x[:240]*=np.linspace(0,1,240)[:,None]
 x[-24000:]*=np.linspace(1,0,24000)[:,None]
 db,tp=levels(x)
 x*=10**(min(-15.3-db,-1.75-tp)/20)
 print(i,levels(x),flush=True)
 wavfile.write(f'audio_{i}.wav',sr,np.int16(x*32767))
