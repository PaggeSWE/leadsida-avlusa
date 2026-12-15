# -*- coding: utf-8 -*-
"""Innehåll för avlusa.se. Inga påhittade siffror, omdömen, partners eller svarstider."""

# Linjeikoner (viewBox 0 0 48 48, stroke=currentColor)
ICONS = {
"vaggloss": '<ellipse cx="24" cy="27" rx="10" ry="12"/><path d="M24 15c-3 0-5 2-5 4h10c0-2-2-4-5-4z"/><path d="M21 14l-3-5M27 14l3-5"/><path d="M14 22l-6-3M14 28h-7M15 34l-6 4M34 22l6-3M34 28h7M33 34l6 4"/><path d="M19 26h10M18 31h12"/>',
"kackerlackor": '<path d="M24 12c-6 0-9 6-9 15s4 13 9 13 9-4 9-13-3-15-9-15z"/><path d="M24 18v22"/><path d="M21 12c-3-4-7-6-12-6M27 12c3-4 7-6 12-6"/><path d="M15 22l-7-2M15 29l-8 1M16 35l-6 5M33 22l7-2M33 29l8 1M32 35l6 5"/>',
"rattor-och-moss": '<path d="M9 31c0-8 7-14 16-14 7 0 12 4 14 10l3 2-3 3c-2 2-5 3-9 3H14c-3 0-5-2-5-4z"/><circle cx="31" cy="18" r="4"/><circle cx="35.5" cy="27" r=".8" fill="currentColor"/><path d="M9 31c-3 1-5 4-4 7"/><path d="M18 35v3M27 35v3"/>',
"silverfiskar": '<path d="M12 24c6-7 16-8 24-4l-3 4 3 4c-8 4-18 3-24-4z"/><path d="M36 20l6-5M36 24h7M36 28l6 5"/><path d="M12 24c-2-2-5-4-8-4M12 24c-2 2-5 4-8 4"/><path d="M19 20v8M24 19v10M29 19v10"/>',
"myror": '<circle cx="12" cy="25" r="4"/><ellipse cx="22" cy="25" rx="4" ry="3.5"/><ellipse cx="35" cy="25" rx="7" ry="5.5"/><path d="M10 21l-3-6M14 21l1-6"/><path d="M20 22l-4-7M22 22v-8M24 22l4-7M20 28l-4 7M22 28v8M24 28l4 7"/>',
"getingar": '<ellipse cx="27" cy="29" rx="11" ry="7"/><circle cx="13" cy="27" r="4"/><path d="M23 23v12M29 22.5v13M35 24v10"/><path d="M38 29l5 1"/><path d="M20 22c-2-7 2-12 8-12 1 5-2 10-8 12zM26 22c3-6 9-8 14-5-2 5-8 7-14 5z"/><path d="M11 23l-3-5"/>',
"palsangrar": '<ellipse cx="24" cy="26" rx="9" ry="11"/><path d="M24 15v22"/><path d="M21 15c0-3 1-5 3-5s3 2 3 5"/><circle cx="20" cy="22" r="1.2" fill="currentColor"/><circle cx="28" cy="25" r="1.2" fill="currentColor"/><circle cx="20" cy="30" r="1.2" fill="currentColor"/><circle cx="28" cy="32" r="1.2" fill="currentColor"/><path d="M15 22l-5-2M15 29h-6M16 34l-5 4M33 22l5-2M33 29h6M32 34l5 4"/>',
"mott-och-mal": '<path d="M24 14v22"/><path d="M24 17C18 9 7 10 6 17c-1 6 8 9 18 8"/><path d="M24 17c6-8 17-7 18 0 1 6-8 9-18 8"/><path d="M24 25c-5 2-10 6-9 11 4 1 8-3 9-7M24 25c5 2 10 6 9 11-4 1-8-3-9-7"/><path d="M23 14l-3-5M25 14l3-5"/>',
"loppor": '<path d="M12 30c0-9 6-16 15-16 6 0 10 4 10 9 0 7-7 12-15 12-6 0-10-2-10-5z"/><path d="M12 28c-3-2-5-5-4-8"/><path d="M30 33l5 5 6-2M26 35l2 6M18 35l-2 6"/><path d="M33 35c4-2 8 0 9 4"/>',
"husbock": '<ellipse cx="24" cy="29" rx="7" ry="11"/><path d="M24 18v22"/><circle cx="24" cy="15" r="3"/><path d="M22 13C16 9 11 4 4 4M26 13c6-4 11-9 18-9"/><path d="M17 24l-6-2M17 30h-7M18 36l-5 4M31 24l6-2M31 30h7M30 36l5 4"/>',
"ovriga-skadedjur": '<circle cx="21" cy="21" r="11"/><path d="M29 29l11 11"/><path d="M17 21h8M21 17v8"/>',
"ovrig-sanering": '<path d="M24 6l14 5v10c0 10-6 17-14 21-8-4-14-11-14-21V11z"/><path d="M18 24l4 4 8-9"/>',
}

