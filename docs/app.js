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
const descriptions=[
  'Two electric drive units sit at opposite ends of the floor-mounted traction pack. The front and rear cradles carry the motors between the wheels.',
  'Hollow upper and lower control arms locate each upright. Sixteen jointed half-turns per spring let the coils compress as the wheels move.',
  $('#detail').textContent,
  'Flat panels fold along the doors and continue over the rear quarters. Open the four doors, front luggage lid and liftback together.'
];
const names=['Drive units and traction pack','Rolling chassis with suspension','Unibody and roof frame','Finished Kestrel','Kestrel with the doors, hood and liftback raised'];
const pictures=[];
function layer(n) {
  if(!pictures[n]) {
    const frame=new Image();
    frame.src='assets/layer_'+n+'.webp';
    pictures[n]=frame;
  }
  return pictures[n];
}
const warm=new IntersectionObserver(entries=>{
  if(entries[0].isIntersecting){
    [0,1,2,3,27].forEach(layer);
    warm.disconnect();
  }
},{rootMargin:'200px'});
warm.observe($('#engineering'));
let open=false,frame=3,animation=0;
const toggle=$('#doors');
function state(value){
  open=value;
  toggle.setAttribute('aria-pressed',String(open));
  toggle.firstChild.nodeValue=(open?'Close':'Open')+' doors, hood and liftback ';
}
function part(n){
  animation++;
  all('[data-part]').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===n)));
  $('#detail').textContent=descriptions[n];
  $('#layercount').textContent='0'+(n+1)+' / 04';
  $('#cut').alt=names[n];
  $('#cut').src=layer(n).src;
  frame=3;
  state(false);
}
all('[data-part]').forEach(b=>b.onclick=()=>part(+b.dataset.part));
toggle.onclick=async()=>{
  if(!$('[data-part="3"][aria-pressed="true"]'))part(3);
  state(!open);
  if($("#cut").getBoundingClientRect().top<0) $("#cut").scrollIntoView({block:"center"});
  const id=++animation,goal=open?27:3;
  $('#cut').alt=names[open?4:3];
  const frames=Array.from({length:25},(_,i)=>layer(i+3));
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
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
