const $ = s => document.querySelector(s);
const all = s => Array.from(document.querySelectorAll(s));
const slides = all('.landscape');
const reel = $('#reel'), echo = $('.echo video'), seek = $('#seek');
const dialog = $('dialog'), video = $('dialog video');
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
let enabled = !reduce.matches && !navigator.connection?.saveData;
let angle = 0;
const visible = new Set();
function playback() {
  for (const clip of [reel,echo]) {
    const play = enabled && !document.hidden && !dialog.open && visible.has(clip) && (clip!==reel || angle===0);
    if (!play) {
      clip.pause();
      continue;
    }
    if (!clip.hasAttribute('src')) clip.src='assets/night_drive.mp4';
    clip.muted=true;
    clip.play().catch(err=>{
      if(err.name==='NotAllowedError') {
        enabled=false;
        playback();
      }
    });
  }
}
const observer=new IntersectionObserver(entries=>{
  for(const entry of entries) {
    if(entry.isIntersecting)visible.add(entry.target);
    else visible.delete(entry.target);
  }
  playback();
});
[reel,echo].forEach(clip=>observer.observe(clip));
document.addEventListener('visibilitychange',playback);
reduce.addEventListener('change',()=>{ enabled=!reduce.matches&&!navigator.connection?.saveData; playback(); });
// Both pause buttons control the same background motion preference.
for (const [clip,button] of [[reel,$('#motion')],[echo,$('#echo_motion')]]) {
  button.onclick=()=>{enabled=clip.paused; playback()};
  clip.onplay=clip.onpause=()=>{
    button.classList.toggle('playing',!clip.paused);
    button.setAttribute('aria-label',clip.paused?'Play background video':'Pause background video');
  };
}
echo.onloadedmetadata=()=>{ echo.currentTime=4; };
function position(){
  const t=reel.currentTime;
  $('#clock').textContent='00:'+String(Math.floor(t)).padStart(2,'0');
  seek.value=t;
  seek.style.setProperty('--pos',(100*t/16)+'%');
}
reel.ontimeupdate=position;
seek.oninput=()=>{
  if(!reel.hasAttribute('src')) reel.src='assets/night_drive.mp4';
  reel.currentTime=+seek.value;
  position();
};
function selectAngle(n) {
  angle = (n+slides.length)%slides.length;
  slides.forEach((slide,i)=>{
    slide.classList.toggle('show',i===angle);
    if (i) slide.setAttribute('aria-hidden',String(i!==angle));
  });
  all('[data-n]').forEach((tab,i)=>tab.setAttribute('aria-pressed',String(i===angle)));
  $('.transport').hidden=angle!==0;
  $('.paging').hidden=angle===0;
  $('#counter').textContent='0'+angle+' / 03';
  playback();
}
all('[data-n]').forEach(tab=>tab.onclick=()=>selectAngle(+tab.dataset.n));
$('.reverse').onclick=()=>selectAngle(angle-1);
$('.next').onclick=()=>selectAngle(angle+1);
$('.hero').onkeydown=e=>{
  if(e.target===seek)return;
  if(e.key==='ArrowLeft'||e.key==='ArrowRight')selectAngle(angle+(e.key==='ArrowLeft'?-1:1));
};
let start;
$('.hero').addEventListener('touchstart',e=>{start=e.target===seek?null:e.touches[0]}, {passive:true});
$('.hero').addEventListener('touchend',e=>{
  if(!start) return;
  const end=e.changedTouches[0],dx=end.clientX-start.clientX;
  if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(end.clientY-start.clientY)*1.5)selectAngle(angle-Math.sign(dx));
  start=null;
},{passive:true});
function menu(open) {
  $('#nav').classList.toggle('open',open);
  $('.menu').setAttribute('aria-expanded',String(open));
}
$('.menu').onclick=()=>menu(!$('#nav').classList.contains('open'));
$('#nav').onclick=()=>menu(false);
document.addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
// The four stops use the same camera and chassis coordinates as the door study.
const build=$('#engineering'), workshop=$('.workshop'), stage=$('.stage'), sequence=$('#sequence');
const stops=[32,70,110,160], tabs=all('[data-part]');
const descriptions=[
  $('#detail').textContent,
  'Tubular arms locate the uprights. Jointed springs compress as each wheel moves independently.',
  'The cabin floor, seats and pillars fit between the rockers. Upper rails carry the roof out over the wheel wells.',
  'The quarter panels, glass and four doors meet along the shoulder crease. The hood drops into place last.'
];
const names=['Drive units and traction pack','Rolling chassis with suspension','Unibody and roof frame','Finished Kestrel','Kestrel with the doors, hood and liftback raised'];
const installation=[
  [0,'Underfloor'],[2,'Drive cradles'],[10,'Impact rails'],[15,'Battery pack'],[24,'Drive units'],
  [34,'Steering rack'],[41,'Half shafts'],[45,'Towers'],[49,'Control arms'],[54,'Coilovers'],
  [58,'Uprights'],[62,'Wheels'],[73,'Rockers'],[80,'Cabin floor'],[84,'Bulkhead'],
  [86,'Steering column'],[89,'Interior'],[95,'Roof rails'],[99,'Passenger cell'],[105,'Door frames'],
  [113,'Quarter panels'],[122,'Fenders'],[126,'Front storage'],[129,'Canopy'],[134,'Liftback'],
  [138,'Lighting'],[141,'Doors'],[151,'Hood'],[158,'Kestrel']
];
const pictures=[];
function layer(n) {
  if(!pictures[n]) {
    const frame=new Image();
    frame.src='assets/layer_'+n+'.webp';
    pictures[n]=frame;
  }
  return pictures[n];
}
const roomy=matchMedia('(min-height:580px)');
const toggle=$('#doors');
let open=false, frame=3, animation=0, current=-1;
let guided=false, near=false, target=-1, requested=-1, pending=0;
const fps=24;
function seekBuild(){
  // Coalesce wheel and touch events while the decoder is seeking.
  if(!guided || target<0 || sequence.readyState<1 || sequence.seeking || target===requested) return;
  requested=target;
  sequence.currentTime=(target+.25)/fps;
}
sequence.onseeked=()=>{
  if(guided && !open && target<160 && target>=0)stage.classList.add('scrubbing');
  seekBuild();
};
sequence.onloadedmetadata=seekBuild;
function displayProgress(f){
  const n=f<34?0:f<73?1:f<113?2:3;
  if(n!==current)part(n);
  const step=installation.findLast(([at])=>at<=f);
  $('#install').textContent=step[1];
  $('#completion').textContent=String(Math.round(f/160*100)).padStart(3,'0')+'%';
  tabs.forEach((tab,i)=>{
    const start=stops[i-1]||0;
    tab.style.setProperty('--fill',Math.max(0,Math.min(1,(f-start)/(stops[i]-start))));
  });
}
function distance(){
  return build.offsetHeight-workshop.offsetHeight;
}
function scrollBuild(){
  pending=0;
  if(!guided || !near)return;
  const top=build.getBoundingClientRect().top;
  const ratio=Math.min(1,Math.max(0,-top/distance()));
  const f=Math.round(ratio*160);
  if(f===target)return;
  if(f<160 && (open || frame!==3))part(3);
  target=f;
  displayProgress(f);
  build.style.setProperty('--grid-y',(-ratio*180)+'px');
  stage.classList.toggle('scrubbing',f<160 && sequence.readyState>=2);
  if(f<160)seekBuild();
  $('.build_guide span').textContent=f===160?'Build complete':'Scroll to assemble';
}
function scheduleBuild(){
  if(near && guided && !pending) pending=requestAnimationFrame(scrollBuild);
}
function configureBuild(){
  guided=roomy.matches && !reduce.matches && !navigator.connection?.saveData && !sequence.error;
  build.classList.toggle('guided',guided);
  stage.classList.remove('scrubbing');
  target=requested=-1;
  if(!guided) {
    part(Math.max(0,current));
    return;
  }
  if(near && !sequence.hasAttribute('src')){
    sequence.preload='auto';
    sequence.src='assets/build_scroll.mp4';
  }
  scheduleBuild();
}
sequence.onerror=configureBuild;
const warm=new IntersectionObserver(([entry])=>{
  near=entry.isIntersecting;
  if(!near)return;
  [0,1,2,3,27].forEach(layer);
  if(guided && !sequence.hasAttribute('src'))configureBuild();
  else scheduleBuild();
});
warm.observe(build);
function goToStage(n,instant=false){
  if(!guided){part(n);return}
  const top=build.getBoundingClientRect().top+window.scrollY+distance()*stops[n]/160;
  window.scrollTo({top,behavior:instant?'instant':'smooth'});
  if(instant)scrollBuild();
  if(n===3 && open && !instant)part(3);
}
window.addEventListener('scroll',scheduleBuild,{passive:true});
window.addEventListener('resize',scheduleBuild);
roomy.addEventListener('change',configureBuild);
reduce.addEventListener('change',configureBuild);
function state(value){
  open=value;
  toggle.setAttribute('aria-pressed',String(open));
  toggle.firstChild.nodeValue=(open?'Close':'Open')+' doors, hood and liftback ';
}
function part(n){
  animation++;
  all('[data-part]').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===n)));
  $('#detail').textContent=descriptions[n];
  current=n;
  if(!guided)tabs.forEach((tab,i)=>tab.style.setProperty('--fill',i===n?1:0));
  $('#cut').alt=names[n];
  $('#cut').src=layer(n).src;
  frame=3;
  state(false);
}
tabs.forEach((b,i)=>b.onclick=()=>goToStage(i));
configureBuild();
toggle.onclick=async()=>{
  if(guided && target!==160)goToStage(3,true);
  if(current!==3)part(3);
  state(!open);
  if(!guided && $("#cut").getBoundingClientRect().top<0) $("#cut").scrollIntoView({block:"center"});
  const id=++animation,goal=open?27:3;
  $('#cut').alt=names[open?4:3];
  const frames=Array.from({length:25},(_,i)=>layer(i+3));
  if(!reduce.matches){
    await Promise.all(frames.map(item=>item.decode().catch(()=>{})));
    if(id!==animation)return;
    const from=frame,begin=performance.now();
    function move(now){
      if(id!==animation)return;
      frame=from+Math.sign(goal-from)*Math.min(Math.round((now-begin)/40),Math.abs(goal-from));
      $('#cut').src=layer(frame).src;
      if(frame!==goal)requestAnimationFrame(move);
    }
    requestAnimationFrame(move);
  } else {
    frame=goal;
    $('#cut').src=layer(goal).src;
  }
};

all('[data-film]').forEach(btn=>btn.onclick=()=>{
  const key=btn.dataset.film;
  $('#movieTitle').textContent=key==='assembly'?'The assembly':'Neon Run';
  $('#description').textContent=key==='assembly'?'SolidCraft assembly time-lapse · Instrumental score':'Kestrel on a night drive · Electronic score and traffic sounds · Contains flashing lights';
  video.poster='assets/'+key+'.webp';
  video.src='assets/'+key+'.mp4';
  dialog.showModal();
  playback();
  video.play().catch(()=>{});
});
dialog.onclose=()=>{video.pause();video.removeAttribute('src');video.load();playback()};
dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
$('#close').onclick=()=>dialog.close();
