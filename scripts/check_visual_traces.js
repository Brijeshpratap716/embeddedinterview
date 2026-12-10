// Exercise the production animation controller against every authored trace length.
const assert = require("assert");
const fs = require("fs");
const vm = require("vm");
const traces = JSON.parse(fs.readFileSync("content/visual_traces.json","utf8"));
const app = fs.readFileSync("static/app.js","utf8");
const begin = app.indexOf("  function mountDryRun(player)");
const end = app.indexOf('  $$(".dr-player").forEach(mountDryRun);',begin);
assert(begin >= 0 && end > begin, "Missing animation controller");
let count = 0, frameCount = 0;
function element() {
  return {
    hidden:false, disabled:false, textContent:"", attrs:{}, handlers:{},
    setAttribute(name,value) {this.attrs[name]=value;},
    addEventListener(name,fn) {this.handlers[name]=fn;},
    click() {if(!this.disabled && this.handlers.click) this.handlers.click();},
    getClientRects() {return this.hidden ? [] : [{}];}
  };
}
for(const [slug,states] of Object.entries(traces)) {
  const frames=states.map(element), dots=states.map(element), counter=element();
  const prev=element(),next=element(),play=element(),restart=element(),player=element(),doc=element();
  const selectors={".dr-counter":counter,'[data-dr-action="prev"]':prev,
    '[data-dr-action="next"]':next,'[data-dr-action="play"]':play,'[data-dr-action="restart"]':restart};
  let tick=null;
  const ctx={
    document:doc,window:{matchMedia:()=>({matches:true})},
    $:q=>selectors[q], $$:q=>q===".dr-frame"?frames:q===".dr-dot"?dots:[],
    setInterval:fn=>{tick=fn;return 1;},clearInterval:()=>{tick=null;}
  };
  vm.createContext(ctx);
  vm.runInContext(app.slice(begin,end),ctx);
  ctx.mountDryRun(player);
  function check(i) {
    assert.equal(counter.textContent,"Step "+(i+1)+" of "+frames.length,slug);
    assert(frames.every((f,j)=>f.hidden===(i!==j)),slug+": wrong frame");
    assert(dots.every((d,j)=>d.attrs["aria-current"]===(i===j?"step":"false")),slug+": wrong step indicator");
    assert.equal(prev.disabled,i===0,slug+": previous");
    assert.equal(next.disabled,i===frames.length-1,slug+": next");
  }
  check(0);
  for(let i=1;i<frames.length;i++){next.click();check(i);}
  for(let i=frames.length-2;i>=0;i--){prev.click();check(i);}
  dots.at(-1).click();check(frames.length-1);
  play.click();check(0);assert(tick,slug+": autoplay not started");
  tick();check(1);
  play.click();assert(!tick,slug+": pause failed");check(1);
  restart.click();check(0);
  play.click();while(tick)tick();check(frames.length-1);
  restart.click();check(0);
  play.click();doc.hidden=true;doc.handlers.visibilitychange();assert(!tick,slug+": hidden tab did not pause");
  doc.hidden=false;
  player.handlers.keydown({key:"ArrowRight",preventDefault(){}});check(1);
  player.handlers.keydown({key:"Home",preventDefault(){}});check(0);
  count++;frameCount+=frames.length;
}
assert.equal(count,Object.keys(traces).length);
console.log(count+" visual dry-run controllers passed navigation, autoplay, pause, reset, visibility and keyboard tests ("+frameCount+" authored frames).");
