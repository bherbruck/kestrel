import ctypes as ct,os,threading
from pathlib import Path
import numpy as np
cuda=ct.WinDLL('nvcuda.dll')
bin=Path(os.environ['CUDA_PATH'])/'bin'
ds=os.add_dll_directory(str(bin))
rtc=ct.WinDLL(str(bin/'nvrtc64_120_0.dll'))
p=ct.c_void_p; ref=ct.byref
def ok(x):assert x==0,x
ok(cuda.cuInit(0));ctx=p();ok(cuda.cuDevicePrimaryCtxRetain(ref(ctx),0))
ok(cuda.cuCtxSetCurrent(ctx))
prog=p()
ok(rtc.nvrtcCreateProgram(ref(prog),Path('smooth.cu').read_bytes(),b'smooth.cu',0,None,None))
args=(ct.c_char_p*2)(b'--gpu-architecture=compute_89',b'--use_fast_math')
if rtc.nvrtcCompileProgram(prog,2,args)!=0:
 log=ct.create_string_buffer(100000)
 rtc.nvrtcGetProgramLog(prog,log)
 raise RuntimeError(log.value[:450])
n=ct.c_size_t()
ok(rtc.nvrtcGetPTXSize(prog,ref(n)))
ptx=ct.create_string_buffer(n.value);ok(rtc.nvrtcGetPTX(prog,ptx))
ok(rtc.nvrtcDestroyProgram(ref(prog)))
module=p();kernel=p()
ok(cuda.cuModuleLoadData(ref(module),ptx))
ok(cuda.cuModuleGetFunction(ref(kernel),module,b'antialias'))
mutex=threading.Lock()
inputs=p();outputs=p();limit=2560*1440*3
ok(cuda.cuMemAlloc_v2(ref(inputs),limit));ok(cuda.cuMemAlloc_v2(ref(outputs),limit))
def aa(src):
 src=np.ascontiguousarray(src)
 h,w,ch=src.shape
 assert ch==3 and src.nbytes<=limit and src.dtype==np.uint8
 out=np.empty_like(src)
 vals=[inputs,outputs,ct.c_int(w),ct.c_int(h)]
 a=(p*4)(*[ct.addressof(v) for v in vals])
 with mutex:
  ok(cuda.cuCtxSetCurrent(ctx))
  ok(cuda.cuMemcpyHtoD_v2(inputs,p(src.ctypes.data),src.nbytes))
  ok(cuda.cuLaunchKernel(kernel,(w+31)//32,(h+7)//8,1,32,8,1,0,None,a,None))
  ok(cuda.cuMemcpyDtoH_v2(p(out.ctypes.data),outputs,src.nbytes))
 return out
