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
$('header').addEventListener('click',e=>{if(e.target.closest('a'))menu(false)});
const links=all('#nav a[href^="#"]');
const sections=links.map(link=>$(link.hash));
function updateNav(){
  const index=sections.findLastIndex(section=>section.getBoundingClientRect().top<=innerHeight*.42);
  const active=window.scrollY+innerHeight>=document.documentElement.scrollHeight-2 ? links.at(-1) : links[Math.max(0,index)];
  if(active.hasAttribute('aria-current'))return;
  links.forEach(link=>link.removeAttribute('aria-current'));
  active.setAttribute('aria-current','location');
}
window.addEventListener('scroll',updateNav,{passive:true});
window.addEventListener('resize',updateNav);
updateNav();
document.addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
// The four stops use the same camera and chassis coordinates as the door study.
const build=$('#engineering'), workshop=$('.workshop'), stage=$('.stage');
const tabs=all('[data-part]');
const descriptions=[
  $('#detail').textContent,
  'Tubular arms locate the uprights. Jointed springs compress as each wheel moves independently.',
  'The cabin floor, seats and pillars fit between the rockers. Upper rails carry the roof out over the wheel wells.',
  'The quarter panels, glass and four doors meet along the shoulder crease. The hood drops into place last.'
];
// Reserve the tallest caption at each breakpoint so changing text cannot resize the view.
const caption=$('#detail');
const captions=document.createElement('div');
captions.className='captions';
caption.replaceWith(captions);
captions.append(caption);
for(const text of descriptions){
  const measure=document.createElement('p');
  measure.textContent=text;
  measure.setAttribute('aria-hidden','true');
  captions.append(measure);
}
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
const toggle=$('#doors'),cut=$('#cut'),canvas=$('#build_frame');
const ctx=canvas.getContext('2d',{alpha:false});
const sequence=document.createElement('video');
sequence.muted=true;
sequence.playsInline=true;
const rate=30, ends=[64,140,220,316], hold=16;
const last=ends.at(-1), lengthInTicks=last+ends.length*hold;
const stopTicks=ends.map((end,n)=>end+n*hold+hold/2);
let guided=false,near=false,pending=0,previousTime=0,cursor=null,goal=0;
let target=-1,requested=-1,painted=-1,current=-1;
let open=false,frame=3,animation=0,waitingForDoors=false;

// The last frame of each operation occupies a short interval of scroll distance.
// The same mapping is used in either direction, without snapping the scroll bar.
function frameAt(tick){
  for(const [n,end] of ends.entries()){
    if(tick<=end+hold*(n+1))return Math.min(end,Math.round(tick-n*hold));
  }
  return last;
}
function selectStage(n){
  if(n===current)return;
  current=n;
  tabs.forEach((tab,i)=>tab.setAttribute('aria-pressed',String(i===n)));
  caption.textContent=descriptions[n];
}
function displayProgress(f){
  const n=ends.findIndex(end=>f<=end);
  selectStage(n);
  const step=installation.findLast(([at])=>at*2<=f);
  $('#install').textContent=f===ends[n]?['Powertrain','Suspension','Unibody','Kestrel'][n]:step[1];
  $('#completion').textContent=String(Math.round(f/last*100)).padStart(3,'0')+'%';
  $('.build_guide span').textContent=f===last?'Build complete':'Scroll to assemble';
  tabs.forEach((tab,i)=>{
    const start=ends[i-1]||0;
    tab.style.setProperty('--fill',Math.max(0,Math.min(1,(f-start)/(ends[i]-start))));
  });
  build.style.setProperty('--grid-y',(-180*f/last)+'px');
}
// The decoder is never a visible layer. While a seek is in flight, leave the
// last decoded frame on the canvas. Only an explicit door action uses stills.
function requestFrame(){
  if(!guided || target<0 || sequence.readyState<1 || sequence.seeking || requested===target)return;
  requested=target;
  sequence.currentTime=(requested+.5)/rate;
}
function presentFrame(){
  if(!guided || sequence.seeking || sequence.readyState<2 || requested<0)return;
  if(painted!==requested){
    ctx.drawImage(sequence,0,0,canvas.width,canvas.height);
    painted=requested;
    displayProgress(painted);
    if(!stage.classList.contains('scrubbing'))stage.classList.add('scrubbing');
  }
  requestFrame();
  if(waitingForDoors && painted===last && target===last){
    waitingForDoors=false;
    moveDoors();
  }
}
sequence.onloadedmetadata=requestFrame;
sequence.onseeked=sequence.onloadeddata=presentFrame;

