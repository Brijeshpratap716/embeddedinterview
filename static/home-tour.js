
(()=>{
const q=s=>document.querySelector(s), slides=[...document.querySelectorAll('.slide')], dots=[...document.querySelectorAll('.steps button')], modal=q('#viewer');
const captions=['Answer by voice or text and get follow-up questions.','See your scores, feedback and a seven-day study plan.','Check your C/C++ solution and review suggested fixes.'];
let pos=0, paused=matchMedia('(prefers-reduced-motion: reduce)').matches, timer;
function schedule(){clearTimeout(timer);if(!paused&&!modal.open&&!document.hidden)timer=setTimeout(()=>go(pos+1),3000)}
function go(n){pos=(n+3)%3;slides.forEach((s,i)=>{s.classList.toggle('active',i===pos);s.setAttribute('aria-hidden',i!==pos);dots[i].setAttribute('aria-pressed',i===pos)});q('#tourTitle').textContent=dots[pos].getAttribute("aria-label");q('#tourText').textContent=captions[pos];q('#count').textContent='0'+(pos+1)+' / 03';schedule()}
function update(){q('#pause').textContent=paused?'▶':'Ⅱ';q('#pause').ariaLabel=paused?'Play slideshow':'Pause slideshow';schedule()}
q('#pause').onclick=()=>{paused=!paused;update()};q('#back').onclick=()=>go(pos-1);q('#forward').onclick=()=>go(pos+1);dots.forEach((b,i)=>b.onclick=()=>go(i));
for(const i of [0,2])q('#zoom').children[i].append(slides[i].firstElementChild.cloneNode());
q('.pictures').onclick=q('#expand').onclick=()=>{[...q('#zoom').children].forEach((el,i)=>el.hidden=i!==pos);q('.viewTop strong').textContent=q('#tourTitle').textContent;modal.showModal();q('#zoom').scrollTop=0;schedule()};
q('#zoom').onclick=e=>{if(e.target.tagName==='IMG')e.target.parentElement.classList.toggle('large')};
q('#closeView').onclick=()=>modal.close();modal.onclose=schedule;modal.onclick=e=>{if(e.target===modal)modal.close()};
document.addEventListener('visibilitychange',schedule);go(0);update();
})();
