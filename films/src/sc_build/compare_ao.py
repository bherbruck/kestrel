from ao_test import *
import ctypes as ct
def measure():
 q,p,a=startdoc(file)
 try:
  for k in (535,300):
   if k!=535:q.cmd('explode.show',view='Build 300')
   for flag in (True,False,True):
    print(q.cmd('view.ambient_occlusion',enabled=flag),flush=True)
    time.sleep(.33)
    target=folder/f'live_{k}_{int(flag)}.png'
    take(q,target)
 finally:
  q.cmd('view.ambient_occlusion',enabled=True)
  finish(q,p,a)
def window(func):
 u=ct.windll.user32
 pid=int(sp.check_output(['powershell','-NoProfile','-Command','(Get-Process -Name solidcraft | Where-Object {$_.MainWindowTitle -like "*SolidCraft*"} | Select-Object -First 1).MainWindowHandle']))
 assert pid and u.IsWindow(pid)
 restore=not u.IsZoomed(pid)
 if restore:u.ShowWindowAsync(pid,3)
 try:
  time.sleep(.45)
  func()
 finally:
  if restore and u.IsZoomed(pid):u.ShowWindowAsync(pid,9)
if __name__=='__main__':window(measure)
