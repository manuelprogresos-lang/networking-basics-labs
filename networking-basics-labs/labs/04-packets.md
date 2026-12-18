# Lab 04 — ARP e ICMP

**Objetivo:** observar qué ocurre al enviar paquetes dentro y fuera de una LAN.

En Packet Tracer abre Lab 03. Cambia al modo Simulation y selecciona los protocolos ARP e ICMP en los filtros si están disponibles.

1. Genera un ping de PC-A hacia PC-B.
2. Avanza evento por evento y busca la resolución ARP y el intercambio ICMP.
3. Genera un ping de PC-A hacia PC-C, en otra red.
4. Examina el destino IP y el destino MAC del primer salto. Si la caché ARP ya contiene entradas, puede que no aparezca una nueva solicitud; usa un destino aún no consultado o reinicia una copia del escenario.

| Observación | Mis resultados |
|---|---|
| IP de destino del ping local | |
| MAC de destino del primer salto local | |
| IP de destino del ping remoto | |
| MAC de destino del primer salto remoto | |

**Verifica:** para un destino de otra red, el host utiliza la puerta de enlace como siguiente salto de capa 2, aunque el destino IP sigue correspondiendo al equipo remoto.

Guarda `04-packets.pkt` y captura el flujo que observaste.
