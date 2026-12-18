# -*- coding: utf-8 -*-
"""Identifieringsguide, guide för BRF och fastighetsägare, klädesmal och lokalt innehåll för fem orter."""

FHI = "https://www.fhi.no/sk/skadedyrveilederen"

def _lank(slug, text):
    return f'<a href="/kunskapsbank/{slug}/">{text}</a>'

IDENT = {
 "slug": "identifiera-skadedjur", "pest": "ovriga-skadedjur", "icon": "ovriga-skadedjur",
 "name": "Identifiera skadedjur",
 "seo_title": "Identifiera skadedjur – vilket kryp har du hemma? | Avlusa",
 "title": "Identifiera skadedjur – vilket kryp har du hemma?",
 "desc": "Känn igen vanliga skadedjur efter var du hittar dem, hur stora de är och vilka spår de lämnar. Med tips om hur du tar en bild som går att bedöma.",
 "related": ["vaggloss", "kackerlackor", "rattor-och-moss", "silverfiskar", "myror", "getingar", "palsangrar", "mott-och-mal", "loppor", "husbock"],
 "sections": [
  ("Börja med var du hittade det",
   "<p>Platsen säger ofta mer än själva djuret. De flesta skadedjur i hemmet håller sig till miljöer där de hittar mat, fukt eller värme. Utgå från platsen och jämför sedan med storlek och utseende.</p>"
   "<table><thead><tr><th>Var</th><th>Vanligast</th><th>Det här ser du</th></tr></thead><tbody>"
   f"<tr><td>Sängen, soffan</td><td>{_lank('vaggloss','Vägglöss')}, {_lank('loppor','loppor')}</td><td>Bett kan ha många orsaker. Små svarta prickar och blodfläckar på lakan, tomma skal i sömmar och springor.</td></tr>"
   f"<tr><td>Badrum, tvättstuga, fuktig källare</td><td>{_lank('silverfiskar','Silverfisk')}, {_lank('langsprotad-silverfisk','långsprötad silverfisk')}</td><td>Silvriga eller grå, avlånga insekter som springer iväg när du tänder ljuset.</td></tr>"
   f"<tr><td>Kök och skafferi</td><td>{_lank('skadedjur-i-skafferiet','Mjölbaggar och mott')}, {_lank('kackerlackor','kackerlackor')}, {_lank('myror','myror')}, {_lank('rattor-och-moss','möss')}</td><td>Spinn och larver i mjöl och gryn, små fjärilar som flyger i köket, bruna insekter bakom spis och diskmaskin, myrstigar eller spillning i lådor.</td></tr>"
   f"<tr><td>Garderob, mattor, ulltextilier</td><td>{_lank('palsangrar','Pälsängrar')}, {_lank('mott-och-mal','klädesmal')}</td><td>Små hål i ull och päls, håriga larver eller larvskinn, små gula fjärilar i mörka utrymmen.</td></tr>"
   f"<tr><td>Väggar, bjälklag, vind</td><td>{_lank('moss-i-vaggarna','Möss och råttor')}, {_lank('getingar','getingar')}, {_lank('husbock','husbock')}</td><td>Gnag- och prasselljud kvällstid, spillning, ett grått pappersbo eller ovala hål med ljust borrmjöl i trä.</td></tr>"
   f"<tr><td>Nära fågelbon, fönster och ventiler</td><td>{_lank('fagelloppor','Fågelloppor')}</td><td>Bett efter att fåglar har lämnat ett bo vid fasaden, under taket eller i en ventil.</td></tr>"
   "</tbody></table>"),
  ("Jämför storlek och utseende",
   "<p>Mät eller jämför med något du har hemma. Storlekarna gäller vuxna djur.</p>"
   "<table><thead><tr><th>Skadedjur</th><th>Storlek</th><th>Kännetecken</th></tr></thead><tbody>"
   f"<tr><td>{_lank('vaggloss','Vägglus')}</td><td>5–6 mm</td><td>Rödbrun, oval och platt, som en äppelkärna. Rundare och mörkare efter en måltid. Nattaktiv.</td></tr>"
   f"<tr><td>{_lank('kackerlackor','Tysk kackerlacka')}</td><td>10–16 mm</td><td>Ljusbrun till brungul med två svarta längsgående streck på halsskölden. Springer snabbt undan ljus.</td></tr>"
   f"<tr><td>{_lank('silverfiskar','Silverfisk')}</td><td>7–12 mm</td><td>Silverglänsande, avlång, tre spröt baktill. Kräver hög luftfuktighet.</td></tr>"
   f"<tr><td>{_lank('langsprotad-silverfisk','Långsprötad silverfisk')}</td><td>10–14 mm</td><td>Grå och hårig, med långa antenner och spröt. Klarar sig även i torra, nya hus.</td></tr>"
   f"<tr><td>{_lank('palsangrar','Pälsänger')}</td><td>2,5–4 mm (larven cirka 8 mm)</td><td>Rundad skalbagge med svart framkropp och brun bakkropp. Larven är brun och hårig med en hårtofs baktill.</td></tr>"
   f"<tr><td>{_lank('mott-och-mal','Klädesmal')}</td><td>6–8 mm</td><td>Liten fjäril med blanka, mässingsgula vingar. Larverna är vita med ljusbrunt huvud och spinner rör i textilier.</td></tr>"
   f"<tr><td>{_lank('skadedjur-i-skafferiet','Mjölbagge')}</td><td>3–4 mm</td><td>Rödbrun eller svart skalbagge i mjöl, gryn, ris och pasta.</td></tr>"
   f"<tr><td>{_lank('husbock','Husbock')}</td><td>8–20 mm</td><td>Svart eller brunsvart skalbagge med långa antenner. Syns sällan; spåren är ovala hål på 5–8 mm och ljust borrmjöl i barrträ.</td></tr>"
   "</tbody></table>"
   f"<p>Ser du runda hål på 1–2 mm i möbler eller trägolv är det oftare en trägnagare än husbock. Om du är osäker, läs mer om {_lank('husbock','husbock')} eller skicka en bild.</p>"),
  ("Spår när du inte ser själva djuret",
   "<ul>"
   f"<li><b>Bett på huden:</b> bett kan uppstå av flera olika orsaker. Utseende eller placering räcker inte för att avgöra om det är vägglöss eller loppor. Läs {_lank('bett-pa-kroppen','Bett på kroppen')}.</li>"
   f"<li><b>Spillning:</b> musspillning är cirka 3–6 mm, mörk och spetsig i ändarna. Råttspillning är tydligt större. Läs {_lank('rattor-och-moss','Råttor och möss')}.</li>"
   "<li><b>Små svarta prickar på madrass och lakan:</b> spillning från vägglöss.</li>"
   "<li><b>Hål i ylle, päls och mattor:</b> klädesmal eller pälsängrar. Malens larver lämnar spinn och små korn; pälsängerns larver lämnar håriga larvskinn.</li>"
   "<li><b>Spinn och klumpar i mjöl:</b> mjölmott.</li>"
   "<li><b>Ljust borrmjöl och ovala hål i trä på vinden:</b> husbock. Färskt borrmjöl är ljust, äldre gulare.</li>"
   "<li><b>Ljud i väggar eller tak på kvällen:</b> möss eller råttor, ibland getingar i ett bo.</li>"
   "</ul>"),
  ("Kryp som ofta förväxlas",
   "<p>En del fynd ser oroande ut men kräver ingen sanering. Markkackerlackan (<i>Ectobius lapponicus</i>) lever utomhus och förirrar sig ofta in, men bildar inga fasta bestånd inomhus och gör ingen skada. Den är 8–13 mm, ljusbrun, och hanarna flyger gärna. Hittar du enstaka kackerlackor nära fönster eller dörrar på sommaren, och inga i köket på natten, är det ofta den. Skicka en bild om du är osäker.</p>"
   "<p>Vanlig silverfisk är ofarlig och försvinner ofta när fukten åtgärdas. Långsprötad silverfisk sprider sig däremot lättare mellan lägenheter och kan behöva hjälp i flerbostadshus.</p>"),
  ("Så tar du en bild som går att bedöma",
   "<ol><li>Fotografera djuret utan att röra det om det kan göras säkert. Ett dött exemplar kan också fotograferas.</li>"
   "<li>Lägg ett mynt eller en linjal bredvid så att storleken syns.</li>"
   "<li>Fotografera ovanifrån och från sidan i bra ljus, utan blixt om det går.</li>"
   "<li>Ta också en bild på platsen och spår som hål eller borrmjöl. Undvik att röra spillning eller djur som kan stickas.</li>"
   "<li>Skriv var i bostaden du hittade det och hur länge du har sett det.</li></ol>"
   "<p>Bilderna kan du bifoga i förfrågan här bredvid. Då blir det lättare för ett saneringsföretag att bedöma problemet innan någon kommer hem till dig.</p>"),
  ("När du behöver professionell hjälp",
   f"<p>Vägglöss, tyska kackerlackor och gnagare inne i bostaden behöver nästan alltid hjälp av en sanerare, eftersom de sprids och gömmer sig där du inte når. Husbock behöver bedömas om spåren ser färska ut. Bor du i hyresrätt eller bostadsrätt ska du kontakta hyresvärden eller föreningen först; läs {_lank('vem-betalar-sanering','Vem betalar sanering av skadedjur?')}.</p>"),
 ],
 "faq": [
  ("Hur vet jag om det är vägglöss eller loppor?", "Vägglöss är platta, rödbruna och cirka 5–6 mm, och kryper. Loppor är mindre och kan hoppa. Bettens utseende eller placering räcker inte för säker artbestämning. Hittar du små svarta prickar och skal i sängens sömmar talar det för vägglöss."),
  ("Är alla kackerlackor skadedjur?", "Nej. Markkackerlackan lever utomhus, förirrar sig ibland in men bildar inga bestånd inomhus och gör ingen skada. Den tyska kackerlackan, som känns igen på två svarta längsgående streck på halsskölden, förökar sig inomhus och behöver saneras."),
  ("Kan jag skicka en bild och få hjälp att identifiera krypet?", "Ja. Bifoga bilder i förfrågan, gärna med ett mynt eller en linjal bredvid för storleken, och beskriv var du hittade det."),
 ],
 "sources": [
  ("Folkehelseinstituttet: Tysk kakerlakk", FHI + "/kakerlakker/tysk-kakerlakk/"),
  ("Folkehelseinstituttet: Markkakerlakk", FHI + "/kakerlakker/markkakerlakk/"),
  ("Folkehelseinstituttet: Klesmøll", FHI + "/moll-og-sommerfugler/klesmoll-/"),
  ("Folkehelseinstituttet: Husbukk", FHI + "/biller/husbukk/"),
  ("Folkehelseinstituttet: Stripet borebille", "https://fhi.no/sk/skadedyrhandboka/biller/stripet-borebille"),
  ("Folkehelseinstituttet: Bed bugs", "https://www.fhi.no/en/op/skadedyrveilederen/bedbugs/bed-bugs-/"),
  ("1177: Loppbett", "https://www.1177.se/olyckor--skador/bett-stick-och-vaxter/loppbett/"),
 ],
}

