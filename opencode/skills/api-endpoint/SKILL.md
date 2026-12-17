name: API Endpoint
description: Erabili FastAPI endpoint berri bat gehitzeko, Pydantic ereduarekin, probekin eta dokumentazioarekin.
---

# FastAPI endpoint berria

## Noiz erabili
Endpoint berri bat edo CRUD eragiketa bat gehitzean.

## Sarrerak
- Baliabidearen izena
- Eremuak eta motak
- Baimen-arauak

## Urratsak
1. Sortu Pydantic eskema `app/schemas.py`-n.
2. Gehitu ibilbidea `app/main.py`-n.
3. Gehitu zerbitzu-funtzioa `app/services.py`-n.
4. Idatzi probak `tests/`-n.
5. Eguneratu README.

## Onarpen-checklista
- [ ] Proba guztiak berde
- [ ] Sarrera balidatuta
- [ ] Erroreak 4xx moduan
- [ ] Dokumentazioa eguneratuta

## Adibidea
Endpoint bat: `GET /tickets/{id}`.
