# pesa-specs

Versioned MQTT and HTTPS contracts, JSON Schemas and interoperability examples for Pesa Hub and Server.

**Arenduse algseis.** [Tööjärg](STATUS.md) · [Agendi juhised](AGENTS.md)

## Esimene kohalik kontroll

Käivita repo juures.

```sh
python3 tools/contract.py
python3 tests/check.py
```

## Täielik skeemikontroll

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python tests/validate.py
```

[MQTT](protocols/mqtt.md) · [HTTPS](protocols/https.md) · [Piirid](protocols/README.md)

Üks teema vastab ühele schemas/v1 ja examples failipaarile. Versioon 1.0.0-rc.1 on ettepanek. Enne muutust lisa test. Uuenda VERSION ja CHANGELOG.md, seejärel `python3 tools/contract.py --update`. Pärast ülevaatust märgi commit Git-tagiga. Tagasiühildumatu muudatus nõuab uut teemaversiooni. Mõlemad tarbijad võtavad kinnitatud muudatuse eraldi PR-iga kasutusele.

## Esimene ülesanne Codexile või Claude Code’ile

> Loe AGENTS.md ja STATUS.md. Teosta järgmine töö failides ja käivita testid. P0 · Käivita täielik skeemikontroll. Lisa negatiivsed näited igale teemale ja testid vigase tähtaja ning vale boot_id kohta. Tee nimekiri otsustest enne v1 kinnitamist. Uuenda tööjärge. Kirjelda piiranguid ning ära tee push’i.