BRF = {
 "slug": "skadedjur-brf-och-fastighetsagare", "pest": "ovrig-sanering", "icon": "ovrig-sanering",
 "name": "Skadedjur för BRF och fastighetsägare",
 "seo_title": "Skadedjur i BRF och flerbostadshus – ansvar och rutiner | Avlusa",
 "title": "Skadedjur i BRF och flerbostadshus – ansvar och rutiner",
 "desc": "För styrelser i bostadsrättsföreningar och fastighetsägare: vem som ansvarar för skadedjur, hur ni agerar när en boende anmäler och vilka rutiner som förebygger spridning.",
 "related": ["vaggloss", "kackerlackor", "rattor-och-moss", "silverfiskar"],
 "sections": [
  ("Ansvaret i korthet",
   "<p>Den som äger huset ansvarar för att bostäderna är fria från ohyra och skadedjur. Kommunens miljöförvaltning har tillsyn enligt miljöbalken och kan ställa krav på fastighetsägaren om de boende inte får hjälp. För de boende kostar tillsynen ingenting.</p>"
   "<p>I en hyresrätt ska hyresgästen anmäla skadedjur till hyresvärden direkt. I en bostadsrättsförening vänder sig medlemmen till föreningen. Hur kostnaden fördelas mellan föreningen och medlemmen beror på stadgar, försäkringar och var angreppet finns; läs <a href='/kunskapsbank/vem-betalar-sanering/'>Vem betalar sanering av skadedjur?</a> och <a href='/kunskapsbank/forsakring-skadedjur/'>Täcker försäkringen skadedjur?</a>.</p>"),
  ("När en boende anmäler",
   "<ol><li>Ta anmälan på allvar och dokumentera datum, lägenhet och vad den boende har sett. Be om bilder.</li>"
   "<li>Kontakta ert saneringsföretag eller begär en inspektion samma vecka. Vägglöss och kackerlackor sprids mellan lägenheter via springor, rör och genomföringar.</li>"
   "<li>Kontrollera grannlägenheterna, särskilt de som delar vägg, tak eller golv.</li>"
   "<li>Informera de berörda boende om vad som ska göras och hur de förbereder bostaden. Undvik att peka ut någon.</li>"
   "<li>Följ upp tills saneringsföretaget bekräftat att angreppet är borta, och anteckna åtgärderna.</li></ol>"
   "<p>En hyresgäst som inte får hjälp kan ha rätt till nedsättning av hyran för tiden bostaden varit i bristfälligt skick, och kan vända sig till kommunen. Snabb hantering är därför billigare än att vänta.</p>"),
  ("Rutiner som förebygger",
   "<ul><li><b>Egenkontroll:</b> skadedjur och ohyra hör till det fastighetsägare ska ha rutiner för i sin egenkontroll, liksom ventilation, fukt och radon.</li>"
   "<li><b>Avtal med saneringsföretag:</b> många fastighetsägare har ett avtal eller en försäkring som täcker sanering. Sätt upp information i trapphuset om vem de boende kan kontakta.</li>"
   "<li><b>Täta byggnaden:</b> en mus tar sig in genom ett hål på 6–7 mm och en råtta genom cirka 20 mm. Kontrollera genomföringar, ventiler och dörrar till källare och sophus.</li>"
   "<li><b>Avfall och fågelmatning:</b> skräp vid sophus och mat som blir kvar efter fågelmatning drar till sig råttor.</li>"
   "<li><b>Information till nya boende:</b> dela ut material om hur man upptäcker och anmäler skadedjur. Sveriges Allmännytta har en broschyr, Skadedjur i hemmet, som kan användas.</li></ul>"),
  ("Vanliga problem i flerbostadshus",
   "<ul><li><a href='/kunskapsbank/vaggloss/'>Vägglöss</a> följer med resväskor och begagnade möbler och kan spridas mellan lägenheter.</li>"
   "<li><a href='/kunskapsbank/kackerlackor/'>Kackerlackor</a> sprids med varor och mellan lägenheter i varma miljöer.</li>"
   "<li><a href='/kunskapsbank/langsprotad-silverfisk/'>Långsprötad silverfisk</a> trivs i nyare hus och kräver ofta åtgärder i flera lägenheter samtidigt.</li>"
   "<li><a href='/kunskapsbank/rattor-och-moss/'>Råttor och möss</a> kommer in via källare, sophus och otäta genomföringar.</li></ul>"
   "<p>Behöver föreningen hjälp att hitta ett saneringsföretag kan ni skicka en förfrågan här bredvid. Ange gärna hur många lägenheter som berörs.</p>"),
 ],
 "faq": [
  ("Måste föreningen betala sanering av vägglöss i en lägenhet?", "Det beror på stadgarna och försäkringarna. Ofta ansvarar föreningen för att angreppet hanteras eftersom det kan spridas i huset, medan fördelningen av kostnaden varierar. Läs guiden om vem som betalar och kontrollera era stadgar och er fastighetsförsäkring."),
  ("Kan kommunen ställa krav på oss?", "Ja. Kommunens miljöförvaltning har tillsyn över bostäder enligt miljöbalken och kan ställa krav på fastighetsägaren om det finns skadedjur som påverkar de boendes hälsa."),
 ],
 "sources": [
  ("Folkhälsomyndigheten: Har du problem med inomhusmiljön i din bostad?", "https://www.fohm.se/globalassets/livsvillkor-levnadsvanor/halsoskydd-miljohalsa/inomhusmiljo/informationsblad/har-du-problem-med-inomhusmiljon-i-din-bostad.pdf"),
  ("Uppsala kommun: Egenkontroll för fastighetsägare", "https://www.uppsala.se/contentassets/69600e31798c49c5b2c1e65d2302e15e/egenkontroll-for-fastighetsagare_september-2020.pdf"),
  ("Sveriges Allmännytta: Skadedjur i hemmet", "https://vara.se/download/18.3badab0118fe6f7e42815a82/1719993622924/Skadedjur%20i%20hemmet-2024_Sveriges%20Allm%C3%A4nnytta_PDF-Tillg%C3%A4nglighetsanpassad.pdf"),
  ("Lawline: Skadedjur i hyresrätt", "https://lawline.se/answers/skadedjur-i-hyresratt"),
  ("Länsförsäkringar: Faktablad gnagare", "https://www.lansforsakringar.se/497285/globalassets/vasterbotten/dokument/ovrigt/240403_faktablad_gnagare.pdf"),
 ],
}

