# Lab 05 — DNS y HTTP

**Objetivo:** diferenciar la conectividad de red y los servicios de aplicación.

1. Abre Lab 03 o Lab 04 y comprueba que SRV-1 tiene 192.168.20.10/24 y gateway 192.168.20.1.
2. En los servicios del servidor simulado, habilita DNS y HTTP.
3. Crea un registro DNS de tipo A: `portal.homeland.test` → `192.168.20.10`. Usa un dominio reservado para pruebas y no intentes resolverlo en internet.
4. Configura la IP DNS 192.168.20.10 en PC-A, PC-B y PC-C.
5. Desde PC-A abre el navegador simulado y visita `http://192.168.20.10` y `http://portal.homeland.test`.

**Verifica:** el acceso mediante IP confirma conectividad y servicio HTTP; el acceso por nombre añade la resolución DNS. Si el nombre no funciona pero la IP sí, revisa el DNS.

**Reto:** modifica el contenido de la página de prueba del servidor, si tu versión del simulador lo permite, con un título original: «HOMELAND Lab Portal».

Guarda `05-services.pkt` y documenta resultados de ambas URL.
