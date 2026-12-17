(function(){
"use strict";
var WEBHOOK="https://vapelarm.app.n8n.cloud/webhook/leadsidor";
document.documentElement.classList.remove("no-js");
window.dataLayer=window.dataLayer||[];
function track(ev,data){var o={event:ev};for(var k in data)o[k]=data[k];window.dataLayer.push(o);beacon(ev,data);if(ev==="lead_submit")adsConversion();}
/* Google Ads-konvertering: laddas bara för besökare som kommer via en Google-annons (gclid/gbraid/wbraid i adressen).
   Samtycke nekat som standard: inga cookies sätts, inga personuppgifter skickas, bara en anonym signal när förfrågan skickats. */
var ADS_ID="AW-11159172137",ADS_KONV=ADS_ID+"/5fOlCIiAgc4dEKnojckp",adsOn=false;
function gtag(){window.dataLayer.push(arguments);}
(function(){if(!/(^|\.)avlusa\.se$/.test(location.hostname)||!/[?&](gclid|gbraid|wbraid)=/.test(location.search))return;
 gtag("consent","default",{ad_storage:"denied",analytics_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
 gtag("set","ads_data_redaction",true);gtag("js",new Date());gtag("config",ADS_ID,{allow_google_signals:false,allow_ad_personalization_signals:false});
 var sc=document.createElement("script");sc.async=true;sc.src="https://www.googletagmanager.com/gtag/js?id="+ADS_ID;document.head.appendChild(sc);adsOn=true;})();
function adsConversion(){if(!adsOn)return;try{gtag("event","conversion",{send_to:ADS_KONV});}catch(x){}}
/* Anonym formulärmätning till separat n8n-mål (inte lead-webhooken): inga cookies, ingen lagring i webbläsaren, inga personuppgifter. Skickas bara från avlusa.se. */
var MATNING="https://vapelarm.app.n8n.cloud/webhook/avlusa-matning",MATN={lead_form_view:"view",lead_form_start:"start",lead_form_step:"step",lead_form_error:"error",lead_submit:"submit"};
function beacon(ev,data){var e=MATN[ev];if(!e||!/(^|\.)avlusa\.se$/.test(location.hostname)||!window.fetch)return;var st=(data&&data.step)||(e==="start"?1:e==="submit"?5:0);try{fetch(MATNING+"?e="+e+"&s="+st,{mode:"no-cors",keepalive:true,credentials:"omit"}).catch(function(){});}catch(x){}}

/* Header + meny */
var header=document.querySelector(".site-header");
var onScroll=function(){if(header)header.classList.toggle("scrolled",window.scrollY>8);};
window.addEventListener("scroll",onScroll,{passive:true});onScroll();
var mb=document.querySelector(".menu-btn"),nl=document.getElementById("nav-links");
if(mb&&nl){mb.addEventListener("click",function(){var o=nl.classList.toggle("open");mb.setAttribute("aria-expanded",o);});}

/* Reveal */
if("IntersectionObserver" in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}});},{rootMargin:"0px 0px -8% 0px"});
 document.querySelectorAll(".reveal").forEach(function(el){io.observe(el);});
}else{document.querySelectorAll(".reveal").forEach(function(el){el.classList.add("in");});}

/* Mobil-CTA visas när formuläret inte syns */
var mcta=document.querySelector(".m-cta"),card=document.querySelector(".lead-card");
if(mcta&&card&&"IntersectionObserver" in window){
 new IntersectionObserver(function(es){mcta.classList.toggle("show",!es[0].isIntersecting&&window.scrollY>300);}).observe(card);
}

/* Formulär */
var form=document.getElementById("lead");
if(!form)return;
var steps=[].slice.call(form.querySelectorAll(".step"));
var bar=document.querySelector(".progress-bar span"),lbl=document.querySelector(".progress-label");
var next=form.querySelector("[data-next]"),back=form.querySelector("[data-back]"),status=form.querySelector(".form-status");
var cur=0,started=false,images=[],advanceTimer=null,pendingImages=0,sending=false;

/* Förifyll skadedjur från sida eller ?skadedjur= */
var pre=form.getAttribute("data-pest")||new URLSearchParams(location.search).get("skadedjur");
if(pre){var r=[].find.call(form.querySelectorAll('input[name="skadedjur"]'),function(el){return el.value===pre;});if(r)r.checked=true;}