# Skadedjur / kategorier. text = kunskapsbankens artikel (HTML-fragment).
PESTS = [
 {"slug":"vaggloss","name":"Vägglöss","short":"Små, platta insekter som gömmer sig nära sängen och biter nattetid.",
  "title":"Vägglöss – så känner du igen dem och får hjälp",
  "desc":"Lär dig känna igen vägglöss, vad du kan göra själv och varför ett vägglössangrepp nästan alltid kräver professionell sanering.",
  "sections":[
   ("Så känner du igen vägglöss","<p>Vuxna vägglöss är rödbruna, platta och ungefär lika stora som en äppelkärna. De är nattaktiva och gömmer sig dagtid i springor nära där människor sover: i sängramar, madrassömmar, sänggavlar, bakom lister och i eluttag.</p><p>Vanliga tecken är bett i rader eller grupper som kliar, små svarta prickar (spillning) på madrass och lakan, blodfläckar på sängkläderna och avlagda skal.</p>"),
   ("Hur sprids de?","<p>Vägglöss förflyttar sig inte långa sträckor på egen hand. De följer oftast med i bagage, kläder och begagnade möbler, till exempel efter en resa eller ett köp på andrahandsmarknaden. I flerfamiljshus kan de också sprida sig mellan lägenheter via springor och genomföringar.</p>"),
   ("Det här kan du göra direkt","<ul><li>Flytta inte till ett annat rum att sova i – risken är att angreppet sprids.</li><li>Tvätta sängkläder och textilier i minst 60 °C och torktumla varmt.</li><li>Lägg sådant som inte tål tvätt i förseglade påsar.</li><li>Släng inte möbler innan en sanerare har sett dem – det kan sprida lössen i huset.</li><li>Kontakta din hyresvärd om du bor i hyresrätt.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Nästan alltid. Vägglöss är svåra att få bort själv eftersom de gömmer sig djupt och tål svält länge. En sanerare kan inspektera, avgöra hur omfattande angreppet är och kombinera metoder som värmebehandling, mekanisk sanering och uppföljning. Många hemförsäkringar omfattar sanering av vägglöss – kontrollera med ditt försäkringsbolag.</p>"),
  ]},
 {"slug":"kackerlackor","name":"Kackerlackor","short":"Snabba, ljusskygga insekter som trivs i varma och fuktiga utrymmen.",
  "title":"Kackerlackor – identifiering, förebyggande och sanering",
  "desc":"Så vet du om du har kackerlackor, var de brukar gömma sig och varför ett angrepp bör hanteras av en saneringsfirma.",
  "sections":[
   ("Så känner du igen kackerlackor","<p>Kackerlackor är platta, bruna insekter med långa antenner som rör sig snabbt och undviker ljus. I svenska bostäder är tyska kackerlackan vanligast. De syns oftast nattetid i kök och badrum, nära värmekällor, avlopp och vitvaror.</p><p>Tecken på angrepp är levande eller döda djur, små mörka spillningskorn, äggkapslar och en unken lukt vid större angrepp.</p>"),
   ("Varför är de ett problem?","<p>Kackerlackor kan förorena livsmedel och ytor och förökar sig snabbt. Eftersom de gömmer sig i hålrum bakom skåp och i installationer är det svårt att se hur stort angreppet egentligen är.</p>"),
   ("Förebygg och begränsa","<ul><li>Förvara mat i tättslutande burkar och torka upp spill.</li><li>Töm soporna ofta och håll diskbänken torr över natten.</li><li>Täta springor runt rör och genomföringar.</li><li>Undvik egna sprejer – de kan sprida djuren till fler utrymmen.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Så fort du ser kackerlackor inomhus. En sanerare använder bland annat betesmedel och uppföljande kontroller, och i flerbostadshus behöver ofta flera lägenheter behandlas samtidigt.</p>"),
  ]},
 {"slug":"rattor-och-moss","name":"Råttor och möss","short":"Gnagare som söker sig inomhus, särskilt under hösten och vintern.",
  "title":"Råttor och möss – tecken, förebyggande och bekämpning",
  "desc":"Så skiljer du på råttor och möss, hittar ingångsvägarna och förstår när det är dags att anlita en skadedjursfirma.",
  "sections":[
   ("Råtta eller mus?","<p>Husmusen är liten med stora öron och lång svans. Brunråttan är betydligt större och kraftigare, med trubbig nos och kortare svans i förhållande till kroppen. Spillningen skiljer sig också: musspillning är liten som riskorn, råttspillning är större.</p>"),
   ("Vanliga tecken","<ul><li>Spillning längs väggar, i skåp och på vinden.</li><li>Gnagmärken på förpackningar, kablar och trä.</li><li>Prassel i väggar och bjälklag, särskilt kvällstid.</li><li>Feta smutsränder längs gångvägar.</li></ul>"),
   ("Förebygg","<ul><li>Täta hål och springor – möss tar sig igenom mycket små öppningar.</li><li>Förvara fågelfrö, djurfoder och mat i stängda kärl.</li><li>Håll rent runt huset och sopkärl.</li><li>Kontrollera ventiler, avlopp och rörgenomföringar.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Om du ser återkommande tecken, hör gnagare i konstruktionen eller misstänker råttor. Råttor kan orsaka skador på el och isolering och sprida smitta. En skadedjursfirma hittar ingångsvägar, sätter upp säker bekämpning och tätar huset.</p>"),
  ]},
 {"slug":"silverfiskar","name":"Silverfiskar","short":"Fuktälskande insekter som oftast syns i badrum och källare.",
  "title":"Silverfiskar och papperssilverfiskar – vad gör man?",
  "desc":"Skillnaden mellan silverfisk och papperssilverfisk, vad de säger om fukten i bostaden och hur de bekämpas.",
  "sections":[
   ("Så känner du igen dem","<p>Silverfiskar är små, avlånga och silverglänsande med tre spröt i bakändan. De trivs i fuktiga utrymmen som badrum och tvättstugor. Papperssilverfisken är något större, gråare och klarar torrare miljöer – den kan finnas i hela bostaden och i nyproducerade hus.</p>"),
   ("Är de farliga?","<p>Silverfiskar sprider inte sjukdomar men kan vara ett tecken på fuktproblem. Papperssilverfiskar kan skada papper, böcker och tapeter vid större förekomst.</p>"),
   ("Det här kan du göra","<ul><li>Vädra och sänk luftfuktigheten i badrum.</li><li>Åtgärda läckor och fuktskador.</li><li>Dammsug noga längs golvlister.</li><li>Fogar och springor kan tätas.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Vid papperssilverfiskar eller om problemet återkommer trots åtgärder. En sanerare kan använda betesmedel och ge råd om fuktkällor.</p>"),
  ]},
 {"slug":"myror","name":"Myror","short":"Från sockermyror i köket till hästmyror som kan skada trä.",
  "title":"Myror inomhus – från sockermyror till hästmyror",
  "desc":"Så vet du vilken sorts myror du har, varför hästmyror är allvarligare och hur du blir av med myror inomhus.",
  "sections":[
   ("Vilken myra är det?","<p>Små myror i köket som följer stigar mot söt mat är vanligast. Hästmyror är stora, svarta myror som kan bygga bon i trä – ofta fuktigt trä – och kan på sikt skada konstruktioner. Faraomyror är mycket små, ljusa och förekommer främst i flerbostadshus.</p>"),
   ("Tecken på hästmyror","<ul><li>Stora svarta myror inomhus under vår och sommar.</li><li>Fint sågspån vid lister, fönster eller i krypgrund.</li><li>Prasslande ljud i väggar.</li></ul>"),
   ("Förebygg","<ul><li>Torka upp spill och förvara söt mat tätt.</li><li>Täta springor vid grund och fönster.</li><li>Håll buskar och ved borta från husväggen.</li><li>Åtgärda fuktigt trä.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Alltid vid misstanke om hästmyror eller faraomyror, och när myror återkommer trots egna åtgärder. En sanerare kan lokalisera boet och behandla det.</p>"),
  ]},
 {"slug":"getingar","name":"Getingar","short":"Getingbon nära entré, altan eller under takfoten.",
  "title":"Getingar och getingbon – när och hur ska de tas bort?",
  "desc":"När ett getingbo behöver tas bort, varför du inte ska göra det själv och vad du kan göra för att minska risken för getingar.",
  "sections":[
   ("När är getingar ett problem?","<p>Getingar gör nytta i naturen men ett bo nära entréer, lekplatser, altaner eller under takfoten kan innebära risk för stick, särskilt för den som är allergisk. Boet byggs under våren och växer under sommaren.</p>"),
   ("Ta inte bort boet själv","<p>Getingar försvarar sitt bo. Att slå ner eller spreja ett bo utan rätt skyddsutrustning kan leda till många stick. Bon kan också sitta dolt i väggar eller mark.</p>"),
   ("Förebygg","<ul><li>Håll utflyktsmat och dryck täckt utomhus.</li><li>Ha lock på sopkärl och kompost.</li><li>Kontrollera takfot, skjul och lekstugor tidigt på säsongen.</li></ul>"),
   ("När behövs professionell hjälp?","<p>När ett bo sitter nära där människor vistas eller är svårt att nå. En skadedjursfirma kan avlägsna eller behandla boet säkert.</p>"),
  ]},
 {"slug":"palsangrar","name":"Pälsängrar","short":"Små skalbaggar vars larver äter ull, päls och textilier.",
  "title":"Pälsängrar – små skalbaggar som skadar textilier",
  "desc":"Hur du känner igen pälsängrar och deras larver, vilka material som drabbas och hur du begränsar ett angrepp.",
  "sections":[
   ("Så känner du igen dem","<p>Pälsängrar är små, mörka och ovala skalbaggar som ofta syns i fönster under våren. Det är larverna – brunaktiga och håriga – som gör skada genom att äta keratin i ull, päls, fjädrar och damm.</p>"),
   ("Vanliga tecken","<ul><li>Hål i ylletröjor, mattor och möbeltyg.</li><li>Små håriga larver och larvskal i garderober och under möbler.</li><li>Skalbaggar vid fönster.</li></ul>"),
   ("Det här kan du göra","<ul><li>Dammsug noga, även under möbler och längs lister.</li><li>Tvätta eller frys angripna textilier.</li><li>Förvara ylle och päls i täta påsar.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Vid större angrepp, i hela bostaden eller när värdefulla textilier drabbas. En sanerare kan hitta källan och behandla effektivt.</p>"),
  ]},
 {"slug":"mott-och-mal","name":"Mott och mal","short":"Matmott i skafferiet och klädmal i garderoben.",
  "title":"Mott och mal – i skafferiet och garderoben",
  "desc":"Skillnaden mellan matmott och klädmal, hur du rensar ett angrepp och när du behöver hjälp av en sanerare.",
  "sections":[
   ("Matmott eller klädmal?","<p>Matmott är små nattfjärilar som lever i torra livsmedel som mjöl, gryn, nötter och fågelfrö. Klädmal är mindre, gulaktiga fjärilar vars larver äter ull och andra naturmaterial i garderoben.</p>"),
   ("Vanliga tecken","<ul><li>Spinntrådar och larver i matförpackningar.</li><li>Små fjärilar i kök eller garderob.</li><li>Hål i ylleplagg.</li></ul>"),
   ("Det här kan du göra","<ul><li>Släng angripna livsmedel och torka ur skåpen.</li><li>Förvara torrvaror i täta burkar.</li><li>Frys eller tvätta angripna kläder och dammsug garderoben.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Om problemet återkommer eller sprider sig, eller i verksamheter som hanterar livsmedel.</p>"),
  ]},
 {"slug":"loppor","name":"Loppor","short":"Ofta med husdjur eller från fåglar och gnagare i huset.",
  "title":"Loppor i hemmet – orsaker och åtgärder",
  "desc":"Var loppor kommer ifrån, hur du ser om du har loppor hemma och varför både djur och bostad behöver behandlas.",
  "sections":[
   ("Så känner du igen loppor","<p>Loppor är små, mörka och hoppar långt. Bett syns ofta runt anklar och ben. Hund- och kattloppor är vanligast, men loppor kan också komma från fågelbon eller gnagare i huset.</p>"),
   ("Varför återkommer de?","<p>Bara en liten del av lopporna finns på djuret. Ägg och larver finns i mattor, sängar och springor, och nya loppor kläcks i omgångar.</p>"),
   ("Det här kan du göra","<ul><li>Behandla husdjuren – rådgör med veterinär.</li><li>Dammsug ofta och töm dammsugaren direkt.</li><li>Tvätta djurens bäddar varmt.</li></ul>"),
   ("När behövs professionell hjälp?","<p>Om problemet kvarstår trots åtgärder, om det inte finns husdjur, eller om lopporna kan komma från fåglar eller gnagare i byggnaden.</p>"),
  ]},
 {"slug":"husbock","name":"Husbock","short":"Trälevande skalbagge vars larver kan skada konstruktionsvirke.",
  "title":"Husbock – en allvarlig skadegörare i trä",
  "desc":"Så känner du igen husbock och angrepp i takstolar och bjälklag, och varför det kräver en fackkunnig bedömning.",
  "sections":[
   ("Vad är husbock?","<p>Husbock är en skalbagge vars larver lever i torrt barrträ, till exempel takstolar och bjälklag, i flera år innan de blir fullvuxna. Angrepp förekommer främst i vissa delar av Sverige, men kan finnas på fler håll.</p>"),
   ("Tecken på angrepp","<ul><li>Ovala utgångshål i virket.</li><li>Borrmjöl under takstolar och bjälkar.</li><li>Gnagande ljud från virket under varma perioder.</li><li>Ytan på virket ger efter när man trycker.</li></ul>"),
   ("Varför är det allvarligt?","<p>Larverna kan försvaga bärande konstruktioner utan att det syns på ytan. Ett angrepp kan pågå länge innan det upptäcks.</p>"),
   ("När behövs professionell hjälp?","<p>Vid minsta misstanke. En fackman behöver bedöma omfattningen och föreslå åtgärder, som kan omfatta behandling eller byte av virke.</p>"),
  ]},
 {"slug":"ovriga-skadedjur","name":"Övriga skadedjur","short":"Fåglar, ohyra, flugor eller något du inte känner igen.",
  "title":"Andra skadedjur – när du inte vet vad det är",
  "desc":"Har du skadedjur som inte passar in någon annanstans? Beskriv problemet så hjälper vi dig hitta rätt företag.",
  "sections":[
   ("Osäker på vad du har hemma?","<p>Det är vanligt att inte veta vilket djur det rör sig om. Ta gärna en bild och beskriv var och när du ser det. Bilder underlättar mycket för den som ska bedöma problemet.</p>"),
   ("Exempel på andra problem","<ul><li>Fåglar som bygger bo i ventiler eller under takpannor.</li><li>Flugor och fluglarver.</li><li>Skalbaggar i livsmedel.</li><li>Spindlar i stora mängder.</li></ul>"),
   ("Så går du vidare","<p>Skicka en förfrågan och beskriv problemet så noga du kan. Om vi hittar ett lämpligt företag kan förfrågan förmedlas dit.</p>"),
  ]},
 {"slug":"ovrig-sanering","name":"Övrig sanering","short":"Till exempel städning efter angrepp, lukt eller fågelsäkring.",
  "title":"Övrig sanering – när det inte bara handlar om skadedjur",
  "desc":"Behöver du sanering efter ett angrepp, fågelsäkring eller hjälp med något annat? Beskriv behovet så undersöker vi om det finns möjlighet att förmedla förfrågan.",
  "sections":[
   ("Vad kan det gälla?","<ul><li>Rengöring och sanering efter skadedjursangrepp.</li><li>Fågelsäkring av tak, balkonger och ventiler.</li><li>Tätning av ingångsvägar.</li><li>Kontroller inför köp eller försäljning.</li></ul>"),
   ("Så går du vidare","<p>Beskriv vad som behöver göras, vilken typ av fastighet det gäller och hur bråttom det är. Bifoga gärna bilder.</p>"),
  ]},
]

