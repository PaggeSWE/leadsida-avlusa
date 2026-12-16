# Drift och matchning för Avlusa

Sajten är statisk (GitHub Pages). Ingen kunddatabas, partnerlista, autentiseringsnyckel eller adminpanel ska exponeras i GitHub-repot eller i dist. Den befintliga n8n-webhookens adress, POST-metod och JSON-fält är oförändrade.

## Innan automatisk förmedling aktiveras

- Befintlig webhook sparar kundförfrågningar. Behåll den stabil.
- Skicka intern notifiering först efter att förfrågan sparats. Skicka helst en ärendereferens och länk till ett skyddat system, inte kundbilder eller fullständiga personuppgifter i mejlet.
- Hantera privata kunduppgifter i ett åtkomstskyddat system. Inget publikt läs-API.
- Skapa separat partnertabell: företag, organisationsnummer, godkänd kontaktväg, tjänster, postnummer/områden, kundtyper, avtal och aktiv/inaktiv status. Prospekt är inte anslutna partner.
- Skapa statusflöde: mottagen → under granskning → matchad → godkänd för förmedling → förmedlad → uppföljd. Separat avslags-/dubblettstatus. Förmedla aldrig om partner saknar bekräftad aktivering eller om uppgifterna inte får lämnas vidare.
- Vid utebliven matchning: informera kunden och gör det tydligt att någon kontakt inte kan garanteras.
- Säkerställ rättslig grund, verklig lagringstid (policyn anger högst tolv månader), information och rutiner för radering, åtkomst och återkallat samtycke, samt eventuella leverantörsavtal innan drift. Dokumentera partneravtal, mottagare och vilka data som förmedlas.

## Mätning

Den existerande dataLayer används fortsatt, utan namn, telefon, e-post, postnummer, fritext eller bilder i händelser.

| Händelse | När | Data |
| --- | --- | --- |
| lead_form_start | första ändringen | form_page |
| lead_form_step | nästa steg nås | form_page, step |
| lead_submit | webhook svarar framgångsrikt | form_page, pest, property, urgency |
| lead_form_view | formuläret syns (30 %) första gången | form_page |
| lead_form_error | ett steg stoppas av validering | form_page, step |

n8n-tabellen kan redan mäta antal mottagna leads per landningssida med befintligt fält `sida`. Lägg till rapportering på faktisk mottagen lead och status hos n8n, inte på klick på knappen. Testa mätningen med en separat testmiljö eller simulerad webhook. Om besök/avhopp ska registreras behövs ett separat, verifierat analysmål. Skicka inte analythändelser till kundförfrågans webhook. Sedan 2026-12-16 skickas view, start, step, error och submit dessutom som anonyma GET-anrop (`?e=<händelse>&s=<steg>`) till ett separat n8n-mål, `webhook/avlusa-matning` (flödet "Avlusa · Formulärmätning"), som bara räknar antal per dag och steg i tabellen AVLUSA – Formulärsteg. Inga cookies, ingen lagring i webbläsaren, inga personuppgifter och ingen sidadress skickas; anropen görs bara på avlusa.se. Syftet är baslinje för CRO-01 (avhopp per steg). Ingen extern analysplattform har aktiverats; bedöm integritet och eventuellt samtyckeskrav före anslutning.

## Bygg/test

`python3 build.py` bygger `dist/`. GitHub Actions publicerar endast denna katalog från main. Gamla root-filer ska inte publiceras.

Bild: `src/assets/images/madrassinspektion.webp` är en egen AI-genererad illustrationsbild, inte ett foto av en Avlusa-tekniker eller ett dokumenterat angrepp; skapad för Avlusa med ett promptmotiv av händer som inspekterar en madrassöm i ett skandinaviskt sovrum. Den är komprimerad till WebP. Artfoton länkas till källsidor; ingen bild av en art har AI-genererats.
