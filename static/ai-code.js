(() => {
  "use strict";
  const panel=document.getElementById("ai-code-panel");
  if(!panel)return;
  const $=id=>document.getElementById(id);
  const api=panel.dataset.api.replace(/\/$/,"");
  const btn=$("ai-code-submit"), form=$("ai-code-form"), status=$("ai-code-status"), output=$("ai-code-result");
  let test=null;
  document.addEventListener("ei:tests-complete",e=>{test=e.detail;});
  $("code").addEventListener("input",()=>{if(!output.hidden)status.textContent="Code changed. The review below is for your previous submission.";});
  $("codeLang").addEventListener("change",()=>{if(!output.hidden)status.textContent="Language changed. The review below is for your previous submission.";});
  const tab=document.querySelector('[data-tab="t-ai"]');
  function showTab(){tab?.click();}
  $("ai-code-open").addEventListener("click",showTab);
  if(!/^https:\/\//.test(api)){status.textContent="AI evaluation is not enabled yet. Run tests is still available.";return;}
  fetch(api+"/health",{cache:"no-store"}).then(r=>r.ok?r.json():{}).then(j=>{if(j.ready){btn.disabled=false;status.textContent="Private beta: run tests first, then request AI feedback.";}}).catch(()=>{status.textContent="AI evaluation is unavailable.";});
  form.addEventListener("submit",async e=>{
    e.preventDefault();
    if(btn.disabled)return;
    const code=$("code").value, language=$("codeLang").value;
    const reference=$("solsrc"+(language==="cpp"?"-cpp":"")).value;
    const observation=test&&test.code===code&&test.language===language?test.status+"\n"+test.output:"No test run recorded for this exact code and language.";
    btn.disabled=true;output.hidden=true;status.textContent="Evaluating your submission…";
    try{
      const response=await fetch(api+"/code/evaluate",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({invite:$("ai-code-invite").value,consent:$("ai-code-consent").checked,problem:$("t-problem").textContent.trim().slice(0,12000),code,language,reference:reference.slice(0,16000),test_observation:observation.slice(0,4000)})});
      const review=await response.json();
      if(!response.ok)throw Error(typeof review.detail==="string"?review.detail:"Evaluation failed.");
      $("ai-code-total").textContent=review.total+"/100";
      for(const k of ["correctness","complexity","edge_cases","code_quality"]){
        $("ai-bar-"+k).value=review[k];$("ai-val-"+k).textContent=review[k];
      }
      $("ai-code-time").textContent=review.time_complexity;
      $("ai-code-space").textContent=review.space_complexity;
      $("ai-code-strengths").textContent=review.strengths;
      $("ai-code-issues").textContent=review.issues;
      $("ai-code-improvements").textContent=review.improvements;
      $("ai-code-test").textContent=observation.split("\n")[0];
      output.hidden=false;
      status.textContent=code===$("code").value&&language===$("codeLang").value?"Review complete.":"Review complete for the earlier code snapshot.";
    }catch(err){status.textContent=err.message||"Evaluation unavailable.";}
    finally{btn.disabled=false;$("ai-code-invite").value="";}
  });
})();