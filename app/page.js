"use client";
import {useState} from "react";
const AI_PHRASES=["delve","furthermore","moreover","in conclusion","it is important to note","plays a crucial role","in today's","ever-evolving","landscape","tapestry","furthermore","additionally","overall,"];
const SAMPLE_AI="In today's ever-evolving landscape, artificial intelligence plays a crucial role in transforming how we work and learn. Furthermore, it is important to note that these tools can enhance productivity and foster innovation across various industries. Overall, embracing this technology is essential for future success and sustainable growth in a rapidly changing world.";
const SAMPLE_HUMAN="I missed the bus again this morning, third time this week. The driver just looked at me and shrugged like, what do you want me to do? So I walked to the station in the rain, shoes squeaking, and still got there before my manager. He didn't even notice. Typical.";
function signals(text){
 const words=text.toLowerCase().match(/[a-z']+/g)||[];
 const sents=text.split(/[.!?]+/).filter(s=>s.trim().length>2);
 const lens=sents.map(s=>(s.match(/[a-z']+/gi)||[]).length);
 const avg=lens.length?lens.reduce((a,b)=>a+b,0)/lens.length:0;
 const sd=lens.length?Math.sqrt(lens.reduce((a,b)=>a+(b-avg)**2,0)/lens.length):0;
 const uniq=new Set(words).size;
 const phrases=AI_PHRASES.filter(p=>text.toLowerCase().includes(p));
 return {words:words.length,avgSent:avg.toFixed(1),burstiness:avg?(sd/avg).toFixed(2):"0",diversity:words.length?(uniq/words.length).toFixed(2):"0",phrases};
}
async function predict(text){
 const m=await (await fetch("/model.json")).json();
 const toks=text.toLowerCase().match(/[a-z0-9']{2,}/g)||[];
 const counts={};
 toks.forEach((t,i)=>{counts[t]=(counts[t]||0)+1; if(i+1<toks.length){const b=t+" "+toks[i+1]; counts[b]=(counts[b]||0)+1;}});
 let norm=0; const vals={};
 for(const [t,c] of Object.entries(counts)){const idx=m.vocab[t]; if(idx!==undefined){const v=(1+Math.log(c))*m.idf[idx]; vals[idx]=v; norm+=v*v;}}
 norm=Math.sqrt(norm)||1; let score=m.intercept;
 for(const [idx,v] of Object.entries(vals)) score+=(v/norm)*m.coef[idx];
 return 1/(1+Math.exp(-score));
}
export default function Home(){
 const [text,setText]=useState(""); const [res,setRes]=useState(null); const [busy,setBusy]=useState(false); const [err,setErr]=useState("");
 async function run(){setErr(""); const s=signals(text); if(s.words<20){setErr("Paste at least 20 words — short text cannot be judged reliably.");return;}
  setBusy(true); try{const p=await predict(text); setRes({p,...s});}catch(e){setErr("Model failed to load. Refresh and retry.");} setBusy(false);}
 return <main>
  <header><h1>Truth<span>Lens</span></h1><div className="tag">AI BuildFest · Track 01 · Team Tech</div></header>
  <p style={{fontSize:18,lineHeight:1.6,maxWidth:"70ch"}}>Paste text. Our trained model estimates whether it reads human-written or AI-generated — with the signals shown, not hidden. Text never leaves your browser.</p>
  <div className="grid">
   <section>
    <label htmlFor="t" className="tag">Text to examine</label>
    <textarea id="t" value={text} onChange={e=>setText(e.target.value)} placeholder="Paste an essay, answer, review or article paragraph here (40+ words works best)…"/>
    <div className="row"><button onClick={run} disabled={busy}>{busy?"Examining…":"Examine text"}</button>
    <button className="sample" onClick={()=>setText(SAMPLE_AI)}>Sample: AI-style</button>
    <button className="sample" onClick={()=>setText(SAMPLE_HUMAN)}>Sample: human-style</button>
    <span className="tag">{signals(text).words} words</span></div>
    {err&&<p role="alert" style={{color:"#b91c1c"}}>{err}</p>}
   </section>
   <section className="panel" aria-live="polite">
    <div className="tag">Verdict — model estimate, not proof</div>
    {res?<>
     <div className="verdict">{res.p>=0.5?"Likely AI-generated":"Likely human-written"}</div>
     <div className="tag">AI probability {(res.p*100).toFixed(1)}% · confidence {(Math.max(res.p,1-res.p)*100).toFixed(1)}%</div>
     <div className="gauge"><div className="fill" style={{width:(res.p*100)+"%"}}/></div>
     <div className="sig"><span>Sentence burstiness (variation)</span><b>{res.burstiness}</b></div>
     <div className="sig"><span>Avg sentence length</span><b>{res.avgSent} words</b></div>
     <div className="sig"><span>Lexical diversity</span><b>{res.diversity}</b></div>
     <div className="sig"><span>Common AI phrases</span><b>{res.phrases.length?res.phrases.join(", "):"none"}</b></div>
     <small>Low burstiness + stock phrases often accompany generated text; humans vary more. No detector proves authorship — use as triage, then verify.</small>
    </>:<p style={{lineHeight:1.6}}>No examination yet. Paste text or load a sample, then examine.</p>}
   </section>
  </div>
  <footer><b>Model:</b> TF-IDF (word 1–2 grams) + logistic regression trained on 6,000 balanced HC3 human vs ChatGPT answers. Held-out test (1,200): <b>95.75% accuracy, F1 0.958</b>. Dataset adaptation attempted on Adaption (see repo log). Built by Team Tech for AI BuildFest 2026, Track 01 — Trust &amp; Security.</footer>
 </main>;
}
