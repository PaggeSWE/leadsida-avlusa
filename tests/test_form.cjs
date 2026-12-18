/* A DOM-adapter test of form control flow with a mocked fetch. No network. */
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm");
const code=fs.readFileSync(require("node:path").join(__dirname,"../src/assets/site.js"),"utf8");
const wait=ms=>new Promise(r=>setTimeout(r,ms));
function fixture({fail=false,query="",referrer=""}={}){
 function elem(props={}){
  const events={},attr=new Map();
  return {events,hidden:false,disabled:false,checked:false,textContent:"",value:"",style:{},className:"",
   classList:{add(){},remove(){},toggle(){}},addEventListener(k,f){events[k]=f},
   setAttribute(k,v){attr.set(k,v)},getAttribute(k){return attr.get(k)||null},removeAttribute(k){attr.delete(k)},
   focus(){},...props};
 }
 let fields={},posts=[],done=false;
 function field(id,value="",extra={}){return fields[id]=elem({id,value,...extra})}
 const pest=field("sd-vaggloss","vaggloss",{type:"radio",name:"skadedjur"});pest.setAttribute("data-label","Vägglöss");
 const prop=field("fa-0","Lägenhet",{type:"radio",name:"fastighet"}),urg=field("ak-akut","akut",{type:"radio",name:"akut"});
 const post=field("f-postnr"),besk=field("f-besk"),namn=field("f-namn"),tel=field("f-tel"),ep=field("f-epost"),consent=field("f-consent","ja"),file=field("f-bilder"),fileStatus=elem(),thumbs=elem();
 file.files=[];file.type="file";
 const fstatus=elem(),back=elem(),span=elem(),next=elem({querySelector:()=>span}),bar=elem(),label=elem(),progress=elem();
 const steps=[pest,prop,urg,post,namn].map((current,i)=>elem({contains:x=>x===current,querySelectorAll:s=>i<3&&s.includes("radio")?[current]:[],
  querySelector(s){
   if(s==='input[type=radio]:checked')return current.checked?current:null;
   if(s==='legend')return elem();
   if(s==='[aria-invalid=true]')return null;
   if(s.startsWith("#"))return i===3&&s==="#f-postnr"?post:i===4?fields[s.slice(1)]||null:null;
   return null;
  }}));
 const form=elem({querySelectorAll(s){return s===".step"?steps:s==='input[name="skadedjur"]'?[pest]:[]},
  getAttribute(){return null},
  querySelector(s){return ({"[data-next]":next,"[data-back]":back,".form-status":fstatus,"#f-bilder":file,".thumbs":thumbs,".file-status":fileStatus,".done":elem(), 'input[name="skadedjur"]:checked':pest.checked?pest:null})[s]||null;}
 });
 Object.defineProperty(form,"innerHTML",{set(v){done=v.includes("Tack, din förfrågan är skickad");}});
 const document={
  referrer,createElement:()=>elem(),head:{appendChild(){}},
  documentElement:{classList:{remove(){}}},
  getElementById(s){return s==="lead"?form:fields[s]||null;},
  querySelector(s){return ({".lead-card":elem({getBoundingClientRect:()=>({top:1}),scrollIntoView(){}}),".progress-bar span":bar,".progress-label":label,".progress":progress})[s]||null;},
  querySelectorAll:()=>[]
 };
 const win={addEventListener(){},scrollY:0,innerHeight:900};
 const context={window:win,document,URL,URLSearchParams,location:{search:query,pathname:"/",hostname:"avlusa.se"},setTimeout,clearTimeout,console,
  FormData:class {constructor(){this.v={webbplats:"",skadedjur:pest.value,fastighet:prop.value,akut:urg.value,postnummer:post.value,meddelande:besk.value,namn:namn.value,telefon:tel.value,epost:ep.value,samtycke:consent.value}}forEach(f){Object.entries(this.v).forEach(([k,v])=>f(v,k));}},
  fetch:async(url,request)=>{posts.push({url,request});return {ok:!fail};}
 };
 Object.defineProperty(context,"dataLayer",{get:()=>win.dataLayer});
 vm.runInNewContext(code,context);
 function select(x){x.checked=true;form.events.change({target:x});}
 return {pest,prop,urg,post,besk,namn,tel,ep,consent,select,next,back,posts,label,span,fstatus,done:()=>done,events:win.dataLayer};
}
async function fill(x){
 x.next.events.click();assert.match(x.fstatus.textContent,/Välj ett alternativ/);
 x.select(x.pest);x.next.events.click();await wait(250);
 assert.equal(x.label.textContent,"Steg 2 av 5","fast next must not skip a step");
 x.select(x.prop);await wait(250);
 assert.equal(x.label.textContent,"Steg 3 av 5");
 x.select(x.urg);await wait(250);
 assert.equal(x.label.textContent,"Steg 4 av 5");
 x.post.value="1";x.next.events.click();assert.equal(x.label.textContent,"Steg 4 av 5");
 x.post.value="123 45";x.next.events.click();assert.equal(x.label.textContent,"Steg 5 av 5");
 x.namn.value="Test Test";x.ep.value="test@example.invalid";
 x.next.events.click();assert.match(x.fstatus.textContent,/godkänna/);assert.equal(x.posts.length,0);
 x.consent.checked=true;x.next.events.click();x.next.events.click();await wait(0);
}
(async()=>{
 // A crafted query value must not be used as a CSS selector.
 const x=fixture({query:'?skadedjur=%22%5D'});await fill(x);
 assert.equal(x.posts.length,1,"double-submit protection");
 const d=JSON.parse(x.posts[0].request.body);
 assert.deepEqual(Object.keys(d).sort(),["webbplats","skadedjur","fastighet","akut","postnummer","meddelande","namn","telefon","epost","samtycke","bransch","ort","domain","sida","kalla","bilder"].sort());
 assert.equal(d.ort,"123 45");assert.equal(d.bransch,"Vägglöss");assert.equal(d.domain,"avlusa.se");assert.equal(d.kalla,"direkt");
 assert.equal(x.done(),true);
 assert.equal(x.events.filter(v=>v.event==="lead_submit").length,1);
 for(const ev of x.events)for(const key of ["namn","epost","telefon","meddelande","postnummer","bilder"])assert.equal(key in ev,false);
 const organic=fixture({referrer:"https://www.google.se/search?q=privat"});await fill(organic);
 assert.equal(JSON.parse(organic.posts[0].request.body).kalla,"google-organisk");
 assert.ok(!organic.posts[0].request.body.includes("q=privat"));
 const paid=fixture({query:"?gclid=synthetic-secret",referrer:"https://www.google.se/"});await fill(paid);
 assert.equal(JSON.parse(paid.posts[0].request.body).kalla,"annons");
 assert.ok(!paid.posts[0].request.body.includes("synthetic-secret"));
 const y=fixture({fail:true});await fill(y);
 assert.equal(y.done(),false);assert.equal(y.next.disabled,false);assert.equal(y.back.disabled,false);
 assert.match(y.fstatus.textContent,/Något gick fel/);assert.equal(y.events.filter(v=>v.event==="lead_submit").length,0);
 console.log("Form control flow, payload keys, duplicate-submit protection, consent, error recovery and event privacy passed (mocked DOM/fetch).");
})().catch(err=>{console.error(err);process.exit(1);})

