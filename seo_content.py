# -*- coding: utf-8 -*-
"""SEO-innehåll för avlusa.se: guider om ansvar, försäkring och kostnad samt fler lokala sidor.

Fakta i guiderna bygger på källorna som listas under varje guide. Uppdatera källorna
om texten ändras. Datum i DATE används som dateModified i strukturerad data och lastmod i sitemap.
"""

DATE = "2026-12-16"

# Guider i kunskapsbanken: /kunskapsbank/<slug>/
# pest = vilket formulärval som förifylls, related = skadedjursguider att länka till.
GUIDES = [
 {"slug":"vem-betalar-sanering","pest":"vaggloss","icon":"ovrig-sanering","seo_title":"Vem betalar sanering av skadedjur? Hyresrätt och villa | Avlusa","name":"Vem betalar saneringen?",
  "title":"Vem betalar sanering av skadedjur? Hyresrätt, bostadsrätt och villa",
  "desc":"Vem ansvarar för sanering av vägglöss, kackerlackor och andra skadedjur? Så fördelas ansvaret mellan hyresvärd, bostadsrättsförening och villaägare.",
  "related":["vaggloss","kackerlackor","rattor-och-moss"],
  "sections":[
   ("Kort svar","<p>Vem som ska ordna och betala saneringen beror främst på hur du bor. I hyresrätt och bostadsrätt är det i regel fastighetsägaren – hyresvärden eller bostadsrättsföreningen – som ansvarar för att bostaden blir fri från ohyra. Äger du villa eller fritidshus ansvarar du själv, men villaförsäkringen omfattar ofta sanering.</p>"),
   ("Fastighetsägaren har grundansvaret","<p>Enligt miljöbalken ska bostäder hållas fria från ohyra och andra skadedjur (9 kap. 9 §). Ansvaret ligger på den som äger fastigheten. Det betyder att hyresvärdar och bostadsrättsföreningar behöver ha rutiner för att förebygga, kontrollera och åtgärda skadedjur.</p>"),
   ("Bor du i hyresrätt","<ul><li>Kontakta hyresvärden så snart du misstänker skadedjur. Många hyresvärdar har avtal med en saneringsfirma.</li><li>Ohyra som är till men för dig räknas enligt hyreslagen som en brist i lägenheten (12 kap. 17 § jordabalken), och hyresvärden ska åtgärda den.</li><li>Försök inte sanera själv med sprejer innan saneraren har varit där – det kan sprida djuren vidare.</li></ul>"),
   ("Bor du i bostadsrätt","<p>Kontakta styrelsen eller förvaltaren direkt. Föreningen ansvarar för att fastigheten hålls fri från ohyra och har ofta en försäkring eller ett avtal som täcker saneringen. Grannlägenheter kan behöva kontrolleras, eftersom till exempel vägglöss och kackerlackor kan spridas genom väggar och rörschakt. Har du själv orsakat angreppet kan föreningen i vissa fall kräva ersättning.</p>"),
   ("Äger du villa eller fritidshus","<p>Då ansvarar du själv för saneringen. Sanering av skadedjur ingår normalt i villaförsäkringen, ofta genom ett avtal med ett skadedjursföretag. Kontrollera vilka djur som omfattas och hur stor självrisken är innan du beställer.</p>"),
   ("Vad räknas som ohyra?","<p>I hyres- och bostadsrättssammanhang brukar ohyra avse bland annat vägglöss, kackerlackor, myror och mjölbaggar. Råttor, möss, loppor och mal räknas ofta inte som ohyra i lagens mening, men fastighetsägaren har ändå ansvar för att hålla fastigheten fri från skadedjur. Vid tveksamhet – kontakta fastighetsägaren först.</p>"),
   ("Om du inte får hjälp","<p>Om hyresvärden eller föreningen inte åtgärdar problemet kan du vända dig till miljö- och hälsoskyddskontoret (miljöförvaltningen) i din kommun. De har tillsyn enligt miljöbalken och kan ställa krav på fastighetsägaren. Tillsynen kostar ingenting för dig som boende.</p>"),
   ("Dina egna möbler och kläder","<p>Fastighetsägaren ansvarar för bostaden, men det är inte säkert att den betalar för sanering av dina egna saker, till exempel säng och soffa vid vägglöss. Fråga hyresvärden eller föreningen vad som ingår, och kontrollera din egen försäkring.</p>"),
  ],
  "sources":[
   ("Miljöbalken 9 kap. 9 § via HSB:s genomgång av ansvar för ohyra","https://www.mynewsdesk.com/se/hsb_riksforbund/blog_posts/ohyra-och-skadedjur-vem-aer-ansvarig-118893"),
   ("Folkhälsomyndigheten: Har du problem med inomhusmiljön i din bostad?","https://www.fohm.se/globalassets/livsvillkor-levnadsvanor/halsoskydd-miljohalsa/inomhusmiljo/informationsblad/har-du-problem-med-inomhusmiljon-i-din-bostad.pdf"),
   ("Konsumenternas: Ingår sanering av skadedjur i hemförsäkringen?","https://www.konsumenternas.se/konsumentstod/fragor--svar/forsakringar/hemforsakringar/vad-som-ingar-och-behovet/ingar-sanering-av-skadedjur-i-hemforsakringen/"),
  ],
  "faq":[
   ("Måste hyresvärden betala sanering av vägglöss?","I regel ja. Ohyra som är till men för hyresgästen räknas som en brist i lägenheten, och hyresvärden ska åtgärda den. Kontakta hyresvärden direkt när du misstänker vägglöss."),
   ("Vem betalar sanering i en bostadsrätt?","Normalt bostadsrättsföreningen, som ansvarar för att fastigheten hålls fri från ohyra. Har du själv orsakat angreppet kan föreningen ibland kräva ersättning."),
   ("Vart vänder jag mig om hyresvärden inte gör något?","Till miljö- och hälsoskyddskontoret i din kommun. Tillsynen kostar ingenting för dig som boende."),
  ]},

 {"slug":"forsakring-skadedjur","pest":"vaggloss","icon":"rattor-och-moss","seo_title":"Täcker försäkringen skadedjur? Hem- och villaförsäkring | Avlusa","name":"Försäkring och skadedjur",
  "title":"Täcker försäkringen skadedjur? Hemförsäkring, villaförsäkring och bostadsrätt",
  "desc":"Ingår sanering av vägglöss och andra skadedjur i försäkringen? Skillnaden mellan hemförsäkring och villaförsäkring, och vad du ska kontrollera.",
  "related":["vaggloss","rattor-och-moss","husbock"],
  "sections":[
   ("Kort svar","<p>Bor du i lägenhet ingår sanering av skadedjur normalt inte i hemförsäkringen – där är det hyresvärden eller bostadsrättsföreningen som ska ordna saneringen. Bor du i villa ingår sanering av skadedjur däremot normalt i villaförsäkringen.</p>"),
   ("Lägenhet: hemförsäkringen täcker oftast inte saneringen","<p>Hemförsäkringen gäller främst dina saker och ditt ansvar. Själva saneringen av bostaden är fastighetsägarens ansvar. Kontakta därför hyresvärden eller föreningen först. Vid vägglöss behöver ofta även säng, soffa och textilier behandlas, och det är inte säkert att fastighetsägaren betalar för det – fråga ditt försäkringsbolag om ditt villkor ger något stöd.</p>"),
   ("Villa och fritidshus: ofta en del av villaförsäkringen","<p>Många villa- och villahemförsäkringar innehåller en skadedjursförsäkring som ger sanering mot till exempel insekter inomhus, råttor och möss samt aktiva getingbon i och omkring huset. Skydd mot träskadeinsekter som husbock och hästmyror kan vara ett tillägg som måste anges särskilt i försäkringsbrevet.</p>"),
   ("Bostadsrättsföreningens försäkring","<p>Många bostadsrättsföreningar har en fastighetsförsäkring eller ett avtal med ett skadedjursföretag som täcker sanering av lägenheterna. Kontakta styrelsen eller förvaltaren så får du veta vilket företag som ska anlitas och hur du går vidare.</p>"),
   ("Det här bör du kontrollera i villkoren","<ul><li>Vilka skadedjur som omfattas – villkoren räknar ofta upp djuren.</li><li>Om sanering av lösöre, som möbler och textilier, ingår.</li><li>Självrisken och om den skiljer sig från försäkringens vanliga självrisk.</li><li>Om du måste använda ett visst saneringsföretag.</li><li>Om skador på byggnaden ingår eller bara själva bekämpningen.</li></ul>"),
   ("Om försäkringen inte täcker","<p>Om försäkringen inte gäller kan du anlita ett saneringsföretag själv. Be om en bedömning på plats och ett skriftligt prisförslag innan arbetet börjar. Via Avlusa kan du skicka en förfrågan, så undersöker vi om ett lämpligt företag kan ta emot den.</p>"),
  ],
  "sources":[
   ("Konsumenternas: Ingår sanering av skadedjur i hemförsäkringen?","https://www.konsumenternas.se/konsumentstod/fragor--svar/forsakringar/hemforsakringar/vad-som-ingar-och-behovet/ingar-sanering-av-skadedjur-i-hemforsakringen/"),
   ("Konsumenternas: Villaförsäkring – skadedjur och hussvamp","https://www.konsumenternas.se/forsakringar/boendeforsakringar/villaforsakringar/skadedjur-och-hussvamp/"),
   ("Länsförsäkringar: Villkor skadedjursförsäkring (exempel)","https://www.lansforsakringar.se/globalassets/skane/dokument/villkor/skadedjur_vh_21-01.pdf"),
  ],
  "faq":[
   ("Ingår vägglöss i hemförsäkringen?","Normalt inte för själva saneringen av en lägenhet – den ska hyresvärden eller bostadsrättsföreningen ordna. I villaförsäkringen ingår sanering av skadedjur däremot normalt."),
   ("Täcker villaförsäkringen råttor och möss?","Ofta ja. Många villaförsäkringar omfattar sanering av råttor och möss inomhus. Kontrollera ditt villkor och självrisken."),
   ("Ingår husbock i villaförsäkringen?","Inte alltid. Skydd mot träskadeinsekter som husbock kan vara ett tillägg som måste stå i försäkringsbrevet."),
  ]},

 {"slug":"vad-kostar-sanering","pest":"vaggloss","icon":"ovriga-skadedjur","name":"Vad kostar sanering?",
  "title":"Vad kostar skadedjurssanering? Det här påverkar priset",
  "desc":"Vad kostar det att sanera vägglöss, kackerlackor eller råttor? Det här avgör priset, när någon annan betalar och hur du får ett tydligt prisförslag.",
  "related":["vaggloss","kackerlackor","rattor-och-moss"],
  "sections":[
   ("Kort svar","<p>Priset för skadedjurssanering varierar mycket – från en enklare insats mot ett getingbo till en omfattande sanering av vägglöss i flera rum med återbesök. Det finns inget fast pris som gäller överallt. Det viktigaste är att få en bedömning och ett skriftligt prisförslag innan arbetet börjar, och att först ta reda på om någon annan ska betala.</p>"),
   ("Kontrollera först vem som betalar","<p>Bor du i hyresrätt eller bostadsrätt är det i regel hyresvärden eller föreningen som ordnar och betalar saneringen av bostaden. Bor du i villa ingår sanering ofta i villaförsäkringen, mot självrisk. Läs mer i guiderna <a href=\"/kunskapsbank/vem-betalar-sanering/\">Vem betalar saneringen?</a> och <a href=\"/kunskapsbank/forsakring-skadedjur/\">Täcker försäkringen skadedjur?</a>.</p>"),
   ("Det här påverkar priset","<ul><li><strong>Vilket skadedjur det gäller.</strong> Vägglöss och kackerlackor kräver ofta flera behandlingar och uppföljning, medan ett getingbo kan åtgärdas vid ett besök.</li><li><strong>Hur omfattande angreppet är.</strong> Ett tidigt upptäckt angrepp är oftast enklare och billigare att få bort.</li><li><strong>Bostadens storlek</strong> och hur många rum som behöver behandlas.</li><li><strong>Metod</strong>, till exempel kemisk behandling, värmebehandling eller fällor och betesstationer.</li><li><strong>Antal återbesök</strong> och om uppföljning ingår.</li><li><strong>Behandling av möbler och textilier</strong>, som kan tillkomma.</li><li><strong>Tätning och förebyggande åtgärder</strong>, till exempel vid gnagare.</li></ul>"),
   ("Vänta inte","<p>Skadedjur som vägglöss och kackerlackor förökar sig snabbt. Ju längre ett angrepp pågår, desto fler behandlingar kan behövas. Vid omfattande angrepp i lägenheter kan kostnaden bli mycket hög – det är en av anledningarna till att fastighetsägare och föreningar ofta har försäkring eller avtal.</p>"),
   ("Så får du ett tydligt prisförslag","<ul><li>Beskriv vad du har sett, var och sedan hur länge.</li><li>Bifoga bilder – det gör det lättare att bedöma problemet.</li><li>Fråga vad som ingår: antal besök, uppföljning, garanti och eventuell behandling av möbler.</li><li>Be om priset skriftligt innan arbetet börjar.</li><li>Fråga om saneringen har garanti, till exempel ett kostnadsfritt återbesök om problemet kommer tillbaka.</li></ul>"),
   ("Gör så här","<p>Skicka en kostnadsfri förfrågan via Avlusa. Beskriv problemet och bifoga gärna bilder. Om ett lämpligt saneringsföretag kan ta emot förfrågan kan det kontakta dig, och ni kommer överens om pris och upplägg direkt med varandra.</p>"),
  ],
  "sources":[
   ("Fastighetstidningen: Vägglöss – kostnad och ansvar i bostadsrätt","https://fastighetstidningen.se/?p=58343"),
   ("Konsumenternas: Ingår sanering av skadedjur i hemförsäkringen?","https://www.konsumenternas.se/konsumentstod/fragor--svar/forsakringar/hemforsakringar/vad-som-ingar-och-behovet/ingar-sanering-av-skadedjur-i-hemforsakringen/"),
  ],
  "faq":[
   ("Vad kostar det att sanera vägglöss?","Det varierar med hur omfattande angreppet är, bostadens storlek, metod och antal återbesök. Be om en bedömning och ett skriftligt pris. I hyresrätt och bostadsrätt betalar normalt fastighetsägaren eller föreningen."),
   ("Varför skiljer sig priserna så mycket?","Priset beror på skadedjur, hur omfattande angreppet är, bostadens storlek, metod och antal återbesök. Jämför därför vad som ingår, inte bara priset."),
   ("Kostar det något att skicka en förfrågan via Avlusa?","Nej. Förfrågan är kostnadsfri och du bestämmer själv om du vill gå vidare."),
  ]},

 {"slug":"bett-pa-kroppen","pest":"vaggloss","name":"Bett på kroppen",
  "title":"Bett på kroppen – vägglöss, loppor eller myggor?",
  "desc":"Har du vaknat med bett? Så skiljer du bett från vägglöss, loppor och myggor, vilka tecken du ska leta efter i bostaden och när du bör skaffa hjälp.",
  "related":["vaggloss","loppor","myror"],
  "sections":[
   ("Bettet säger inte allt","<p>Det går sällan att säkert avgöra vilket djur som har bitit bara genom att titta på bettet. Människor reagerar olika – vissa får tydliga röda och kliande bett, andra får inga synliga märken alls. Reaktionen kan också komma först flera dagar senare. Leta därför efter spår i bostaden.</p>"),
   ("Vägglöss","<ul><li>Bett på hud som är bar när du sover, till exempel armar, axlar, hals och ansikte.</li><li>Bett som sitter i rad eller i grupper.</li><li>Små blodfläckar på lakanet och svarta prickar (avföring) i madrassens sömmar och sängens skarvar.</li><li>Tomma, ljusa skal och små platta, rödbruna insekter på 4–5 mm.</li></ul><p>Läs mer i guiden om <a href=\"/kunskapsbank/vaggloss/\">vägglöss</a>.</p>"),
   ("Loppor","<ul><li>Bett runt anklar och ben.</li><li>Ofta i hem med hund eller katt, men loppor kan också komma från fåglar eller gnagare i huset.</li><li>Små mörka insekter som hoppar.</li></ul><p>Läs mer i guiden om <a href=\"/kunskapsbank/loppor/\">loppor</a>.</p>"),
   ("Myggor och andra insekter","<p>Myggbett kommer oftast under den varma årstiden, sitter utspridda och följer inget mönster. Bett som fortsätter dyka upp varje natt, även vintertid, talar mer för vägglöss eller loppor.</p>"),
   ("Gör så här","<ul><li>Undersök sängen: sömmar, skarvar, sänggavel och lister nära sängen. Använd ficklampa.</li><li>Ta bilder på det du hittar – både bett och spår.</li><li>Flytta inte till ett annat rum eller en annan säng – vägglöss följer med.</li><li>Bor du i lägenhet: kontakta hyresvärden eller föreningen.</li><li>Kontakta vården om du får kraftiga reaktioner eller tecken på infektion.</li></ul>"),
  ],
  "sources":[
   ("NHS: Bedbugs","https://www.nhs.uk/conditions/bed-bugs/"),
   ("CDC: About Bed Bugs","https://www.cdc.gov/bed-bugs/"),
   ("Rentokil: Fakta om vägglöss","https://rentokil.com/se/tjanster/fakta-rad/skadedjur/vaggloss"),
  ],
  "faq":[
   ("Hur ser bett från vägglöss ut?","Ofta röda, kliande bett i rad eller grupp på hud som varit bar under natten. Vissa får inga synliga bett alls, så leta också efter spår i sängen."),
   ("Kan man ha vägglöss utan att få bett?","Ja. Alla reagerar inte på bett. Därför är spår i sängen, som svarta prickar och tomma skal, viktiga att leta efter."),
   ("Är bett från vägglöss farliga?","Vägglöss är inte kända för att sprida sjukdomar, men bett kan klia mycket och ge sömnproblem. Sök vård vid kraftiga reaktioner."),
  ]},
]