function show(i,focus){
 clearTimeout(advanceTimer); advanceTimer=null;
 steps.forEach(function(s,j){s.hidden=j!==i;s.classList.toggle("enter",j===i);});
 cur=i;var n=steps.length;
 bar.style.width=((i+1)/n*100)+"%";
 lbl.textContent="Steg "+(i+1)+" av "+n;
 back.hidden=i===0;
 next.querySelector("span").textContent=i===n-1?"Skicka förfrågan":"Fortsätt";
 if(focus){var lg=steps[i].querySelector("legend");lg.setAttribute("tabindex","-1");lg.focus({preventScroll:true});
  var top=card.getBoundingClientRect().top;if(top<0||top>window.innerHeight*.5)card.scrollIntoView({behavior:"smooth",block:"start"});}
}
function err(el,msg){var e=document.getElementById(el.id+"-err");el.setAttribute("aria-invalid","true");if(e){e.textContent=msg;e.classList.add("show");}}
function clr(el){var e=document.getElementById(el.id+"-err");el.removeAttribute("aria-invalid");if(e)e.classList.remove("show");}
form.addEventListener("input",function(e){if(e.target.id)clr(e.target);status.textContent="";});
function markStarted(){if(!started){started=true;track("lead_form_start",{form_page:location.pathname});}}
form.addEventListener("change",function(e){
 markStarted();
 if(e.target.type==="radio"&&cur<3&&steps[cur].contains(e.target)){
  clearTimeout(advanceTimer);
  var from=cur,selected=e.target;
  advanceTimer=setTimeout(function(){advanceTimer=null;if(cur===from&&selected.checked)go();},220);
 }
});

if("IntersectionObserver" in window){var seenForm=false;new IntersectionObserver(function(es,ob){if(!seenForm&&es[0].isIntersecting){seenForm=true;track("lead_form_view",{form_page:location.pathname});ob.disconnect();}},{threshold:0.3}).observe(form);}
function valid(i){
 var s=steps[i],ok=true;
 if(i===3&&pendingImages){status.className="form-status";status.textContent="Vänta tills bilderna har bearbetats.";return false;}
 var radios=s.querySelectorAll("input[type=radio]");
 if(radios.length&&!s.querySelector("input[type=radio]:checked")){status.className="form-status err";status.textContent="Välj ett alternativ för att fortsätta.";track("lead_form_error",{form_page:location.pathname,step:i+1});return false;}
 var pn=s.querySelector("#f-postnr");
 if(pn){var v=pn.value.replace(/\s/g,"");if(!/^\d{5}$/.test(v)){err(pn,"Ange ett postnummer med fem siffror.");ok=false;}}
 var namn=s.querySelector("#f-namn");
 if(namn){
  if(namn.value.trim().length<2){err(namn,"Fyll i ditt namn.");ok=false;}
  var tel=s.querySelector("#f-tel"),ep=s.querySelector("#f-epost");
  var tv=tel.value.replace(/[\s\-()]/g,""),ev=ep.value.trim();
  if(!tv&&!ev){err(tel,"Fyll i telefon eller e-post så att vi kan nå dig.");ok=false;}
  if(tv&&!/^\+?\d{7,15}$/.test(tv)){err(tel,"Kontrollera telefonnumret.");ok=false;}
  if(ev&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(ev)){err(ep,"Kontrollera e-postadressen.");ok=false;}
  var c=s.querySelector("#f-consent");
  if(!c.checked){status.className="form-status err";status.textContent="Du behöver godkänna hur din förfrågan behandlas.";ok=false;}
 }
 if(!ok){track("lead_form_error",{form_page:location.pathname,step:i+1});var f=s.querySelector("[aria-invalid=true]");if(f)f.focus();}
 return ok;
}
function go(){
 clearTimeout(advanceTimer);advanceTimer=null;
 if(sending||!valid(cur))return;
 markStarted();
 status.textContent="";
 if(cur<steps.length-1){track("lead_form_step",{form_page:location.pathname,step:cur+2});show(cur+1,true);}
 else submit();
}
next.addEventListener("click",go);
back.addEventListener("click",function(){if(!sending){status.textContent="";show(Math.max(0,cur-1),true);}});
form.addEventListener("submit",function(e){e.preventDefault();go();});
form.addEventListener("keydown",function(e){if(e.key==="Enter"&&e.target.tagName==="INPUT"&&e.target.type!=="checkbox"){e.preventDefault();go();}});

