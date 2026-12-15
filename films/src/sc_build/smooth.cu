// Directional subpixel coverage estimate for shaded CAD captures.
__device__ float lum(uchar3 p){return p.x*.114f+p.y*.587f+p.z*.299f;}
__device__ uchar3 px(uchar3 *a,int w,int h,int x,int y){
 return a[max(0,min(h-1,y))*w+max(0,min(w-1,x))];
}
__device__ float sample(uchar3 *a,int w,int h,int x,int y){return lum(px(a,w,h,x,y));}
#define P(xi,yi) sample(a,w,h,x+(xi),y+(yi))
__device__ unsigned char channel(float v,float adj){return (unsigned char)fminf(255,fmaxf(0,v*adj+.5f));}
extern "C" __global__ void antialias(uchar3 *a,uchar3 *b,int w,int h){
 int x=blockIdx.x*blockDim.x+threadIdx.x,y=blockIdx.y*blockDim.y+threadIdx.y;
 if(x>=w||y>=h)return;
 int j=x+y*w;
 uchar3 p=a[j];
 float c=lum(p),n=P(0,-1),s=P(0,1),e=P(1,0),l=P(-1,0);
 float hi=fmaxf(c,fmaxf(fmaxf(n,s),fmaxf(l,e))),lo=fminf(c,fminf(fminf(n,s),fminf(l,e)));
 float delta=hi-lo;
 float shift=0;uchar3 q=p;
 if(delta>=fmaxf(5.1f,hi*.059f)){
  float nw=P(-1,-1),ne=P(1,-1),sw=P(-1,1),se=P(1,1);
  float hor=2*fabsf(n+s-2*c)+fabsf(nw+sw-2*l)+fabsf(ne+se-2*e);
  float ver=2*fabsf(l+e-2*c)+fabsf(nw+ne-2*n)+fabsf(sw+se-2*s);
  int dx=hor>=ver,dy=1-dx;
  float a1=dx?n:l,a2=dx?s:e;
  int sign=fabsf(a1-c)>fabsf(a2-c)?-1:1;
  float across=sign<0?a1:a2;
  float mid=.5f*(c+across),threshold=fabsf(c-across)*.265f;
  int u=sign*dy,v=sign*dx;
  float span[2];bool good[2];
  for(int r=0;r<2;r++){
   int dir=r?1:-1;
   span[r]=18.f;good[r]=false;
   for(int step=1;step<=16;step++){
    int i=step*dir*dx,k=step*dir*dy;
    float z=.5f*(P(i,k)+P(i+u,k+v))-mid;
    if(fabsf(z)>=threshold){
     span[r]=step;
     good[r]=(z>0)!=(c>mid);break;
    }
   }
  }
  int side=span[0]<span[1]?0:1;
  float reach=good[side]?(.5f-span[side]/(span[0]+span[1])):0.f;
  float local=(2*(n+s+e+l)+nw+ne+sw+se)/12.f;
  float rat=fminf(1.f,fabsf(local-c)/delta);
  float t=rat*rat*(3.f-2.f*rat);
  shift=fminf(.438f,fmaxf(.55f*t*t,.92f*reach));
  q=px(a,w,h,x+u,y+v);
 }
 // Gentle local contrast for the existing viewport contact shadows.
 float scale=1;
 if(c>32&&c<239&&delta<22){
  float acc=0,bias=0;
  for(int d=3;d<=24;d*=2){
    float val[8]={P(0,d),P(0,-d),P(d,0),P(-d,0),P(d,d),P(d,-d),P(-d,d),P(-d,-d)};
    for(int i=0;i<8;i++){
     float k=val[i]-c;
     float m=fmaxf(0,1.f-fabsf(k)/42.f);
     acc+=m;bias+=m*k;
    }
  }
  float adj=fminf(8.f,fmaxf(-2.f,.69f*bias/(acc+1)));
  scale=1.f-adj/c;
 }
 b[j]=make_uchar3(channel(p.x+shift*(q.x-p.x),scale),channel(p.y+shift*(q.y-p.y),scale),channel(p.z+shift*(q.z-p.z),scale));
}
