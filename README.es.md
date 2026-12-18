<p align="center"><img src="assets/demo.gif" alt="ARA 1802 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1802 logo" width="120"></p>

# ARA 1802 — Planificador de Líneas de Metro

**Ruta de metro más rápida entre líneas con tiempo de transbordo honesto — diagrama de líneas solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1802/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1802 planifica viajes de metro sobre líneas que tú defines: ejecuta una búsqueda de menor tiempo sobre estados (estación, línea), cobrando penalización de transbordo al cambiar de línea, y devuelve los tramos, estaciones visitadas, minutos de viaje vs transbordo y el tiempo total.

- Diagrama de líneas de metro con anillos de transbordo
- Búsqueda de menor tiempo con penalización por transbordo
- Detalle tramo a tramo: viaje, transbordo y nº de estaciones
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1802](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1802 demo
./bin/ara1802 route exemplo/metro.json
./bin/ara1802 grafico assets/grafico.svg
./bin/ara1802 serve   # http://127.0.0.1:18020
make check
```

## Demo determinista

```text
ARA 1802 — Metro Line Planner (demo, 2026-12-18)
Porto -> Campus · Porto → Central → Estádio → Hospital → Campus
Blue     Porto -> Hospital · 3 stops · 10.0 min
Green    Hospital -> Campus · 1 stops · 2.0 min
total 16.0 min (ride 12.0 + transfer 4.0) · 1 transfers · 5 stations
```

## Entrada de ejemplo

[`exemplo/metro.json`](exemplo/metro.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1802","porta":18020}` — verificación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/route` | análisis principal (cuerpo JSON) |

## Pruebas

```bash
make check
```

## Privacidad

Local-first: el servidor escucha solo en `127.0.0.1:18020`, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de tu máquina.

## Límites honestos

Límites honestos: planificador local sobre líneas y tiempos de tramo que tú aportas. No tiene estado del servicio en vivo, ocupación ni horarios oficiales y no sustituye la información del operador del metro.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
