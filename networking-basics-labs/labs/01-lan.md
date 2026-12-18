# Lab 01 — Una LAN física simulada

**Objetivo:** reconocer los dispositivos finales, medios y equipos de interconexión.

## Montaje

En un archivo nuevo de Packet Tracer coloca un switch Ethernet y dos PCs. Nómbralos S1, PC-A y PC-B. Conecta cada PC a un puerto distinto del switch usando un enlace de cobre apropiado.

```mermaid
flowchart LR
    A[PC-A] --- S[Switch S1]
    B[PC-B] --- S
```

## Verifica

Espera a que los puertos del switch estén operativos. Identifica la interfaz Ethernet de cada PC y el puerto del switch. Todavía no necesitas un router ni acceso a internet. Guarda el archivo como `01-lan.pkt`.

**Reto:** desconecta un cable dentro del simulador, observa los indicadores de enlace y vuelve a conectarlo.

**Evidencia personal:** captura tu topología y explica la función del switch y cada host.
