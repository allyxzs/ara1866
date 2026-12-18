# ARA 1866 — Airports Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1866 logo" width="420">

> Mega-hubs, terminales y tiempo de conexión — mapeados antes de volar.

## Qué hace

Un atlas local de aeropuertos del mundo: pasajeros por año, número de terminales, mezcla de regiones y tiempo mínimo de conexión recomendado por aeropuerto, con filtro por tamaño y región.

**Pasajeros (millones/año)** · **Terminales** · Conexión mínima sugerida en el mayor hub (min): **65**

## Datos de la demo (determinista, sin conexión)

| Airports Atlas | Ciudad / país | Pasajeros (millones/año) | Terminales | Año |
|---|---|---:|---:|---:|
| Atlanta (ATL) | Atlanta, United States | 104.7 | 2 | 1925 |
| Dubai (DXB) | Dubai, UAE | 87 | 3 | 1960 |
| Dallas/Fort Worth (DFW) | Texas, United States | 81.8 | 5 | 1974 |
| London Heathrow (LHR) | London, United Kingdom | 79.2 | 4 | 1946 |
| Tokyo Haneda (HND) | Tokyo, Japan | 78.7 | 3 | 1931 |

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
make serve        # or: ./bin/ara1866 serve
./bin/ara1866 demo
./bin/ara1866 plan exemplo/dados.json
```

Luego abre http://127.0.0.1:18660 — inglés por defecto, con selector PT/ES guardado en el navegador.

## API

`GET /api/health`, `GET /api/demo`, `POST /api/plan` con `{"threshold": número, "kind": "all"}`. CLI: `demo`, `plan exemplo/dados.json`, `grafico`, `serve`, `--version`.

## Pruebas

```sh
make check
```

`make check` ejecuta las pruebas (incluida la paridad de claves i18n EN/PT/ES y enlaces de los README), regenera el gráfico y lo compara byte a byte, y ejecuta la demo y el ejemplo.

## Privacidad

Local primero: el servidor escucha solo en `127.0.0.1:18660`, usa solo la biblioteca estándar, cero dependencias, sin CDN y sin telemetría. Nada sale de tu máquina.

## Límites honestos

Los pasajeros son cifras públicas recientes redondeadas; terminales y consejos de conexión son orientación simplificada, no política de aerolínea. Confirma siempre el tiempo mínimo de conexión con tu aerolínea y aeropuerto.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
