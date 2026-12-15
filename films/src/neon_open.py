from optimize_film import *
import subprocess as sub
cover=O/'x_covers'/'01_neon_run.jpg'
def run(*args):
 return sub.check_output([ffm,'-v','error','-xerror','-y',*map(str,args)])
