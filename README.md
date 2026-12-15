# leadsida-avlusa

Leadsida för [avlusa.se](https://avlusa.se/).

## Bygg och verifiera

```sh
python3 build.py
python3 tests/test_build.py
node tests/test_form.cjs
```

Bygget skapar `dist/`. GitHub Actions hämtar typsnitten och publicerar den katalogen via GitHub Pages vid ändringar av main. Testerna skickar aldrig data till den riktiga lead-webhooken.

Se [drift och matchning](docs/lead-operations.md) för hur partneranslutning, kunduppgifter och konverteringsmätning ska hanteras. Kunddata, kontaktlistor, privata API-nycklar och intern administration hör inte hemma i det publika repot.