/* Bilder: skala ner i webbläsaren innan de skickas */
var fileIn=form.querySelector("#f-bilder"),thumbs=form.querySelector(".thumbs");
function draw(){thumbs.innerHTML="";images.forEach(function(src,i){var d=document.createElement("div");d.className="thumb";d.innerHTML='<img alt="Bifogad bild '+(i+1)+'"><button type="button" aria-label="Ta bort bild '+(i+1)+'">×</button>';d.querySelector("img").src=src;d.querySelector("button").onclick=function(){images.splice(i,1);draw();};thumbs.appendChild(d);});}
var fileStatus=form.querySelector(".file-status");
if(fileIn)fileIn.addEventListener("change",function(){
 var files=[].slice.call(fileIn.files),room=Math.max(0,3-images.length-pendingImages);
 var selected=files.slice(0,room);
 if(fileStatus)fileStatus.textContent=files.length>room?"Du kan bifoga högst tre bilder.":"";
 selected.forEach(function(f){
  if(!/^image\//.test(f.type)){if(fileStatus)fileStatus.textContent="En vald fil är inte en bild.";return;}
  if(f.size>20*1024*1024){if(fileStatus)fileStatus.textContent="En bild är för stor (max 20 MB före förminskning).";return;}
  pendingImages++;
  if(fileStatus&&!fileStatus.textContent)fileStatus.textContent="Bearbetar bilder…";
  var img=new Image(),url=URL.createObjectURL(f);
  var finish=function(message){pendingImages--;URL.revokeObjectURL(url);
   if(fileStatus){if(message)fileStatus.textContent=message;else if(!pendingImages&&fileStatus.textContent==="Bearbetar bilder…")fileStatus.textContent="";}
  };
  img.onload=function(){
   try{
    var m=1280,w=img.width,h=img.height,scale=Math.min(1,m/Math.max(w,h)),c=document.createElement("canvas");
    c.width=Math.max(1,Math.round(w*scale));c.height=Math.max(1,Math.round(h*scale));
    c.getContext("2d").drawImage(img,0,0,c.width,c.height);
    images.push(c.toDataURL("image/jpeg",.72));draw();finish("");
   }catch(e){finish("En bild kunde inte bearbetas. Prova en annan bild.");}
  };
  img.onerror=function(){finish("En bild kunde inte öppnas. Prova JPG eller PNG.");};
  img.src=url;
 });
 fileIn.value="";
});

function kalla(){var q=location.search;if(/[?&](gclid|gbraid|wbraid|msclkid)=/.test(q)||/[?&]utm_medium=(cpc|ppc|paid)/i.test(q))return "annons";var r=document.referrer,h;if(!r)return "direkt";try{h=new URL(r).hostname;}catch(x){return "okand";}if(/(^|[.])avlusa[.]se$/.test(h))return "intern";if(/(^|[.])google[.]/.test(h))return "google-organisk";if(/(^|[.])bing[.]com$/.test(h))return "bing-organisk";if(/duckduckgo|yahoo|ecosia|yandex|startpage|qwant/.test(h))return "annan-sokmotor";return "hanvisning";}function submit(){
 if(sending)return;
 if(pendingImages){status.textContent="Vänta tills bilderna har bearbetats.";return;}
 sending=true;
 var fd=new FormData(form),d={};
 fd.forEach(function(v,k){if(k!=="bilder")d[k]=typeof v==="string"?v.trim():v;});
 var p=form.querySelector('input[name="skadedjur"]:checked');
 d.bransch=p?p.getAttribute("data-label"):"Skadedjur";
 d.ort=d.postnummer;
 d.domain=location.hostname||"avlusa.se";
 d.sida=location.pathname;d.kalla=kalla();
 d.bilder=images;
 next.disabled=true;back.disabled=true;next.querySelector("span").textContent="Skickar…";
 fetch(WEBHOOK,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(d)})
 .then(function(r){if(!r.ok)throw 0;
  track("lead_submit",{form_page:location.pathname,pest:d.skadedjur,property:d.fastighet,urgency:d.akut});
  form.innerHTML='<div class="done" tabindex="-1"><div class="check"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><h3>Tack, din förfrågan är skickad</h3><p>Så här går det till nu:</p><ol><li>Vi går igenom din förfrågan.</li><li>Vi undersöker om ett lämpligt saneringsföretag kan ta emot den.</li><li>Om ett företag tar emot din förfrågan kan det kontakta dig. Du väljer själv om du vill gå vidare.</li></ol><p style="margin:0;color:var(--muted);font-size:.9rem">En förfrågan är inte en bokning. Vid brådskande problem, kontakta även din hyresvärd, ditt försäkringsbolag eller en saneringsfirma direkt.</p></div>';
  document.querySelector(".progress").hidden=true;
  var dn=form.querySelector(".done");dn.focus();
 })
 .catch(function(){sending=false;back.disabled=false;next.disabled=false;next.querySelector("span").textContent="Skicka förfrågan";status.className="form-status err";status.textContent="Något gick fel när förfrågan skulle skickas. Försök igen om en stund eller mejla info@avlusa.se.";});
}
show(0,false);
})();