NYA2 = [IDENT, BRF]

FORDJUP2 = {
 "mott-och-mal": {
  "sections": [
   ("Klädesmal – så känner du igen den",
    "<p>Klädesmalen är en liten fjäril, 6–8 mm, med blanka, mässingsgula vingar och gyllene hår på huvudet. Skadan gör larverna, som är vita med ljusbrunt huvud. De äter material från djur, som ull, päls och fjädrar, och spinner små rör eller fläckar av spinn där de äter. Runda korn av spillning, högst en halv millimeter, ligger ofta kvar i textilen.</p>"
    "<p>Både larver och vuxna undviker ljus och håller sig i mörka garderober, under möbler och i textilier som legat orörda länge. Ser du en flygande klädesmal är det oftast en hane; honorna rör sig mest genom att gå.</p>"),
   ("Klädesmal eller pälsmal?",
    "<p>Pälsmalen är lika stor och lätt att förväxla. Pälsmalens larv bär sitt rör med sig, medan klädesmalens larvrör sitter fast i underlaget. Klädesmalen gör störst skada på textilier inomhus.</p>"),
   ("Så förebygger du angrepp",
    "<ul><li>Förvara ylle, päls och andra känsliga textilier rena och i täta lådor eller påsar.</li>"
    "<li>Klädesmalens larver föredrar smutsiga textilier, eftersom rester av mat och svett ger dem näring. Tvätta eller rengör plaggen innan de läggs undan.</li>"
    "<li>Gå igenom garderober och textilier som inte används regelbundet.</li>"
    "<li>Hittar du hål och spinn i flera plagg, eller angreppet kommer tillbaka, är det dags att be om hjälp.</li></ul>"),
  ],
  "faq": [
   ("Hur ser klädesmal ut?", "En liten fjäril på 6–8 mm med blanka, mässingsgula vingar. Larverna är vita med ljusbrunt huvud och lämnar spinn och små korn i textilen."),
   ("Varför får jag mal i garderoben?", "Larverna lever av ull, päls och fjädrar och föredrar plagg som legat orörda länge, särskilt om de inte är tvättade. Mörka, ostörda utrymmen gynnar dem."),
  ],
  "sources": [
   ("Folkehelseinstituttet: Klesmøll", FHI + "/moll-og-sommerfugler/klesmoll-/"),
   ("Folkehelseinstituttet: Pelsmøll", "https://www.fhi.no/nettpub/skadedyrveilederen/moll-og-sommerfugler/pelsmoll-/"),
   ("Folkehelseinstituttet: Klesmøll (skadedyrhåndboka)", "https://fhi.no/sk/skadedyrhandboka/moll-og-sommerfugler/klesmoll"),
  ],
 },
}

