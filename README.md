# ARA 1866 — Airports Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1866 logo" width="420">

> Mega-hubs, terminals and transfer time — mapped before you fly.

## What it does

A local atlas of world airports: yearly passengers, terminal counts, region mix and a recommended minimum connection time per airport, with a filter by size and region.

**Passengers (million/year)** · **Terminals** · Suggested min. connection at largest hub (min): **65**

## Demo data (deterministic, offline)

| Airports Atlas | City / country | Passengers (million/year) | Terminals | Year |
|---|---|---:|---:|---:|
| Atlanta (ATL) | Atlanta, United States | 104.7 | 2 | 1925 |
| Dubai (DXB) | Dubai, UAE | 87 | 3 | 1960 |
| Dallas/Fort Worth (DFW) | Texas, United States | 81.8 | 5 | 1974 |
| London Heathrow (LHR) | London, United Kingdom | 79.2 | 4 | 1946 |
| Tokyo Haneda (HND) | Tokyo, Japan | 78.7 | 3 | 1931 |

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Run it

```sh
make serve        # or: ./bin/ara1866 serve
./bin/ara1866 demo
./bin/ara1866 plan exemplo/dados.json
```

Then open http://127.0.0.1:18660 — English by default, with PT/ES selector saved in your browser.

## API

`GET /api/health`, `GET /api/demo`, `POST /api/plan` with `{"threshold": number, "kind": "all"}`. CLI: `demo`, `plan exemplo/dados.json`, `grafico`, `serve`, `--version`.

## Tests

```sh
make check
```

`make check` runs the test suite (including EN/PT/ES i18n key parity and README links), regenerates the chart and diffs it byte-for-byte, and runs the demo and the example file.

## Privacy

Local-first: the server binds only to `127.0.0.1:18660`, uses only the standard library, has zero dependencies, no CDN and no telemetry. Nothing leaves your machine.

## Honest limits

Passenger figures are rounded recent-year public values; terminal counts and connection advice are simplified guidance, not airline policy. Always confirm minimum connection times with your airline and airport.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
