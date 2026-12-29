// Exercise the actual grouped bank filter with every topic and star rating.
const fs = require("fs"), vm = require("vm"), assert = require("assert");
const app = fs.readFileSync("static/app.js","utf8");
const src = fs.readFileSync("content/problems.src","utf8");
const data = src.split(/^@@@ /m).slice(1).map(b => {
  const head = b.split("\n## ")[0];
  const get = k => head.match(new RegExp("^"+k+": (.*)$","m"))[1];
  const category = get("category");
  return {id:"p/"+head.split("\n")[0], d:get("difficulty"), priority:get("priority"),
    t:category.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,""), title:get("title")};
});
const begin = app.indexOf("  function mountBank(bank)");
const end = app.indexOf('  var bank = $("#bank");',begin);
assert(begin>=0 && end>begin);
function el() {
  return {value:"",checked:false,hidden:false,textContent:"",handlers:{},classes:new Set(),
    addEventListener(k,f){this.handlers[k]=f;},
    classList:null};
}
function run(practice, search="") {
  const rows=(practice?data:data.slice(0,12)).map(d=>{
    let r=el();r.dataset=d;r.textContent=d.title;r.link={href:d.id,textContent:d.title};r.serial=el();
    r.classList={toggle:(k,v)=>v?r.classes.add(k):r.classes.delete(k),contains:k=>r.classes.has(k)};
    return r;
  });
  const groups=practice?[...new Set(rows.map(r=>r.dataset.t))].map(t=>({items:rows.filter(r=>r.dataset.t===t),count:el(),hidden:false})):[]; 
  const ids=["#bankQ","#bankT","#bankD","#bankTodo","#bankCount"];
  if(practice)ids.push("#bankP","#bankReset","#practiceProgress","#practiceSolved","#practiceE","#practiceM","#practiceH","#practiceEmpty","#continuePractice");
  const map=Object.fromEntries(ids.map(id=>[id,el()]));
  map["#bankT"].options=[{value:""},...[...new Set(data.map(d=>d.t))].map(value=>({value}))];
  const buttons=practice?map["#bankT"].options.map(o=>Object.assign(el(),{
    dataset:{bankTopic:o.value},setAttribute(k,v){this[k]=v;}
  })):[];
  const solved=new Set([rows[0].dataset.id,rows[5].dataset.id]);
  const ctx={location:{search},URLSearchParams,isDone:id=>solved.has(id),
    $:(q,node)=>q==="a"?node.link:q===".n"?node.serial:q==="[data-group-count]"?node.count:map[q],
    $$:(q,node)=>q===".practice-topics [data-bank-topic]"?buttons:q==="tbody tr[data-id]"?rows:q==="tbody[data-practice-topic]"?groups:q==="tr[data-id]"?node.items:[]};
  vm.createContext(ctx);vm.runInContext(app.slice(begin,end),ctx);
  const apply=ctx.mountBank({getBoundingClientRect:()=>({top:100})});
  function check() {
    apply();
    const val=k=>map[k]?.value||"";
    for(const button of buttons)assert.equal(button["aria-pressed"],String(button.dataset.bankTopic===val("#bankT")));
    const expected=rows.filter(r=>(!val("#bankQ")||r.textContent.toLowerCase().includes(val("#bankQ").toLowerCase().trim()))&&(!val("#bankT")||r.dataset.t===val("#bankT"))&&(!val("#bankD")||r.dataset.d===val("#bankD"))&&(!val("#bankP")||r.dataset.priority===val("#bankP"))&&(!map["#bankTodo"].checked||!solved.has(r.dataset.id)));
    assert.deepEqual(rows.filter(r=>!r.classes.has("hidden")),expected);
    if(practice) assert.deepEqual(expected.map(r=>r.serial.textContent),expected.map((r,i)=>String(i+1)), "Visible serial numbers must be contiguous");
    assert.equal(map["#bankCount"].textContent,expected.length+" shown · 2 / "+rows.length+" done");
    for(const g of groups){const n=g.items.filter(r=>expected.includes(r)).length;assert.equal(g.hidden,!n);assert.equal(g.count.textContent,n===g.items.length?n+" questions":n+" / "+g.items.length+" questions");}
    if(practice){assert.equal(map["#practiceProgress"].value,2);assert.equal(map["#practiceEmpty"].hidden,!!expected.length);assert.equal(map["#continuePractice"].hidden,!expected.length);}
  }
  check();
  if(practice){
    for(const button of buttons){button.handlers.click();assert.equal(map["#bankT"].value,button.dataset.bankTopic);check();}
    for(const t of ["",...new Set(data.map(d=>d.t))])for(const p of ["","1","2","3"])for(const d of ["","E","M","H"]){
      map["#bankT"].value=t;map["#bankP"].value=p;map["#bankD"].value=d;check();
      map["#bankTodo"].checked=true;check();map["#bankTodo"].checked=false;
    }
    map["#bankQ"].value="nonexistent-problem";check();
    map["#bankReset"].handlers.click();check();
    assert.equal(map["#bankP"].value,"");assert.equal(map["#bankT"].value,"");assert.equal(map["#bankQ"].value,"");
  } else {map["#bankQ"].value="bit";check();map["#bankD"].value="M";check();}
}
run(true);run(true,"?topic=linked-lists&priority=3");run(false);
console.log(data.length+" coding problems: combined topic, star, difficulty, search and hide-solved filters passed; theory bank remains compatible.");
