from audition import *
x=read('score_1.mp3').astype(float)
B=120000
a=x[528:528+B*14].mean(1).reshape(14,B)
def stats():
 for j,r in enumerate(a):
  h=np.abs(np.fft.rfft(np.hanning(B)*r));f=np.arange(len(h))*.4
  p=sg.find_peaks(h,distance=9)[0]
  p=[q for q in p if f[q]<480]
  print('%2d %4.1f'%(j,j*2.5),' '.join('%3d'%round(20*np.log10(np.std(v)+1e-6))for v in np.array_split(r,8)), ' '.join('%.1f'%f[q]for q in sorted(p,key=lambda q:-h[q])[:6]))
 print(np.round(np.corrcoef(a[:12,:]),2))
if __name__=='__main__':stats()