_FOHM = "<a href='https://www.fohm.se/globalassets/livsvillkor-levnadsvanor/halsoskydd-miljohalsa/inomhusmiljo/informationsblad/har-du-problem-med-inomhusmiljon-i-din-bostad.pdf' target='_blank' rel='noopener noreferrer'>Folkhälsomyndigheten</a>"

def _kallor(*par):
    return "<p class='source-note'>Källor: " + ", ".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a>' for t, u in par) + ".</p>"

LOKALT = {
 "Stockholm": [
  ("Vem du kontaktar i Stockholm",
   "<p>Bor du i hyresrätt kontaktar du hyresvärden, och i bostadsrätt föreningen. Får du ingen hjälp kan du vända dig till Stockholms stads miljöförvaltning, där inomhusmiljö i bostäder hör till avdelningen för miljö- och hälsoskydd. Enligt " + _FOHM + " kostar kommunens tillsyn ingenting för dig som boende.</p>"
   "<p>Äger du villa eller radhus i Stockholmsområdet står du själv för saneringen. Kontrollera om hemförsäkringen eller villaförsäkringen har ett skadedjursskydd innan du beställer.</p>"
   + _kallor(("Stockholms stad: Miljöförvaltningen", "https://start.stockholm/globalassets/start/om-stockholms-stad/organisation/fackforvaltningar/miljoforvaltningen/mf-broschyr-2024.pdf"), ("Folkhälsomyndigheten", "https://www.fohm.se/globalassets/livsvillkor-levnadsvanor/halsoskydd-miljohalsa/inomhusmiljo/informationsblad/har-du-problem-med-inomhusmiljon-i-din-bostad.pdf"))),
 ],
 "Göteborg": [
  ("Råttor och skadedjur i Göteborg",
   "<p>Råttorna har ökat i Göteborg, och nedskräpning och fågelmatning pekas ut som viktiga orsaker. Staden placerar ut fällor på allmänna platser där råttor återkommer.</p>"
   "<p>I bostaden gäller samma ordning som i resten av landet: kontakta hyresvärden eller bostadsrättsföreningen först. Får du inte hjälp kan du vända dig till kommunens miljöförvaltning, som har tillsyn över inomhusmiljön enligt miljöbalken.</p>"
   + _kallor(("SVT: Nedskräpningen lockar råttor till Göteborg", "https://www.svt.se/nyheter/lokalt/vast/rattorna-okar-i-goteborg"), ("SVT: Digitala fällor fångar allt fler råttor i Göteborg", "https://www.svt.se/nyheter/lokalt/vast/digitala-fallor-fangar-allt-fler-rattor-i-goteborg-fallan-skickar-sms-till-oss"), ("Folkhälsomyndigheten", "https://www.fohm.se/globalassets/livsvillkor-levnadsvanor/halsoskydd-miljohalsa/inomhusmiljo/informationsblad/har-du-problem-med-inomhusmiljon-i-din-bostad.pdf"))),
 ],
 "Malmö": [
  ("Vem du kontaktar i Malmö",
   "<ul><li><b>Råttor eller andra skadedjur i eller kring huset:</b> kontakta fastighetsägaren i första hand.</li>"
   "<li><b>Råttor i avloppet:</b> vänd dig till VA Syd.</li>"
   "<li><b>Fastighetsägaren gör ingenting:</b> kontakta Malmö stads miljöförvaltning. Det du skriver till förvaltningen blir allmän handling.</li>"
   "<li><b>Egen villa:</b> kontakta oftast ditt försäkringsbolag.</li>"
   "<li><b>Råttor på gator, torg och i parker:</b> anmäl till Malmö stad.</li></ul>"
   "<p>Malmö stad anger att byggaktiviteter är en orsak till att det finns mycket råttor i staden. Enligt staden ska det också i varje fastighet finnas information om vilket saneringsföretag hyresvärden anlitar, så att hyresgäster kan anmäla direkt till företaget.</p>"
   + _kallor(("Malmö stad: Råttor i fastigheten eller avloppet", "https://malmo.se/Bo-och-leva/Bygga-och-bo/Inomhusmiljo/Rattor-i-fastigheten-eller-avloppet.html"), ("Malmö stad: Råttor i stadsmiljön", "https://malmo.se/Bo-och-leva/Stadsmiljo-och-trafik/Skotsel-och-underhall/Rattor-i-stadsmiljon.html"), ("Malmö stad: Miljön i fastigheten", "https://malmo.se/For-foretag-och-verksamheter/For-fastighetsagare/Skotsel-och-underhall-av-din-fastighet/Miljon-i-fastigheten.html"))),
 ],
 "Uppsala": [
  ("Vad Uppsala kommun säger",
   "<p>Uppsala kommun skriver att din bostad ska vara fri från möss, kackerlackor, vägglöss och andra skadedjur. Upptäcker du skadedjur ska du anmäla det till hyresvärden eller bostadsrättsföreningen. Om du inte får hjälp, eller om problemet finns kvar, kan du kontakta kommunens miljöförvaltning.</p>"
   "<p>Fastighetsägare i Uppsala ska ha rutiner för skadedjur och ohyra i sin egenkontroll, som kommunen kan granska vid tillsyn.</p>"
   + _kallor(("Uppsala kommun: Inomhusmiljön i din bostad", "https://www.uppsala.se/globalassets/bygga-och-bo/informationsblad/inomhusmiljon-i-din-bostad-sv.pdf"), ("Uppsala kommun: Egenkontroll för fastighetsägare", "https://www.uppsala.se/contentassets/69600e31798c49c5b2c1e65d2302e15e/egenkontroll-for-fastighetsagare_september-2020.pdf"))),
 ],
 "Västerås": [
  ("Råttor och avfall i Västerås",
   "<p>Västerås stads miljö- och hälsoskyddsförvaltning har kontrollerat återvinningsstationer i kommunen och hittat brister vid ungefär hälften, främst nedskräpning. Skräp och matavfall drar till sig råttor, så det lönar sig att hålla rent kring sophus och förråd.</p>"
   "<p>Har du råttor eller möss i bostaden kontaktar du hyresvärden eller föreningen. Får du inte hjälp kan du vända dig till miljö- och hälsoskyddsförvaltningen, som har tillsyn över inomhusmiljön. Äger du huset själv, kontrollera försäkringen innan du beställer sanering.</p>"
   + _kallor(("SVT: Stora problem med nedskräpning vid återvinningarna", "https://www.svt.se/nyheter/lokalt/vastmanland/sopproblem-vid-atervinningarna"), ("Folkhälsomyndigheten", "https://www.fohm.se/globalassets/livsvillkor-levnadsvanor/halsoskydd-miljohalsa/inomhusmiljo/informationsblad/har-du-problem-med-inomhusmiljon-i-din-bostad.pdf"))),
 ],
}

def ortlankar(related, local):
    """Länkar från en guide till ortssidor för samma skadedjur."""
    valda = [l for l in local if l["pest"] in related] or [l for l in local if l["pest"] in ("ovriga-skadedjur", "ovrig-sanering")]
    return "".join(f'<a href="/{l["slug"]}/">{l["h1"]}</a>' for l in valda[:8]) + '<a href="/orter/">Alla orter</a>'