PROPERTY = ["Lägenhet","Villa eller radhus","Fritidshus","Bostadsrättsförening eller fastighet","Företag eller lokal"]
URGENCY = [("akut","Akut","Så snart som möjligt"),("vecka","Inom en vecka","Snart, men inte i dag"),("ingen","Ingen brådska","Jag vill planera")]

FAQ = [
 ("Kostar det något att skicka en förfrågan?","Nej. Det är kostnadsfritt att skicka en förfrågan och du förbinder dig inte till något. Om ett företag kontaktar dig kommer ni överens om pris och upplägg direkt."),
 ("Är Avlusa ett saneringsföretag?","Nej. Avlusa är en förmedlingstjänst. Vi utför inte själva sanering eller bekämpning utan undersöker om en förfrågan kan förmedlas till ett lämpligt saneringsföretag."),
 ("Vilka får mina uppgifter?","Om ett lämpligt saneringsföretag finns kan dina uppgifter förmedlas dit, så att företaget kan kontakta dig om din förfrågan. Läs mer i vår integritetspolicy."),
 ("Vad händer om det inte finns ett företag för mitt ärende?","Vi går igenom din förfrågan utifrån typ av skadedjur, fastighet och område. Om vi inte hittar ett lämpligt företag kan förfrågan inte förmedlas. Vid brådskande problem bör du även kontakta din hyresvärd, ditt försäkringsbolag eller en saneringsfirma direkt."),
 ("Varför vill ni ha postnummer?","Postnumret används för att hitta företag som arbetar i ditt område. Din fullständiga adress behöver du bara lämna till det företag du själv väljer att anlita."),
 ("Kan jag skicka bilder?","Ja. En eller flera bilder gör det mycket lättare för ett företag att förstå problemet och ge rätt råd från början."),
 ("Täcker försäkringen sanering?","Det beror på ditt försäkringsbolag och vilket skadedjur det gäller. Många hemförsäkringar omfattar sanering av vissa skadedjur. Kontakta ditt försäkringsbolag för besked."),
]

