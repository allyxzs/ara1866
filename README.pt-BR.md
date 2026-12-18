# ARA 1866 — Airports Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1866 logo" width="420">

> Mega-hubs, terminais e tempo de conexão — mapeados antes de voar.

## O que faz

Um atlas local de aeroportos do mundo: passageiros por ano, número de terminais, mistura de regiões e tempo mínimo de conexão recomendado por aeroporto, com filtro por tamanho e região.

**Passageiros (milhões/ano)** · **Terminais** · Conexão mínima sugerida no maior hub (min): **65**

## Dados da demo (determinística, offline)

| Airports Atlas | Cidade / país | Passageiros (milhões/ano) | Terminais | Ano |
|---|---|---:|---:|---:|
| Atlanta (ATL) | Atlanta, United States | 104.7 | 2 | 1925 |
| Dubai (DXB) | Dubai, UAE | 87 | 3 | 1960 |
| Dallas/Fort Worth (DFW) | Texas, United States | 81.8 | 5 | 1974 |
| London Heathrow (LHR) | London, United Kingdom | 79.2 | 4 | 1946 |
| Tokyo Haneda (HND) | Tokyo, Japan | 78.7 | 3 | 1931 |

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Como rodar

```sh
make serve        # or: ./bin/ara1866 serve
./bin/ara1866 demo
./bin/ara1866 plan exemplo/dados.json
```

Depois abra http://127.0.0.1:18660 — inglês por padrão, com seletor PT/ES salvo no navegador.

## API

`GET /api/health`, `GET /api/demo`, `POST /api/plan` com `{"threshold": número, "kind": "all"}`. CLI: `demo`, `plan exemplo/dados.json`, `grafico`, `serve`, `--version`.

## Testes

```sh
make check
```

`make check` roda os testes (incluindo paridade de chaves i18n EN/PT/ES e links dos READMEs), regenera o gráfico e compara byte a byte, e executa a demo e o exemplo.

## Privacidade

Local primeiro: o servidor escuta só em `127.0.0.1:18660`, usa só a biblioteca padrão, zero dependências, sem CDN e sem telemetria. Nada sai da sua máquina.

## Limites honestos

Os passageiros são valores públicos recentes arredondados; terminais e conselhos de conexão são orientação simplificada, não política de companhia aérea. Confirme sempre o tempo mínimo de conexão com sua companhia e aeroporto.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