function distance(){
  return build.getBoundingClientRect().height-workshop.getBoundingClientRect().height;
}
function scrollBuild(now){
  pending=0;
  if(!guided || !near)return;
  const top=build.getBoundingClientRect().top;
  goal=Math.max(0,Math.min(1,-top/distance()))*lengthInTicks;
  const dt=now-previousTime>48?10:Math.max(1,now-previousTime);
  previousTime=now;
  // Smooth discrete mouse-wheel notches, but keep direct control of the page.
  if(cursor===null || Math.abs(goal-cursor)<.18)cursor=goal;
  else {
    const delta=goal-cursor;
    const amount=Math.min(Math.abs(delta)*(1-Math.exp(-dt/66)),dt*(.105+Math.abs(delta)*.0028));
    cursor+=Math.sign(delta)*amount;
  }
  const f=frameAt(cursor);
  if(f!==target){
    if(f<last && (open || frame!==3 || stage.classList.contains('operating')))resetDoors();
    target=f;
    requestFrame();
  }
  if(cursor!==goal)scheduleBuild();
}
function scheduleBuild(){
  if(near && guided && !pending)pending=requestAnimationFrame(scrollBuild);
}
function warmBuild(){
  if(!guided || sequence.hasAttribute('src'))return;
  sequence.preload='auto';
  sequence.src='assets/build_scroll.mp4?v=2';
}
function configureBuild(){
  guided=!!ctx && roomy.matches && !reduce.matches && !navigator.connection?.saveData && !sequence.error;
  build.classList.toggle('guided',guided);
  waitingForDoors=false;
  resetDoors();
  cursor=null;
  target=requested=painted=-1;
  stage.classList.remove('scrubbing');
  if(!guided){part(Math.max(0,current));return}
  cut.src='assets/underfloor.webp';
  cut.alt='Kestrel underfloor';
  if(near)warmBuild();
  scheduleBuild();
}
sequence.onerror=configureBuild;
const warm=new IntersectionObserver(([entry])=>{
  near=entry.isIntersecting;
  if(!near){cursor=null;previousTime=0;return}
  if(guided)warmBuild();
  else [0,1,2,3,27].forEach(layer);
  scheduleBuild();
});
warm.observe(build);
function goToStage(n){
  if(!guided){part(n);return}
  if(stage.classList.contains('operating'))resetDoors();
  const top=build.getBoundingClientRect().top+window.scrollY+distance()*stopTicks[n]/lengthInTicks;
  window.scrollTo({top,behavior:'smooth'});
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
function resetDoors(){
  animation++;
  stage.classList.remove('operating');
  frame=3;
  state(false);
}
function part(n){
  resetDoors();
  selectStage(n);
  tabs.forEach((tab,i)=>tab.style.setProperty('--fill',i===n?1:0));
  cut.alt=names[n];
  cut.src=layer(n).src;
}
tabs.forEach((b,i)=>b.onclick=()=>{waitingForDoors=false;goToStage(i)});
configureBuild();
for(const event of ['wheel','touchstart','keydown']){
  window.addEventListener(event,()=>{waitingForDoors=false},{passive:true});
}
toggle.onclick=()=>{
  if(guided && (painted!==last || target!==last)){
    waitingForDoors=true;
    goToStage(3);
    return;
  }
  moveDoors();
};
async function moveDoors(){
  if(!guided && current!==3)part(3);
  state(!open);
  if(!guided && cut.getBoundingClientRect().top<0)cut.scrollIntoView({block:'center'});
  const id=++animation,end=open?27:3;
  cut.alt=names[open?4:3];
  if(reduce.matches){
    frame=end;
    cut.src=layer(end).src;
    return;
  }
  const frames=Array.from({length:25},(_,i)=>layer(i+3));
  await Promise.all(frames.map(item=>item.decode().catch(()=>{})));
  if(id!==animation)return;
  const from=frame,begin=performance.now();
  function move(now){
    if(id!==animation)return;
    frame=from+Math.sign(end-from)*Math.min(Math.max(0,Math.round((now-begin)/40)),Math.abs(end-from));
    cut.src=layer(frame).src;
    stage.classList.toggle('operating',frame!==3 || open);
    if(frame!==end)requestAnimationFrame(move);
  }
  requestAnimationFrame(move);
}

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
