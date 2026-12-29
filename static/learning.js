(() => {
"use strict";
const account=window.eiAccount, hub=document.getElementById("learnHub"), dash=document.getElementById("studyData");
const api=document.getElementById("accountBtn").dataset.api.replace(/\/$/,"");
const scope=()=>account.studyScope(), key=k=>"ei-study:"+scope()+":"+k;
const read=(k,defaultValue=[])=>{try{return JSON.parse(localStorage.getItem(key(k)))??defaultValue}catch{return defaultValue}};
const el=(tag,text,cls)=>{const n=document.createElement(tag); if(text!=null)n.textContent=text;if(cls)n.className=cls;return n};
const add=(root,tag,text,cls)=>root.appendChild(el(tag,text,cls));
function button(root,text,fn){const b=add(root,"button",text);b.type="button";b.onclick=fn;return b}
function link(root,text,path){const a=add(root,"a",text);a.href="../"+path;return a}
const label=dash?{coding:"Coding",theory:"Theory",forum:"Forum"}:{coding:"Coding",forum:"Forum"};
const page=location.pathname.split("/").filter(Boolean)[0];
const category=page==="problems"?"coding":page;
const panel=(root,title)=>{const p=add(root,"section",null,"lp-panel");add(p,"h2",title);return p};
const pct=(n,total)=>n>0 && n*100<total ? "<1" : total ? Math.floor(100*n/total) : 0;
const meter=(root,n,total,title)=>{const m=add(root,"progress");m.max=total||1;m.value=n;m.setAttribute("aria-label",title)};
let groups=[],remote=null,active=label[category]?category:"coding",request=0;
const paths=[
 ["C / C++","C and C++ foundations","c-programming cpp-embedded embedded-c",["Bit Manipulation"]],
 ["Memory","Pointers, memory and bits","pointers-memory bit-manipulation coding-memory-strings",["Pointers & Memory Management","Strings"]],
 ["Algorithms","Data structures and algorithms","arrays-strings data-structures coding-sorting-arrays coding-lists-stacks-queues",["Arrays, Sorting & Searching","Linked Lists","Stacks & Queues","Trees, Heaps & Caches"]],
 ["ARM","Microcontrollers, ARM and boot","microcontrollers-arm arm-architecture",["Startup & Boot"]],
 ["Hardware","Electronics and signals","electronics-hardware",["Signal Processing"]],
 ["Drivers","Peripherals and communication","communication-protocols coding-embedded-drivers",["Drivers & Peripherals","Protocols & Parsing","Ring Buffers"]],
 ["OS","Operating systems","operating-systems",[]],
 ["RTOS","RTOS and concurrency","rtos coding-concurrency",["Concurrency & RTOS"]],
 ["Linux","Embedded Linux, BSP and drivers","embedded-linux linux-device-drivers linux-system-programming display-driver",[]],
 ["Systems","Virtualization and systems","virtualization coding-systems",["Virtualization & Systems Programming"]],
 ["Debug","Debugging and testing","debugging-testing",[]],
 ["Automotive","Automotive software","automotive",[]],
 ["Aerospace","Aerospace and defence","aerospace-defence",[]],
 ["AI","Embedded AI","embedded-ai",[]],
 ["Reading","Technical articles","",[]]
];
const route=id=>id.startsWith("p/")?"problems/"+id.slice(2)+"/":id.startsWith("article/")?"articles/"+id.slice(8)+"/":"topics/"+id+"/";
function catalog(){
  const steps=paths.map(([short,name,topics,coding])=>({short,name,topics:topics.split(" "),coding,groups:[]}));
  for(const g of groups){
    if(!g.items.length)continue;
    const step=steps.find(s=>g.type==="Coding"?s.coding.includes(g.name):g.type==="Reading"?s.short==="Reading":s.topics.includes(g.items[0][0].split("/")[0]));
    if(step)step.groups.push(g);
    else steps.push({short:g.name,name:g.name,groups:[g],coding:[],topics:[]});
  }
  return steps.filter(s=>s.groups.length);
}
let expandedTopic=null;
function learning(root,state){
  const steps=catalog(), saved=read("path",null);
  let selected=steps.filter(s=>!saved||saved.includes(s.short));
  if(!selected.length)selected=steps;
  const included=selected.flatMap(s=>s.groups);
  window.studySelection=new Set(included.map(g=>g.items[0][0]));
  document.dispatchEvent(new Event("ei:plan"));
  const box=panel(root,"Learning path"),all=included.flatMap(g=>g.items);
  const count=items=>items.filter(([id])=>state.done[id]).length;
  const header=add(box,"div",null,"lp-line");
  const n=count(all), current=selected.findIndex(s=>s.groups.some(g=>count(g.items)<g.items.length));
  add(header,"strong",pct(n,all.length)+"% covered · "+n+" / "+all.length+" · "+(current<0?"Complete":"Step "+(current+1)+" of "+selected.length));
  const customize=add(box,"details",null,"lp-custom");
  add(customize,"summary","Customize roadmap");
  add(customize,"p","Choose any combination. Your progress is kept when you remove a step. This plan is saved in this browser.");
  const choices=add(customize,"div",null,"lp-choices");
  const checks=steps.map(s=>{
    const l=add(choices,"label"), c=add(l,"input");c.type="checkbox";c.checked=selected.includes(s);l.append(" "+s.name);return c;
  });
  const actions=add(customize,"div",null,"lp-actions");
  for(const preset of ["All","Linux","RTOS","Linux + RTOS"]){
    button(actions,preset,()=>checks.forEach((c,i)=>{c.checked=preset==="All"||["C / C++","Memory","Algorithms","ARM","Drivers","OS","Debug"].includes(steps[i].short)||preset.split(" + ").includes(steps[i].short)}));
  }
  const warning=add(customize,"p");warning.setAttribute("role","status");
  button(customize,"Save roadmap",()=>{
    const chosen=steps.filter((s,i)=>checks[i].checked).map(s=>s.short);
    if(!chosen.length){warning.textContent="Choose at least one step.";return}
    try{localStorage.setItem(key("path"),JSON.stringify(chosen))}catch{warning.textContent="Enable browser storage to save your plan.";return}
    render();
  });
  add(box,"p","Green = complete · Yellow = in progress or all ★★★ problems solved · Unfilled = not started.");
  const track=add(box,"div",null,"lp-track"),list=add(box,"div",null,"lp-list");
  if(dash && !selected.some(s=>s.short===expandedTopic))expandedTopic=null;
  function showTopic(name,row,point){
    expandedTopic=name;
    for(const btn of track.children)btn.setAttribute("aria-expanded",String(btn===point));
    list.replaceChildren();
    list.style.display=name?"":"none";
    if(name){row.open=true;list.append(row)}
  }
  if(dash)list.style.display="none";
  selected.forEach((s,i)=>{
    const items=s.groups.flatMap(g=>g.items), stars=items.filter(x=>x[3]===3);
    const done=count(items), priority=stars.length && count(stars)===stars.length;
    const color=done===items.length?"finished":(done||priority)?"partial":"";
    const row=el("details",null,color);
    const head=add(row,"summary"), point=button(track,"",()=>{
      if(!dash){row.open=true;row.scrollIntoView({block:"start"});return}
      if(expandedTopic===s.short){showTopic(null);return}
      showTopic(s.short,row,point);
      head.scrollIntoView({block:"nearest"});
    });
    if(dash){
      point.setAttribute("aria-expanded","false");
      if(expandedTopic===s.short)showTopic(s.short,row,point);
      head.onclick=e=>{e.preventDefault();showTopic(null);point.focus()};
    }else{
      list.append(row);row.open=i===current;
    }
    point.className=color;
    add(point,"b",String(i+1));add(point,"span",s.short);add(point,"small",pct(done,items.length)+"%");
    add(head,"strong",(i+1)+". "+s.name);
    add(head,"span",done+" / "+items.length+" · "+pct(done,items.length)+"%"+(done===items.length?" ✓":priority?" · ★★★ done":""));
    meter(head,done,items.length,s.name);
    for(const g of s.groups){
      const sub=add(row,"div",null,"lp-line"), next=g.items.find(x=>!state.done[x[0]])||g.items[0], high=g.items.filter(x=>x[3]===3);
      link(sub,g.name+" →",route(next[0]));
      const t=count(g.items);
      add(sub,"span",g.type+" · "+t+"/"+g.items.length+" · "+pct(t,g.items.length)+"%"+(high.length?" · ★★★ "+count(high)+"/"+high.length:""));
      sub.classList.toggle("finished",t===g.items.length);
      sub.classList.toggle("partial",t>0&&t<g.items.length);
    }
  });
}
let historyPage=0;
function achievements(root,state){
  const columns=add(root,"div",null,"lp-columns"),level=panel(columns,"Level & achievements"),heat=panel(columns,"Activity");
  const items=groups.flatMap(g=>g.items), passed=items.filter(x=>state.done[x[0]]);
  const coding=passed.filter(x=>x[0].startsWith("p/")).length;
  const xp=passed.length*5+coding*10+(state.best||0)*5, tier=Math.floor(xp/200);
  const ranks=["Intern","Junior engineer","Firmware engineer","Senior engineer","Tech lead","Architect"];
  add(level,"strong","Level "+(tier+1)+" · "+ranks[Math.min(5,Math.floor(tier/3))]+" · "+xp+" XP");
  meter(level,xp%200,200,"Level progress");
  add(level,"p",(xp%200)+" / 200 XP toward next level. Earn 5 per question or article, 15 per coding problem and 5 per best quiz point.");
  const badges=add(level,"div",null,"lp-actions");
  for(const [name,earned,hint] of [["First bit",passed.length,"Complete one item"],["Hello C",coding,"Solve a problem"],["Deep dive",passed.length>=50,"Complete 50 items"],["Full marks",state.best===10,"Score 10/10"],["Topic master",groups.some(g=>g.items.length&&g.items.every(x=>state.done[x[0]])),"Complete a topic"]]){
    const badge=add(badges,"span",(earned?"✓ ":"○ ")+name,earned?"earned":"");badge.title=hint;
  }
  const dates={...(state.activity||{})};
  if (!state.activity) {
    const days=new Map();
    function note(day,item){
      if(!days.has(day))days.set(day,new Set());
      days.get(day).add(item);
    }
    for(const [item,day] of Object.entries(state.dates||{}))note(day,item);
    if(scope()==="guest"){
      try {
        for(const [day,items] of Object.entries(JSON.parse(localStorage.getItem("ei-practice-days")||"{}")))
          for(const item of items)note(day,item);
      }catch{}
    }
    days.forEach((items,day)=>{dates[day]=items.size});
  }
  for(const entry of read("forum"))dates[entry.day]=(dates[entry.day]||0)+1;
  const now=new Date(),utc=Date.UTC(now.getUTCFullYear(),now.getUTCMonth(),now.getUTCDate());
  const end=historyPage?utc-(176+(now.getUTCDay()+6)%7+(historyPage-1)*182)*86400000:utc;
  const first=historyPage?181:175+(now.getUTCDay()+6)%7;
  const start=end-first*86400000;
  const control=add(heat,"div",null,"lp-heat-footer");
  function move(delta){historyPage+=delta;render()}
  const older=button(control,"← Earlier",()=>move(1));
  older.disabled=!Object.keys(dates).some(day=>Date.parse(day)<start);
  add(control,"small",new Date(start).toISOString().slice(0,10)+" – "+new Date(end).toISOString().slice(0,10));
  button(control,"Later →",()=>move(-1)).disabled=historyPage===0;
  const grid=add(heat,"div",null,"lp-heat");
  const today=end;
  let total=0,days=0;
  for(let i=first;i>=0;i--){
    const date=new Date(today-i*86400000),d=date.toISOString().slice(0,10),v=dates[d]||0;
    const cell=add(grid,"span",null,"l"+(v>=7?4:v>=4?3:v>=2?2:v?1:0));
    cell.title=d+" · "+v+(v===1?" activity":" activities");cell.setAttribute("aria-label",cell.title);
    if(!historyPage && i===0)cell.classList.add("today");
    if(v)cell.onclick=()=>{summary.textContent=cell.title};
    if(v)days++;total+=v;
  }
  const legend=add(heat,"div",null,"lp-legend");
  for(const offset of [175,140,105,70,35,0])add(legend,"small",new Date(today-offset*86400000).toLocaleDateString("en",{month:"short",day:"numeric",timeZone:"UTC"}));
  const footer=add(heat,"div",null,"lp-heat-footer");
  add(footer,"strong",days+" active days · "+total+" activities");
  const scale=add(footer,"div",null,"lp-scale");
  add(scale,"small","Less");
  ["0","1","2–3","4–6","7+"].forEach((v,i)=>{const box=add(scale,"span",null,"l"+i);box.title=v+" activities";});
  add(scale,"small","More");
  const summary=add(heat,"p","26 weeks · UTC · First completions, distinct coding problems tested each day, quiz days and local forum submissions. Undated history is excluded.");
  summary.setAttribute("aria-live","polite");
  const missing=passed.filter(([id])=>!state.dates?.[id]&&!state.reviewDates?.[id]).length;
  if(missing)add(heat,"p",missing+" earlier "+(missing===1?"completion has":"completions have")+" no saved date. These still count toward progress.");
}

function records(root,state){
  const box=panel(root,"My records");
  for(const type of ["Theory","Coding","Reading"]){
    const entries=groups.filter(g=>g.type===type).flatMap(g=>g.items).filter(x=>state.done[x[0]]);
    const section=add(box,"details"),summary=add(section,"summary",type+" · "+entries.length+" completed");
    const list=add(section,"div",null,"lp-scroll");
    entries.forEach(([id,title])=>{
      const total=remote?.personal?.[id];
      const extra=type==="Coding"&&remote?.ranked?(total==null?" · Run tests to score":" · "+(total/10).toFixed(1)+"/10 AI pts"):"";
      const row=add(list,"div",null,"lp-line");
      link(row,title+extra,route(id));
      const day=state.dates?.[id], reviewed=state.reviewDates?.[id];
      add(row,"small",day||(reviewed?"Passing review · "+reviewed:"Date unavailable"),day||reviewed?"lp-date":"muted");
    });
    if(!entries.length)add(list,"p","No completions yet.");
  }
  if(account.token()){
    const history=add(box,"details");
    add(history,"summary","AI code reviews · latest 50");
    const feed=add(history,"div",null,"lp-scroll");
    history.ontoggle=async()=>{
      if(!history.open||feed.childElementCount)return;
      const who=scope();
      feed.textContent="Loading reviews…";
      try{
        const res=await fetch(api+"/code/history",{headers:{Authorization:"Bearer "+account.token()}});
        if(!res.ok)throw Error();
        const data=await res.json();
        if(who!==scope())return;
        feed.textContent=data.items.length?"":"No saved reviews.";
        data.items.forEach(r=>add(feed,"p",r.title+" · "+r.language+" · "+r.total+"/100"));
      }catch{feed.textContent="Could not load reviews. Close and reopen to retry."}
    };
  }
  const posts=add(box,"details"), mine=read("forum"), known=new Set(mine.map(m=>m.ref));
  const ids=(remote?.posts||[]).filter(ref=>!known.has(ref));
  add(posts,"summary","My forum posts and replies · "+(mine.length+ids.length));
  const list=add(posts,"div",null,"lp-scroll");
  function show(ref,title){
    const post=remote?.published?.[ref];
    if(post)link(list,title||post[1],"forum/"+post[0]+"/");
    else add(list,"p",title||"Published discussion");
  }
  mine.forEach(m=>show(m.ref,m.day+" · "+(m.name||"Anonymous")+" · "+m.title));
  ids.forEach(id=>show(id));
  add(list,"p","Anonymous submissions and replies are listed on this browser only. Older anonymous posts cannot be linked to an account.");
  link(list,"Visit the forum →","forum/");
  const reading=add(box,"details");add(reading,"summary","Article reading list");
  groups.filter(g=>g.type==="Reading").flatMap(g=>g.items).forEach(([id,title])=>link(reading,(state.done[id]?"✓ ":"○ ")+title,route(id)));
}
async function post(path,payload){
  const token=account.token(),headers={"Content-Type":"application/json"};
  if(token)headers.Authorization="Bearer "+token;
  const res=await fetch(api+"/study/"+path,{method:"POST",headers,body:JSON.stringify(payload)});
  const result=await res.json();
  if(!res.ok)throw Error(result.detail||"Rankings temporarily unavailable.");
  return result;
}
const rankings=el("div",null,"lp-rankings");
function codingTable(box,entries){
  const table=add(box,"table",null,"lp-coding-board");
  table.setAttribute("aria-label","Coding leaderboard");
  const header=add(add(table,"thead"),"tr");
  for(const title of ["Rank","Contributor","Solved","AI pts","AI Score"]){
    add(header,"th",title).scope="col";
  }
  const body=add(table,"tbody");
  for(const r of entries){
    const row=add(body,"tr",null,r.name===remote.alias?"finished":"");
    add(row,"td","#"+r.rank);
    add(row,"th",r.name).scope="row";
    add(row,"td",r.score);
    add(row,"td",Number(r.ai||0).toFixed(1));
    add(row,"td",(r.graded||0)+"/"+r.score);
  }
}
function board(){
  rankings.replaceChildren();
  const box=panel(rankings,"Top 20 contributors"),tabs=add(box,"div",null,"lp-actions");
  Object.keys(label).forEach(k=>{
    const b=button(tabs,label[k],()=>{active=k;board()});b.setAttribute("aria-pressed",String(active===k));
  });
  add(box,"p",{coding:"Most problems solved first. Ties use the sum of each solved problem’s best passing AI score ÷ 10. Unscored problems add no AI points",theory:"Distinct theory questions marked complete across all topics",forum:"Published named discussion posts, excluding replies"}[active]+" · Equal scores share a rank.");
  const data=remote?.boards?.[active];
  if(!data){
    add(box,"p",remote?.error||"Loading rankings…");
    if(remote?.error)button(box,"Retry",fetchBoard);
    return;
  }
  const aiLine=row=>active==="coding"?" · "+Number(row.ai||0).toFixed(1)+" AI pts · "+(row.graded||0)+"/"+row.score+" scored":"";
  add(box,"p",(data.participants??data.top.length)+" ranked users · Each player gets a random nickname and can change it anytime.");
  if(account.token()){
    const rank="Your rank "+(data.rank?"#"+data.rank:"—");
    const details=active==="theory"?"":" · "+data.score+(active==="coding"?" solved":" posts")+aiLine(data);
    add(box,"strong",rank+details);
  }
  if(!data.top.length)add(box,"p","No eligible recorded contributions yet.");
  else if(active==="coding")codingTable(box,data.top);
  else data.top.forEach(r=>{
    const row=add(box,"div",null,"lp-line"+(r.name===remote.alias?" finished":""));
    add(row,"b","#"+r.rank+"  "+r.name);
    if(active==="forum")add(row,"strong",r.score);
  });
  if(!account.token())button(box,"Sign in to see your rank",()=>account.open());
  else {
    const form=add(box,"form",null,"lp-actions"),name=add(form,"input");
    name.autocomplete="off";name.required=true;name.placeholder="Choose a display name";name.value=remote.alias;
    name.setAttribute("aria-label","Leaderboard display name");
    const save=add(form,"button",remote.alias?"Update name":"Publish name");
    save.type="submit";
    if(!remote.ranked){
      button(form,"Publish name & enable AI",()=>submit(true));
    }
    add(box,"p","Your nickname is public on the leaderboards. Automatic AI scoring sends passing code to OpenAI after Run tests. Only enable it for code you can share.");
    if(!dash && !remote.hidden)add(box,"p","Choose Hide my rankings to leave and remove your name.");
    const msg=add(box,"p","");
    msg.setAttribute("role","status");
    const owner=scope();
    async function update(alias,autoScore=false){
      if(owner!==scope())return;
      try{await post("profile",{alias,autoScore});await fetchBoard()}catch(e){msg.textContent=e.message}
    }
    function submit(ai){
      if(!name.value.trim()){msg.textContent="Enter a display name first.";return}
      update(name.value.trim(),ai);
    }
    form.onsubmit=e=>{e.preventDefault();submit(false)};
    if(!dash && !remote.hidden)button(form,"Hide my rankings",()=>update(""));
  }
}
async function fetchBoard(){
  const seq=++request,who=scope();
  try{
    const result=await post(dash?"rankings?dashboard=true":"rankings",{});
    if(seq!==request||scope()!==who)return;
    remote=result;
  }catch(e){if(seq!==request||scope()!==who)return;remote={error:"Could not load rankings. Try again shortly."}}
  board();if(dash)renderRecords();
}
let shelf;
function renderRecords(){
  if(!shelf)return;
  shelf.replaceChildren();records(shelf,account.studySnapshot());
}
function render(){
  if(!hub||!groups.length)return;
  const state=account.studySnapshot();
  hub.replaceChildren();
  if(dash)achievements(hub,state);
  learning(hub,state);
  if(dash){
    shelf=add(hub,"div");renderRecords();hub.append(rankings);
  }
}
if(hub){
  if(dash){groups=JSON.parse(dash.textContent);render()}
  else fetch("../static/learning-path.json").then(r=>r.json()).then(data=>{groups=data;render()}).catch(()=>link(hub,"View your custom path →","dashboard/"));
}else{
  const wrap=el("details",null,"wrap lp-public");
  add(wrap,"summary","Top 20 · "+label[active]+" rankings");
  wrap.append(rankings);
  document.querySelector("main .pagehead").after(wrap);
  wrap.ontoggle=()=>{if(wrap.open&&!remote)fetchBoard()};
}
if(dash){board();fetchBoard()}
document.addEventListener("ei:account",()=>{
  ++request;expandedTopic=null;historyPage=0;remote=null;render();board();
  if(dash||rankings.parentNode?.open)fetchBoard();
});
document.addEventListener("ei:progress",()=>{render();if(dash||rankings.parentNode?.open)fetchBoard()});
window.addEventListener("storage",e=>{if(e.key===key("path")||e.key==="ei-done")render()});
})();
