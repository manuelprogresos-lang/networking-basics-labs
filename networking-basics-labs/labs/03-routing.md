# Lab 03 — Dos LAN mediante un router

**Objetivo:** comprender la función de la puerta de enlace en la comunicación entre redes.

1. Abre Lab 02 y agrega un router con dos interfaces Ethernet enrutadas, un switch S2, PC-C y un servidor.
2. Conecta S1 y S2 a interfaces Ethernet distintas del router; conecta PC-C y el servidor a S2.
3. Configura todas las direcciones según [el plan IPv4](../configs/address-plan.csv). Añade la puerta de enlace correcta a cada PC y servidor.
4. En el router usa [el ejemplo IOS](../configs/router-ios.txt). Los nombres de interfaces pueden variar: comprueba los tuyos con `show ip interface brief` antes de aplicar el ejemplo.

```text
PC-A/PC-B -- S1 -- R1 -- S2 -- PC-C/SRV-1
LAN-A 192.168.10.0/24 | LAN-B 192.168.20.0/24
```

## Pruebas

- PC-A → 192.168.10.1 (gateway local).
- PC-C → 192.168.20.1 (gateway local).
- PC-A → 192.168.20.11 (otra LAN).
- PC-B → 192.168.20.10 (servidor).

En el router, interpreta `show ip interface brief` y `show ip route`. No necesitas rutas estáticas para las dos redes directamente conectadas cuando sus interfaces están activas.

**Evidencia:** adjunta la topología, un resumen de la tabla de rutas y tus resultados de ping. Guarda `03-routing.pkt`.