# Fler lokala landningssidor. Samma format som LOCAL i content.py.
LOCAL_EXTRA = [
 {"slug":"skadedjursbekampning-stockholm","pest":"ovriga-skadedjur","city":"Stockholm","h1":"Skadedjursbekämpning i Stockholm",
  "lead":"Problem med skadedjur i Stockholm? Beskriv vad det gäller så undersöker vi om ett skadedjursföretag i Stockholmsområdet kan ta emot din förfrågan.",
  "body":[
   ("Vanliga ärenden i Stockholmsområdet","<ul><li>Vägglöss och kackerlackor i flerbostadshus.</li><li>Råttor och möss i källare, sophus och villor.</li><li>Getingbon på balkonger och under takfötter på sommaren.</li><li>Pälsängrar och mal i garderober.</li></ul>"),
   ("Hyresrätt, bostadsrätt eller villa?","<p>I hyresrätt och bostadsrätt ska du först kontakta hyresvärden eller föreningen – fastighetsägaren ansvarar för att bostaden hålls fri från ohyra. Äger du villa ansvarar du själv, men villaförsäkringen omfattar ofta sanering. Läs mer i guiden <a href=\"/kunskapsbank/vem-betalar-sanering/\">Vem betalar saneringen?</a></p>"),
   ("Beskriv problemet så noga du kan","<p>Berätta vilket djur det gäller, var i bostaden du har sett det och sedan hur länge. Bilder gör det betydligt lättare för ett företag att bedöma ärendet och ge rätt råd från början.</p>"),
  ]},
 {"slug":"vaggloss-goteborg","pest":"vaggloss","city":"Göteborg","h1":"Vägglöss i Göteborg",
  "lead":"Har du hittat vägglöss i Göteborg? Skicka en förfrågan så undersöker vi om ett saneringsföretag i Göteborgsområdet kan ta emot den.",
  "body":[
   ("Agera tidigt","<p>Vägglöss förökar sig snabbt och gömmer sig i sängar, lister och möbler. Ett angrepp som upptäcks tidigt är oftast enklare att få bort. Flytta inte till ett annat rum eller en annan säng – lössen följer med.</p>"),
   ("Bor du i lägenhet?","<p>Kontakta hyresvärden eller bostadsrättsföreningen direkt. Fastighetsägaren ansvarar för att lägenheten blir fri från ohyra och har ofta avtal med en saneringsfirma. I flerbostadshus kan grannlägenheter behöva kontrolleras.</p>"),
   ("Inför saneringen","<ul><li>Tvätta textilier i minst 60 °C och förvara dem i förseglade påsar.</li><li>Släng inte möbler innan du fått råd – de går ofta att sanera.</li><li>Använd inte egna bekämpningsmedel före saneringen.</li></ul>"),
  ]},
 {"slug":"vaggloss-malmo","pest":"vaggloss","city":"Malmö","h1":"Vägglöss i Malmö",
  "lead":"Misstänker du vägglöss i Malmö? Beskriv problemet så undersöker vi om ett saneringsföretag i Malmö med omnejd kan ta emot förfrågan.",
  "body":[
   ("Tecken på vägglöss","<ul><li>Kliande bett i rad eller grupp efter natten.</li><li>Små blodfläckar på lakanet.</li><li>Svarta prickar i madrassens sömmar och sängens skarvar.</li><li>Tomma, ljusa skal nära sängen.</li></ul><p>Osäker? Läs guiden <a href=\"/kunskapsbank/bett-pa-kroppen/\">Bett på kroppen – vägglöss, loppor eller myggor?</a></p>"),
   ("Vem ska du kontakta?","<p>I hyresrätt eller bostadsrätt kontaktar du hyresvärden eller föreningen först. Äger du ditt hus ansvarar du själv, men kontrollera villaförsäkringen – sanering ingår ofta där.</p>"),
   ("Så får du bäst hjälp","<p>Beskriv hur länge du har haft problem, i vilka rum och om du nyligen har rest eller köpt begagnade möbler. Bifoga gärna bilder av spår eller insekter.</p>"),
  ]},
 {"slug":"rattor-stockholm","pest":"rattor-och-moss","city":"Stockholm","h1":"Råttor och möss i Stockholm",
  "lead":"Har du råttor eller möss i Stockholm? Skicka en förfrågan så undersöker vi om ett skadedjursföretag i Stockholmsområdet kan ta emot den.",
  "body":[
   ("Gnagare i stad och förort","<p>I tät stadsmiljö hittar råttor mat vid sophus, avlopp och gårdar, medan möss gärna söker sig in i villor, förråd och källare när det blir kallare. Gnagare kan skada kablar och isolering, så det är klokt att agera tidigt.</p>"),
   ("Tecken att leta efter","<ul><li>Spillning längs väggar, i skåp eller på vinden.</li><li>Gnagmärken på förpackningar, trä och kablar.</li><li>Ljud i väggar och bjälklag på kvällen.</li><li>Feta, mörka strykmärken längs väggar.</li></ul>"),
   ("Lägenhet eller villa?","<p>Ser du råttor eller möss i ett flerbostadshus ska du meddela fastighetsägaren eller föreningen. I villa ingår sanering av råttor och möss ofta i villaförsäkringen. Läs mer i guiden <a href=\"/kunskapsbank/forsakring-skadedjur/\">Täcker försäkringen skadedjur?</a></p>"),
  ]},
 {"slug":"skadedjursbekampning-orebro","pest":"ovriga-skadedjur","city":"Örebro","h1":"Skadedjursbekämpning i Örebro",
  "lead":"Behöver du hjälp med skadedjur i Örebro? Beskriv problemet så undersöker vi om ett företag i Örebroområdet kan ta emot din förfrågan.",
  "body":[
   ("Från lägenhet till villa","<p>I lägenheter handlar det ofta om insekter som vägglöss och kackerlackor, som kan spridas mellan bostäder. I villor och på landsbygden är gnagare, getingbon och myror vanligare ärenden.</p>"),
   ("Vanliga ärenden","<ul><li>Möss och råttor som söker sig in under hösten.</li><li>Getingbon under takfot och i förråd.</li><li>Hästmyror i fuktigt trä.</li><li>Vägglöss och kackerlackor i flerbostadshus.</li></ul>"),
   ("Innan du skickar förfrågan","<p>Kontrollera om hyresvärden, föreningen eller din villaförsäkring ska stå för saneringen. Beskriv sedan vad du har sett och bifoga gärna bilder.</p>"),
  ]},
 {"slug":"skadedjursbekampning-linkoping","pest":"ovriga-skadedjur","city":"Linköping","h1":"Skadedjursbekämpning i Linköping",
  "lead":"Skadedjur i Linköping? Skicka en förfrågan så undersöker vi om ett skadedjursföretag i Linköpingsområdet kan ta emot den.",
  "body":[
   ("Studentbostäder och flerbostadshus","<p>Linköping har många studentbostäder och flerbostadshus. Där kan insekter som vägglöss och kackerlackor spridas via möbler, resväskor och gemensamma utrymmen. Meddela hyresvärden direkt om du ser tecken på skadedjur.</p>"),
   ("Villor och radhus","<p>I villaområden är möss, råttor, myror och getingar vanliga ärenden. Kontrollera om villaförsäkringen omfattar sanering och vilken självrisk som gäller.</p>"),
   ("Så går det till","<p>Du beskriver problemet i formuläret. Om ett lämpligt företag kan ta emot förfrågan kan det kontakta dig, och ni kommer överens om pris och upplägg direkt.</p>"),
  ]},
 {"slug":"skadedjursbekampning-helsingborg","pest":"ovriga-skadedjur","city":"Helsingborg","h1":"Skadedjursbekämpning i Helsingborg",
  "lead":"Problem med skadedjur i Helsingborg? Beskriv vad det gäller så undersöker vi om ett företag i Helsingborgsområdet kan ta emot förfrågan.",
  "body":[
   ("Mildare klimat","<p>I södra Sverige kan vissa skadedjur vara aktiva under en längre del av året. Gnagare, getingar och myror är vanliga ärenden i villor, medan vägglöss och kackerlackor oftare berör lägenheter.</p>"),
   ("När ska du höra av dig?","<ul><li>När du ser gnagare eller spillning inomhus.</li><li>När ett getingbo sitter nära entré eller altan.</li><li>När du vaknar med bett och misstänker vägglöss.</li><li>När egna åtgärder inte räcker.</li></ul>"),
   ("Hyresrätt eller bostadsrätt","<p>Kontakta först hyresvärden eller föreningen. Fastighetsägaren ansvarar för att bostaden hålls fri från ohyra. Om du inte får hjälp kan du vända dig till kommunens miljöförvaltning.</p>"),
  ]},
 {"slug":"skadedjursbekampning-jonkoping","pest":"ovriga-skadedjur","city":"Jönköping","h1":"Skadedjursbekämpning i Jönköping",
  "lead":"Behöver du skadedjursbekämpning i Jönköping? Skicka en förfrågan så undersöker vi om ett företag i Jönköpingsområdet kan ta emot den.",
  "body":[
   ("Vanliga ärenden","<ul><li>Möss och råttor i villor, källare och garage.</li><li>Myror och hästmyror kring trähus.</li><li>Getingbon under sommaren.</li><li>Vägglöss efter resor eller köp av begagnade möbler.</li></ul>"),
   ("Trähus och fukt","<p>Hästmyror och andra träskadeinsekter trivs i fuktigt trä. Ser du sågspån vid lister eller stora svarta myror inomhus bör du låta en fackman bedöma problemet. Skydd mot träskadeinsekter kan vara ett tillägg i villaförsäkringen.</p>"),
   ("Beskriv problemet","<p>Ju mer information du ger, desto lättare är det för ett företag att bedöma ärendet. Berätta vad du har sett och var, och bifoga gärna bilder.</p>"),
  ]},
 {"slug":"skadedjursbekampning-norrkoping","pest":"ovriga-skadedjur","city":"Norrköping","h1":"Skadedjursbekämpning i Norrköping",
  "lead":"Skadedjur hemma i Norrköping? Beskriv problemet så undersöker vi om ett skadedjursföretag i Norrköpingsområdet kan ta emot din förfrågan.",
  "body":[
   ("Lägenhet","<p>Bor du i hyresrätt eller bostadsrätt ska du först kontakta hyresvärden eller föreningen. Det gäller särskilt vägglöss och kackerlackor, som kan behöva hanteras i flera lägenheter samtidigt.</p>"),
   ("Villa och fritidshus","<p>Möss och råttor söker sig gärna in när det blir kallare, och getingar bygger bo under sommaren. Sanering ingår ofta i villaförsäkringen – kontrollera villkoren innan du beställer.</p>"),
   ("Gör så här","<ul><li>Ta bilder på spår, djur eller bett.</li><li>Notera var och när du ser problemet.</li><li>Skicka en förfrågan och välj typ av fastighet.</li></ul>"),
  ]},
 {"slug":"skadedjursbekampning-umea","pest":"ovriga-skadedjur","city":"Umeå","h1":"Skadedjursbekämpning i Umeå",
  "lead":"Problem med skadedjur i Umeå? Skicka en förfrågan så undersöker vi om ett skadedjursföretag i Umeåområdet kan ta emot den.",
  "body":[
   ("Kalla vintrar driver in gnagare","<p>När temperaturen sjunker på hösten söker sig möss och råttor in i hus, förråd och garage. Små öppningar räcker för att en mus ska ta sig in, så tätning är ofta en lika viktig del av lösningen som bekämpningen.</p>"),
   ("Studentstad och flerbostadshus","<p>I studentbostäder och flerbostadshus kan vägglöss följa med möbler och resväskor. Meddela hyresvärden direkt om du misstänker vägglöss – ett tidigt upptäckt angrepp är enklare att få bort.</p>"),
   ("Beskriv ärendet","<p>Berätta vilket djur det gäller, var i bostaden du sett det och hur länge problemet har pågått. Bifoga gärna bilder.</p>"),
  ]},
 {"slug":"skadedjursbekampning-lund","pest":"ovriga-skadedjur","city":"Lund","h1":"Skadedjursbekämpning i Lund",
  "lead":"Har du skadedjur i Lund? Beskriv problemet så undersöker vi om ett företag i Lundaområdet kan ta emot förfrågan.",
  "body":[
   ("Studentbostäder","<p>Lund har många studentbostäder och korridorer med gemensamma kök. Där kan kackerlackor och vägglöss spridas mellan rum och lägenheter. Kontakta hyresvärden direkt om du ser tecken på skadedjur – vänta inte.</p>"),
   ("Villor och äldre hus","<p>I villor och äldre hus är gnagare, myror och getingar vanliga ärenden. Kontrollera om villaförsäkringen omfattar sanering och vilken självrisk som gäller.</p>"),
   ("Så går det till","<p>Skicka en kostnadsfri förfrågan. Om ett lämpligt företag kan ta emot den kan det kontakta dig, och du bestämmer själv om du vill gå vidare.</p>"),
  ]},
]
