# Proyecto final — HOMELAND Branch Network

## Escenario simulado

Una oficina dispone de una LAN de usuarios y una segunda LAN de servicios. Un router conecta ambos segmentos; un servidor ofrece DNS y HTTP para una página interna de pruebas.

## Inventario

- 1 router con dos interfaces Ethernet
- 2 switches Ethernet
- 3 PCs
- 1 servidor
- enlaces de cobre apropiados para cada conexión

## Plan técnico

Consulta [address-plan.csv](../configs/address-plan.csv). Usa LAN-A 192.168.10.0/24 y LAN-B 192.168.20.0/24; la dirección del router es .1 en cada segmento. Las IPs están destinadas exclusivamente al laboratorio simulado.

## Criterios de aceptación

| Prueba | Resultado esperado | Resultado personal |
|---|---|---|
| PC-A → PC-B | Ping exitoso dentro de LAN-A | Pendiente |
| PC-A → R1 LAN-A | Ping al gateway | Pendiente |
| PC-C → R1 LAN-B | Ping al gateway | Pendiente |
| PC-A → PC-C | Ping entre LANs | Pendiente |
| PC-A → SRV-1 | Ping al servidor | Pendiente |
| HTTP por IP | Página accesible | Pendiente |
| HTTP por nombre | DNS + página accesible | Pendiente |
| Recuperar una avería | Pruebas exitosas tras corrección | Pendiente |

## Entrega

Guarda `homeland-branch-network.pkt`, un diagrama de tu topología real, tu tabla de pruebas y conclusiones. Explica por qué un switch no sustituye al router al comunicar dos subredes diferentes.

El proyecto no constituye una arquitectura de producción, no expone servicios a internet y no incorpora autenticación, firewall ni segmentación por VLAN.