# Lokala landningssidor: (slug, pest-slug, rubrik, stad, unik text)
LOCAL = [
 {"slug":"vaggloss-stockholm","pest":"vaggloss","city":"Stockholm","h1":"Vägglöss i Stockholm",
  "lead":"Har du hittat vägglöss i Stockholm? Beskriv problemet så undersöker vi om ett saneringsföretag i Stockholmsområdet kan ta emot din förfrågan.",
  "body":[
   ("Vägglöss i en storstad","<p>Stockholm har många flerbostadshus, mycket resande och en stor andrahandsmarknad för möbler – faktorer som gör att vägglöss kan få fäste och spridas mellan lägenheter. Ju tidigare ett angrepp upptäcks och hanteras, desto enklare är det oftast att bli av med det.</p>"),
   ("Bor du i hyresrätt eller bostadsrätt?","<p>I hyresrätt ska du kontakta din hyresvärd, som ofta har avtal med en saneringsfirma. I bostadsrätt eller villa ansvarar du i regel själv – kontrollera vad hemförsäkringen omfattar. I en bostadsrättsförening kan det också vara bra att informera styrelsen, eftersom grannlägenheter kan behöva kontrolleras.</p>"),
   ("Inför att saneraren kommer","<ul><li>Flytta inte runt saker mellan rum.</li><li>Tvätta textilier i 60 °C och förvara dem i förseglade påsar.</li><li>Gör det lätt att komma åt sängar, lister och eluttag.</li></ul>"),
  ]},
 {"slug":"sanering-goteborg","pest":"ovrig-sanering","city":"Göteborg","h1":"Skadedjurssanering i Göteborg",
  "lead":"Behöver du sanering i Göteborg? Berätta vad det gäller så undersöker vi om ett företag i Göteborgsområdet kan ta emot förfrågan.",
  "body":[
   ("Från innerstaden till kranskommunerna","<p>Behovet ser olika ut i en lägenhet i centrala Göteborg och i en villa i någon av kranskommunerna. I flerbostadshus handlar det ofta om insekter som sprids mellan lägenheter, medan villor oftare drabbas av gnagare som söker sig in under den kalla årstiden.</p>"),
   ("Vanliga ärenden","<ul><li>Vägglöss och kackerlackor i lägenheter.</li><li>Råttor och möss i villor och källare.</li><li>Getingbon under sommaren.</li><li>Sanering och tätning efter ett angrepp.</li></ul>"),
   ("Så får du bäst hjälp","<p>Beskriv vad du har sett, var i bostaden och sedan hur länge. Bifoga gärna bilder. Ju mer information, desto lättare är det för företaget att ge rätt råd och ett rimligt prisförslag.</p>"),
  ]},
 {"slug":"skadedjursbekampning-malmo","pest":"ovriga-skadedjur","city":"Malmö","h1":"Skadedjursbekämpning i Malmö",
  "lead":"Problem med skadedjur i Malmö? Skicka en förfrågan så undersöker vi om ett saneringsföretag i Malmö med omnejd kan ta emot den.",
  "body":[
   ("Skadedjur i Skåne","<p>Det mildare klimatet i södra Sverige gör att vissa skadedjur kan vara aktiva under en längre del av året. I tät stadsmiljö som Malmö är gnagare och insekter som sprids mellan lägenheter vanliga ärenden.</p>"),
   ("När ska du höra av dig?","<ul><li>När du ser gnagare eller spår av dem inomhus.</li><li>När du hittar insekter som du inte känner igen.</li><li>När egna åtgärder inte räcker.</li></ul>"),
   ("Företag eller privatperson?","<p>Tjänsten fungerar både för privatpersoner och för företag, föreningar och fastighetsägare. Välj fastighetstyp i formuläret så att vi kan bedöma vilka företag som skulle kunna hantera uppdraget.</p>"),
  ]},
 {"slug":"kackerlackor-uppsala","pest":"kackerlackor","city":"Uppsala","h1":"Kackerlackor i Uppsala",
  "lead":"Har du sett kackerlackor i Uppsala? Beskriv problemet så undersöker vi om ett saneringsföretag i Uppsalaområdet kan ta emot förfrågan.",
  "body":[
   ("Studentboende och flerbostadshus","<p>Uppsala har många studentbostäder och flerbostadshus, där kackerlackor kan sprida sig via installationsschakt och gemensamma utrymmen. Det gör att ett angrepp ofta behöver hanteras i flera lägenheter samtidigt.</p>"),
   ("Gör så här först","<ul><li>Meddela hyresvärden eller föreningen direkt.</li><li>Undvik egna sprejer – de kan driva djuren vidare.</li><li>Förvara mat tätt och håll diskbänken torr.</li></ul>"),
   ("Vad händer sedan?","<p>En saneringsfirma inspekterar, sätter in åtgärder som betesmedel och följer upp tills problemet är borta. Beskriv i förfrågan var du har sett djuren och hur ofta.</p>"),
  ]},
 {"slug":"rattsanering-vasteras","pest":"rattor-och-moss","city":"Västerås","h1":"Råttsanering i Västerås",
  "lead":"Har du råttor eller möss i Västerås? Skicka en förfrågan så undersöker vi om ett skadedjursföretag i Västeråsområdet kan ta emot den.",
  "body":[
   ("Gnagare söker värme","<p>När det blir kallare ute söker sig råttor och möss in i villor, källare och förråd. Gnagare kan orsaka skador på kablar och isolering, så det är bra att agera tidigt.</p>"),
   ("Tecken att hålla utkik efter","<ul><li>Spillning i skåp, på vinden eller i garaget.</li><li>Gnagmärken på förpackningar och trä.</li><li>Ljud i väggar och bjälklag på kvällen.</li></ul>"),
   ("Långsiktig lösning","<p>Utöver bekämpning handlar det ofta om att hitta och täta ingångsvägarna. Ett skadedjursföretag kan göra båda delarna så att problemet inte kommer tillbaka.</p>"),
  ]},
]
