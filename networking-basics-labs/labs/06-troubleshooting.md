# Lab 06 — Troubleshooting por capas

**Objetivo:** diagnosticar errores de red aislando la causa.

Trabaja en una copia separada del proyecto funcional; no cambies tu red real.

| Falla simulada | Prueba sugerida | Restauración |
|---|---|---|
| Cable PC-A desconectado | Estado del enlace | Reconectar |
| Gateway de PC-A mal configurado | Ping local, ping a gateway y ping remoto | 192.168.10.1 |
| DNS de PC-A incorrecto | Acceso HTTP por IP y por nombre | 192.168.20.10 |

Introduce una falla cada vez. Para cada caso:

1. Registra el síntoma.
2. Identifica qué elementos todavía funcionan.
3. Formula una hipótesis.
4. Corrige únicamente el cambio introducido.
5. Repite las pruebas y confirma la recuperación.

**Evidencias:** crea una tabla con fallas, pruebas, observaciones, causa y solución. Guarda `06-troubleshooting.pkt` con todas las configuraciones correctas.
