# -*- coding: utf-8 -*-
"""Redaktionella tillägg för identifiering, lokala sökningar och vårsäsongen."""
from html import escape
from urllib.parse import quote

# Fotona hämtades från respektive filbeskrivning på Wikimedia Commons.
# Endast storleksändring och WebP-komprimering; ingen beskärning.
# De bearbetade CC BY-SA-filerna distribueras under samma licens.
# (bildfil, artikel-slug, art, vetenskapligt namn, kännetecken, original, fotograf, licens, licens-URL, bredd, höjd)
PHOTOS = [
    ("vaggloss", "vaggloss", "Vägglus", "Cimex lectularius", "Oval, platt och brun. Titta även efter mörka prickar i sängens skarvar.", "Cimex lectularius, face dorsale-2.jpg", "Louis-Marie Poissant", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/", 800, 536),
    ("kackerlackor", "kackerlackor", "Tysk kackerlacka", "Blattella germanica", "Två mörka streck på halsskölden och långa antenner.", "Blatella germanica 1.jpg", "Bagous", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/", 800, 533),
    ("silverfiskar", "silverfiskar", "Vanlig silverfisk", "Lepisma saccharinum", "Silverglänsande kropp, avsmalnande bakåt med tre spröt.", "Lepisma saccharina.jpg", "Soebe", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/", 800, 339),
    ("langsprotad-silverfisk", "langsprotad-silverfisk", "Långsprötad silverfisk", "Ctenolepisma longicaudatum", "Gråare, hårig och med långa spröt. Kan hittas även i torra rum.", "Ctenolepisma-longicaudata-01-fws.jpg", "Francisco Welter-Schultes", "CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/", 800, 586),
    ("mott-och-mal", "mott-och-mal", "Klädesmal", "Tineola bisselliella", "Liten enfärgad fjäril med smala vingar. Leta efter spinn och skadade ulltextilier.", "Tineola bisselliella 1.JPG", "Aiwok", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/", 535, 800),
    ("palsangrar", "palsangrar", "Brun pälsänger", "Attagenus smirnovi", "Oval skalbagge med mörk framkropp och brun bakkropp. Larver kan skada textilier.", "Attagenus smirnovi-s.jpg", "Magnefl", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/", 800, 484),
    ("myror", "myror", "Svart trädgårdsmyra", "Lasius niger", "Liten mörk myra, ofta i tydliga stigar mot söt mat.", "Lasius Niger.jpg", "Jens Buurgaard Nielsen", "CC BY-SA 2.5", "https://creativecommons.org/licenses/by-sa/2.5/", 800, 600),
    ("getingar", "getingar", "Vanlig geting", "Vespula vulgaris", "Gulsvart teckning med smal midja. Håll avstånd från bon.", "Vespula vulgaris- common wasp worker (49242597487).jpg", "gailhampshire", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/", 800, 723),
    ("fagelloppor", "fagelloppor", "Fågelloppa", "Ceratophyllus gallinae", "Liten, vinglös och tillplattad från sidan. Bilden visar ett mikroskoppreparat.", "010177250 2016 12 14-Scene-1-ScanRegion0.jpg", "Olha Schedrina / The Natural History Museum, London", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", 800, 662),
    ("rattor-och-moss", "rattor-och-moss", "Husmus", "Mus musculus", "Liten gnagare med spetsig nos och stora öron.", "House mouse (Mus musculus) 2808.jpg", "Ahunt", "CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/", 800, 540),
    ("ratta", "rattor-och-moss", "Brunråtta", "Rattus norvegicus", "Större och kraftigare än husmusen. Ett foto med storleksreferens kan hjälpa bedömningen.", "Rattus norvegicus (25854086324).jpg", "Donald Hobern", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/", 800, 533),
]

def photo_figure(photo, *, with_link=True):
    key, slug, name, latin, features, original, author, license_name, license_url, width, height = photo
    source = "https://commons.wikimedia.org/wiki/File:" + quote(original.replace(" ", "_"))
    url = f"/assets/images/skadedjur/{key}.webp"
    title = f'<a href="/kunskapsbank/{slug}/">{escape(name)}</a>' if with_link else escape(name)
    return (
        f'<figure class="species-photo"><a href="{url}" aria-label="Visa större foto av {escape(name)}">'
        f'<img src="{url}" width="{width}" height="{height}" alt="{escape(name)} ({escape(latin)})" loading="lazy" decoding="async"></a>'
        f'<figcaption><strong>{title}</strong><i>{escape(latin)}</i><p>{escape(features)}</p>'
        f'<p class="photo-credit">Foto: <a href="{source}" target="_blank" rel="noopener noreferrer">{escape(author)}</a> · '
        f'<a href="{license_url}" target="_blank" rel="noopener noreferrer">{escape(license_name)}</a> · Storleksändrad, WebP</p></figcaption></figure>'
    )

def photo_gallery(slug):
    photos = PHOTOS if slug == "identifiera-skadedjur" else [p for p in PHOTOS if p[1] == slug]
    if not photos:
        return ""
    intro = ("<p>Jämför fotona med det du hittat. Bilderna är förstorade och visar inte djurens verkliga storlek. "
             "Kännetecken, fyndplats och ett foto med linjal ger tillsammans bättre underlag; ett foto räcker inte alltid för säker artbestämning.</p>")
    return '<section class="species-gallery"><h2>' + ("Jämför med riktiga artfoton" if slug == "identifiera-skadedjur" else "Så ser djuret ut") + '</h2>' + intro + '<div class="species-grid">' + "".join(photo_figure(p, with_link=slug=="identifiera-skadedjur") for p in photos) + '</div></section>'

def municipal(title, url):
    return f'<p class="source-note">Läs kommunens information: <a href="{url}" target="_blank" rel="noopener noreferrer">{title}</a>.</p>'

# Slugs (inte stad) används så att samma tillägg inte hamnar på flera landningssidor.
LOCAL_DETAIL = {
    "vaggloss-stockholm": [
        ("Felanmäla vägglöss i Stockholms stad",
         "<p>Anmäl först fyndet via din hyresvärds eller förenings felanmälan. Bor du till exempel i en lägenhet på Södermalm, i Årsta eller i Hässelby är det fastighetsägaren som behöver få information om ett misstänkt angrepp. Ange port, berörda rum, när du upptäckte spåren och om du redan har fått ett ärendenummer. Det gör det lättare att samordna en inspektion utan att andra boende exponeras för onödiga uppgifter.</p>"
         "<p>Om du har kontaktat fastighetsägaren utan att få hjälp finns Stockholms stads digitala anmälan om inomhusmiljö. Den gäller störningar i Stockholms kommun – bor du i exempelvis Solna, Huddinge eller Nacka ska du i stället vända dig till respektive kommun. Spara gärna tidigare felanmälningar och svar.</p>"
         + municipal("Stockholms stad – anmälan om inomhusmiljö", "https://etjanster.stockholm.se/Inomhusmiljo/")),
        ("För dig som flyttar eller handlar begagnat i Stockholm",
         "<p>Vid flytt mellan bostäder eller om du hämtar en begagnad säng eller soffa, undersök sömmar och skarvar innan du tar in möbeln. Vägglöss kan följa med bagage och möbler; ett fynd säger inget om hur rent du har det hemma. Om du misstänker vägglöss, flytta inte möbeln vidare eller ställ den i ett gemensamt förråd. Be om råd innan du gör dig av med den.</p>"
         "<p>Skicka en förfrågan om du behöver hjälp att bedöma omfattningen. Bifoga närbilder av misstänkta insekter eller spår och beskriv om det gäller en lägenhet, villa eller ett hotell. Läs också vår <a href='/kunskapsbank/identifiera-skadedjur/'>bildguide</a>. Bett ensamma räcker inte för att avgöra att det är vägglöss.</p>"),
    ],
    "sanering-goteborg": [
        ("Rätt åtgärd på rätt plats i Göteborg",
         "<p>Göteborgs Stad skiljer mellan råttproblem på den egna fastigheten och problem hos någon som bor i lägenhet. För den egna villan är ett skadedjursföretag rätt väg; för en hyreslägenhet anmäler du i första hand till fastighetsägaren. På kommunens sida om råttor och skadedjur finns också vägen vidare till miljöförvaltningen om problemet inte åtgärdas.</p>"
         "<p>Beskriv platsen noggrant. En råtta vid ett avfallsutrymme i ett flerbostadshus i Majorna kräver en annan utredning än gnagspår i en krypgrund på Hisingen. Vid återkommande problem kan en kontroll av avfallskärl, dörrar och öppningar runt rör vara lika viktig som själva bekämpningen. Kommunen rekommenderar att avfallsutrymmen hålls rena och att kärlen går att stänga ordentligt.</p>"
         + municipal("Göteborgs Stad – problem med råttor och skadedjur", "https://goteborg.se/wps/portal/start/bygga-bo-och-leva-hallbart/boendemiljo-buller-och-luftkvalitet/problem-med-djur-i-staden/rattor-och-skadedjur")),
        ("Vad du behöver veta innan du beställer sanering",
         "<p>Kontrollera om din hyresvärd har ett befintligt avtal och om försäkringen omfattar det aktuella skadedjuret. En offert för ett getingbo under takfoten i en villa bör till exempel ange åtkomst och eventuell uppföljning. Vid misstänkt ohyra i en restaurang eller butik i centrala Göteborg behöver företaget i stället veta vilka lokaler som används för mat, lager eller personal och när verksamheten kan få tillträde.</p>"
         "<p>Avlusa är en förmedlingstjänst, inte en utförande saneringsfirma. Välj skadedjur, fastighetstyp och ditt postnummer så att förfrågan kan bedömas utan att du först behöver veta exakt vilken behandling som behövs. Se <a href='/kunskapsbank/identifiera-skadedjur/'>bilder på vanliga skadedjur</a> om du är osäker.</p>"),
    ],
    "skadedjursbekampning-malmo": [
        ("Råttor i Malmö: skilj på avlopp, gård och gata",
         "<p>Kommunens råd är särskilt användbara när problemet inte är inne i din bostad. Råttor kring huset eller på en gård i exempelvis Möllevången eller Limhamn bör först anmälas till husets ägare. Ser du djuren i själva avloppet är VA Syd rätt kontakt. Överfulla avfallskärl kan också anmälas dit, så att behovet av ändrad hämtning kan utredas. Råttor på kommunal mark kan anmälas via stadens information om råttor i stadsmiljön.</p>"
         "<p>Om skadedjursproblemet kring fastigheten kvarstår trots att du har felanmält kan Malmö stads miljöförvaltning vara nästa väg. Dokumentera var djuren har setts och vilka problem som återkommer. Bilder på platsen kan hjälpa fastighetsägaren att hitta lämpliga åtgärder. Lämna inte mat utomhus där råttor kan komma åt den.</p>"
         + municipal("Malmö stad – råttor i fastigheten eller avloppet", "https://malmo.se/Bo-och-leva/Bygga-och-bo/Inomhusmiljo/Rattor-i-fastigheten-eller-avloppet.html")),
        ("Sanering av andra skadedjur i Malmös bostäder och lokaler",
         "<p>För misstänkta vägglöss efter en resa, silverfiskar i en ny lägenhet eller insekter i en livsmedelslokal är det viktigt att art och omfattning bedöms separat. Ett litet kryp i badrummet innebär inte automatiskt att hela fastigheten behöver saneras. I flerbostadshus kan det däremot vara viktigt att anmäla återkommande fynd till föreningen så att även gemensamma utrymmen kan bedömas.</p>"
         "<p>Om du kontaktar oss, ange om problemet gäller en bostad, ett kontor, en restaurang eller gemensam yta. Postnumret avgör vilket geografiskt område förfrågan gäller. För vägglöss finns också vår särskilda sida om <a href='/vaggloss-malmo/'>vägglöss i Malmö</a>; där kan du läsa mer om vad du ska göra innan en inspektion.</p>"),
    ],
    "kackerlackor-uppsala": [
        ("Anmäl kackerlackor i studentbostad eller flerbostadshus",
         "<p>Om du delar kök eller korridor i ett studentboende i exempelvis Flogsta eller Rackarberget är det viktigt att beskriva både det rum där du hittade insekten och eventuella fynd i gemensamma utrymmen. Kontakta din bostadsförvaltare via deras felanmälan och följ instruktionerna; flytta inte matlådor eller kartonger till en annan bostad som en första lösning.</p>"
         "<p>Uppsala kommuns information om inomhusmiljön tar upp skadedjur som ett problem att anmäla till fastighetsägaren och beskriver hur du kan gå vidare om du inte får hjälp. Dokumentera när du gjorde anmälan, var insekterna syntes och om de har återkommit. Bor du i en annan kommun i Uppsala län ska du använda den kommunens kontaktvägar.</p>"
         + municipal("Uppsala kommun – om inomhusmiljön i din bostad (PDF)", "https://www.uppsala.se/contentassets/549de52923114a819738d2b9f27e6a58/miljoforvaltningen-informerar---om-inomhusmiljon-i-din-bostad_med-nya-bilder.pdf")),
        ("Tysk kackerlacka eller en tillfällig gäst?",
         "<p>En ensam brun insekt nära en balkong eller ett öppet fönster behöver inte vara en tysk kackerlacka. Den utomhuslevande markkackerlackan kan komma in av misstag. Återkommande fynd av små kackerlackor bakom köksutrustning är däremot ett skäl att begära bedömning. Se <a href='/kunskapsbank/identifiera-skadedjur/'>artfotona i identifieringsguiden</a> och fotografera gärna insekten ovanifrån med en storleksreferens.</p>"
         "<p>Om du ansvarar för en studentfastighet, restaurang eller annan lokal i Uppsala behöver en eventuell inspektion kunna omfatta gemensamma kök, soputrymmen och tekniska utrymmen. Ange i förfrågan om flera boende har gjort fynd. Undvik att själv sprida bekämpningsmedel i gemensamma kök innan fastighetsägaren fått en bedömning.</p>"),
    ],
    "rattsanering-vasteras": [
        ("Var finns problemet i Västerås?",
         "<p>En brunråtta vid ett sophus på Bäckby, gnagspår i ett garage i Hökåsen eller spillning i en lägenhet nära centrum är olika typer av problem. För att få rätt hjälp behöver du beskriva om fyndet finns inomhus, ute på fastigheten eller vid en gemensam avfallsplats. Ange flera fyndplatser om samma problem återkommer. En inspektion kan då fokusera både på var djuren tar sig in och på vad som lockar dem dit.</p>"
         "<p>Västerås stad rekommenderar kontakt med hyresvärd eller bostadsrättsförening först för boende i flerbostadshus, och med skadedjursfirma för villaägare. Om fastighetsägaren inte hanterar en störning i boendemiljön finns en e-tjänst för klagomål till miljö- och hälsoskyddsförvaltningen. Spara dokumentation av tidigare kontakter.</p>"
         + municipal("Västerås stad – boendemiljö och klagomål", "https://www.vasteras.se/bygga-bo-och-miljo/bostader-och-offentliga-lokaler/boendemiljo.html")),
        ("Be om en plan för att förhindra nya råttproblem",
         "<p>För en villa eller ett flerbostadshus är det värt att fråga vad som ingår i saneringsföretagets pris: inspektion, kontroll av åtkomstvägar, uppföljning och råd om avfallshantering. För fastighetsägare kan det vara lämpligt att samordna åtgärder med förvaltaren av soputrymmen och underhåll av dörrar och rörgenomföringar. Kontrollera även försäkringsvillkoren.</p>"
         "<p>Är det oklart om det är råtta eller mus ska du ange det i formuläret i stället för att gissa. Bifoga gärna ett foto av spår, taget utan direkt kontakt med djur eller spillning. Vår <a href='/kunskapsbank/rattor-och-moss/'>guide om råttor och möss</a> visar skillnaderna och vilka tecken som är värda att undersöka.</p>"),
    ],
}

FHI_ANT = "https://www.fhi.no/sk/skadedyrhandboka/maur/svart-jordmaur/"
FHI_WASP = "https://www.fhi.no/sk/skadedyrveilederen/veps-og-bier/stikkeveps/"
FHI_FLEA = "https://www.fhi.no/sk/skadedyrhandboka/smadyr-andre/fugleloppe/"
SEASON_DATE = "2026-12-18"
SPRING = {
    "slug": "skadedjur-pa-varen", "pest": "ovriga-skadedjur", "name": "Skadedjur på våren",
    "seo_title": "Skadedjur på våren – myror, getingar och fågelloppor | Avlusa",
    "title": "Skadedjur på våren – vad ska du hålla utkik efter?",
    "desc": "Förbered huset inför vår och sommar. Lär dig känna igen myror i köket, getingar nära huset och fågelloppor från bon.",
    "related": ["myror", "getingar", "loppor"], "date": SEASON_DATE,
    "sections": [
        ("Tidigt på våren: myror i köket",
         "<p>När temperaturen börjar stiga kan små svarta trädgårdsmyror leta sig in i huset efter mat. Några enstaka myror behöver inte betyda att du har ett bo inomhus. Följ var de kommer in, förvara söta livsmedel tätt och torka upp smulor och spill. Om myrorna fortsätter komma i stora mängder eller verkar bo i byggnaden kan art och boplats behöva bedömas.</p>"
         "<p>Stora myror som återkommer inomhus eller tecken på skador i trä är skäl att undersöka vidare. Läs <a href='/kunskapsbank/myror/'>guiden om myror och hästmyror</a>.</p>"),
        ("Vår till sommar: getingar nära huset",
         "<p>En getingdrottning kan börja bygga bo under våren, varefter samhället växer med säsongen. Titta på avstånd efter återkommande trafik till en öppning i takfoten, ett uthus eller marken. Getingar fyller en viktig roll i naturen, så ett bo långt från människor behöver ofta lämnas i fred. Ett bo vid entrén eller en lekplats kan däremot behöva bedömas.</p>"
         "<p>Undvik att störa, täppa igen eller försöka ta bort ett aktivt bo själv. Läs <a href='/kunskapsbank/getingar/'>mer om getingbon och när professionell hjälp behövs</a>.</p>"),
        ("Fågelloppor när våren börjar",
         "<p>Fågelloppor kan finnas kvar i och kring fågelbon och komma i kontakt med människor när temperaturen blir högre. Fynd nära en ventil, takfot eller fågelholk är relevant information. Bett säger dock inte säkert vilken art som orsakat dem. Försök inte riva ett bo som används och kontrollera med fastighetsägaren eller länsstyrelsen om en åtgärd kan göras på ett lagligt och säkert sätt.</p>"
         "<p>Se <a href='/kunskapsbank/fagelloppor/'>guiden om fågelloppor</a> för bilder, tecken och råd om nästa steg.</p>"),
        ("Checklista inför vår och sommar",
         "<ul><li>Gå igenom matförvaring, avfallsutrymmen och förråd.</li><li>Kontrollera om det finns synliga fuktskador eller öppningar där insekter tar sig in.</li><li>Observera getingar på avstånd; rör inte ett aktivt bo.</li><li>Dokumentera återkommande fynd med datum, plats och foto om det kan göras säkert.</li><li>Kontakta fastighetsägaren eller föreningen om problemet gäller gemensamma delar av huset.</li></ul>"
         "<p>Om du behöver hjälp kan du beskriva fyndet i formuläret och bifoga bilder. Vet du inte vilken art det är finns <a href='/kunskapsbank/identifiera-skadedjur/'>identifieringsguiden med riktiga foton</a>.</p>"),
    ],
    "faq": [
        ("När kommer myror in på våren?", "Små svarta trädgårdsmyror kan söka mat inomhus när våren blir varmare. Tidpunkten varierar med väder och plats."),
        ("Måste jag sanera ett getingbo?", "Nej. Om ett bo inte skapar konflikt med människor kan det ofta lämnas i fred. Om boet innebär en risk, be en fackperson bedöma det."),
    ],
    "sources": [("Folkehelseinstituttet – svart jordmaur", FHI_ANT), ("Folkehelseinstituttet – stikkeveps", FHI_WASP), ("Folkehelseinstituttet – fugleloppe", FHI_FLEA)],
}
SEASON_LINK = '<p class="note">Inför den varmare årstiden: <a href="/kunskapsbank/skadedjur-pa-varen/">checklista för skadedjur på våren</a>.</p>'
