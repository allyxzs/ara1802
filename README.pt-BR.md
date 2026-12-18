<p align="center"><img src="assets/demo.gif" alt="ARA 1802 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1802 logo" width="120"></p>

# ARA 1802 — Planejador de Linhas de Metrô

**Caminho de metrô mais rápido entre linhas com tempo de baldeação honesto — diagrama de linhas só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1802/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1802 planeja viagens de metrô sobre linhas que você define: roda uma busca de menor tempo sobre estados (estação, linha), cobrando penalidade de baldeação ao trocar de linha, e devolve os trechos, estações visitadas, minutos de viagem vs baldeação e o tempo total.

- Diagrama de linhas de metrô com anéis de integração
- Busca de menor tempo com penalidade por baldeação
- Detalhe trecho a trecho: viagem, baldeação e nº de estações
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1802](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1802 demo
./bin/ara1802 route exemplo/metro.json
./bin/ara1802 grafico assets/grafico.svg
./bin/ara1802 serve   # http://127.0.0.1:18020
make check
```

## Demo determinística

```text
ARA 1802 — Metro Line Planner (demo, 2026-12-18)
Porto -> Campus · Porto → Central → Estádio → Hospital → Campus
Blue     Porto -> Hospital · 3 stops · 10.0 min
Green    Hospital -> Campus · 1 stops · 2.0 min
total 16.0 min (ride 12.0 + transfer 4.0) · 1 transfers · 5 stations
```

## Entrada de exemplo

[`exemplo/metro.json`](exemplo/metro.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1802","porta":18020}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/route` | análise principal (corpo JSON) |

## Testes

```bash
make check
```

## Privacidade

Local-first: o servidor escuta só em `127.0.0.1:18020`, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Limites honestos: planejador local sobre linhas e tempos de trecho que você fornece. Não tem status do serviço ao vivo, lotação nem tabela oficial e não substitui a informação da operadora do metrô.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
