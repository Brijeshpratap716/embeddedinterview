// Exercise the actual browser test-case renderer, instrumentation and result parser.
const fs = require("fs");
const vm = require("vm");
const assert = require("assert");
const app = fs.readFileSync("static/app.js", "utf8");
const start = app.indexOf("    var caseNodes;");
const end = app.indexOf("    function position()", start);
assert(start >= 0 && end > start, "Unable to find test-case functions");

// Test the independent solution selector against the production JS functions.
const selectorStart = app.indexOf("    function restoreSolutionLanguage(next)");
const selectorEnd = app.indexOf("    var configs", selectorStart);
assert(selectorStart >= 0 && selectorEnd > selectorStart, "Missing solution language controls");
const selectorElements = {
  "#solutionLang": {value:"c"}, "#solution-c": {hidden:false},
  "#solution-cpp": {hidden:true}, "#solsrc": {value:"C source"},
  "#solsrc-cpp": {value:"C++ source"}
};
const selectorCtx = {
  solutionLanguage:"c", language:"c", solutionSelect:selectorElements["#solutionLang"],
  $:id=>selectorElements[id]
};
vm.createContext(selectorCtx);
vm.runInContext(app.slice(selectorStart, selectorEnd),selectorCtx);
selectorCtx.restoreSolutionLanguage("cpp");
assert.equal(selectorCtx.selectedSolution(),"C++ source");
assert.equal(selectorCtx.language,"c","Solution selection must not alter editor language");
assert(selectorElements["#solution-c"].hidden && !selectorElements["#solution-cpp"].hidden);
selectorCtx.restoreSolutionLanguage("c");
assert.equal(selectorCtx.selectedSolution(),"C source");
assert(!selectorElements["#solution-c"].hidden && selectorElements["#solution-cpp"].hidden);

const inputs = JSON.parse(fs.readFileSync(0, "utf8"));
function el() {
  return {hidden:false, textContent:"", className:"", children:[],
    append(...children) { this.children.push(...children); }};
}
const results = inputs.map(({slug, lang, tests, stdout}) => {
  const panel = el(), count = el(), note = el();
  const ctx = {language:lang, source:()=>tests,
    document:{createElement:el},
    $:id=>({"#testCases":panel,"#testCount":count,"#hiddenCaseNote":note}[id])};
  vm.createContext(ctx);
  vm.runInContext(app.slice(start,end),ctx);
  ctx.renderCases();
  const cases = Object.entries(ctx.caseNodes);
  assert(cases.length >= 4, slug + ": missing hidden cases");
  assert.equal(cases.filter(([,c])=>!c.card.hidden).length,3,slug+": initial visibility");
  const synthetic = cases.map(([line])=>"EI_RESULT "+line+" 1 0").join("\n");
  ctx.readCaseResults(synthetic);
  assert(cases.every(([,c])=>c.card.hidden===!c.isPublic && !c.failed),slug+": successful hidden tests exposed");
  const hiddenLine = cases[3][0];
  ctx.setCaseState("Running");
  ctx.readCaseResults("FAIL line "+hiddenLine+": synthetic failure\nEI_RESULT "+hiddenLine+" 0 1");
  assert(!cases[3][1].card.hidden && cases[3][1].failed,slug+": hidden failure not revealed");
  assert(cases.slice(4).every(([,c])=>c.card.hidden),slug+": unrelated hidden case exposed");
  ctx.setCaseState("Not run");
  assert(cases.every(([,c])=>c.card.hidden===!c.isPublic && !c.failed),slug+": reset failed");
  if (stdout !== undefined) {
    ctx.readCaseResults(stdout);
    assert(cases.every(([,c])=>c.status.textContent.startsWith("Passed") && c.card.hidden===!c.isPublic),slug+": actual output missing checks or incorrect visibility");
  }
  return {instrumented:ctx.instrument(tests,{}), lines:cases.map(([line])=>Number(line))};
});
process.stdout.write(JSON.stringify(results));
