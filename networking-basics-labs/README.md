<div align="center">

# 🌐 NETWORKING BASICS

### HANDS-ON LABS · HOMELAND PROJECT

**From packets to connected infrastructure**

Portafolio práctico de redes, direccionamiento IPv4 y simulación.

![Cisco](https://img.shields.io/badge/CISCO_NETACAD-049FD9?style=for-the-badge&logo=cisco&logoColor=white) ![Networking](https://img.shields.io/badge/NETWORKING-0F766E?style=for-the-badge) ![Packet Tracer](https://img.shields.io/badge/PACKET_TRACER-1D4ED8?style=for-the-badge) ![HOMELAND](https://img.shields.io/badge/HOMELAND-0E7490?style=for-the-badge)

[Laboratorios](#laboratorios) · [Proyecto final](#proyecto-final) · [Comenzar](#comenzar) · [Evidencias](#evidencias)

</div>

---

## Formación y práctica

| 🎓 Formación | 🧪 Laboratorios | 🛠️ Proyecto |
| :--- | :--- | :--- |
| **Networking Basics** | **6 ejercicios originales** | **HOMELAND Branch Network** |
| Cisco Networking Academy | IPv4, Ethernet, ICMP, DNS y HTTP | Dos LAN conectadas |
| Completado: **18 oct 2026** | Evidencias personales pendientes | Simulación reproducible |

## Laboratorios

| Lab | Competencia | Práctica | Acceso |
| :--: | :--- | :--- | :---: |
| 01 | 🔌 Conectividad física | Switch y equipos finales | [Abrir lab](labs/01-lan.md) |
| 02 | 🔢 Direccionamiento IPv4 | IP, máscara y red | [Abrir lab](labs/02-ipv4.md) |
| 03 | 🔀 Interconexión de LAN | Router y puertas de enlace | [Abrir lab](labs/03-routing.md) |
| 04 | 📦 Tráfico de red | ARP e ICMP en simulación | [Abrir lab](labs/04-packets.md) |
| 05 | 🌐 Servicios de aplicación | DNS y HTTP | [Abrir lab](labs/05-services.md) |
| 06 | 🔍 Troubleshooting | Diagnóstico de fallos | [Abrir lab](labs/06-troubleshooting.md) |

## Proyecto final

### HOMELAND — Branch Network

Diseña una red virtual de oficina con dos segmentos IPv4 unidos por un router. El servidor de la segunda LAN proporciona un sitio HTTP y resolución DNS interna para fines didácticos.

```mermaid
flowchart LR
    P1[PC-A .11] --- S1[Switch A]
    P2[PC-B .12] --- S1
    S1 ---|192.168.10.0/24| R[Router]
    R ---|192.168.20.0/24| S2[Switch B]
    S2 --- P3[PC-C .11]
    S2 --- SRV[DNS and HTTP .10]
    classDef clients fill:#172554,stroke:#60A5FA,color:#FFFFFF
    classDef core fill:#0F766E,stroke:#5EEAD4,color:#FFFFFF
    class P1,P2,P3,SRV clients
    class S1,R,S2 core
```

**[Guía del proyecto](project/README.md)** · **[Tabla de direcciones](configs/address-plan.csv)** · **[Configuración de router de ejemplo](configs/router-ios.txt)**

## Comenzar

1. Abre Cisco Packet Tracer y crea un proyecto nuevo.
2. Sigue los laboratorios en orden: las primeras prácticas construyen la topología y las siguientes la prueban.
3. Guarda tus archivos `.pkt` después de cada laboratorio. No se incluyen simulaciones .pkt ni resultados inventados.
4. Opcionalmente, verifica la coherencia de la tabla de direccionamiento con Python 3:

```bash
python3 scripts/check_address_plan.py
```

Todos los experimentos están diseñados para una simulación aislada, no para modificar una red real. La prueba automatizada valida el plan IPv4; las pruebas de paquetes y servicios se deben efectuar en Packet Tracer.

## Evidencias

- [ ] Construir la topología y configurar las direcciones.
- [ ] Comprobar conectividad dentro de cada LAN y entre ambas.
- [ ] Observar ARP/ICMP y comprobar los servicios DNS/HTTP.
- [ ] Diagnosticar los errores simulados y guardar el proyecto final.

[📓 Plantilla de evidencias](evidence/README.md)

---

<div align="center">

**HOMELAND PROJECT** | Linux · Networking · Infrastructure

Creado por [Manuelito](https://github.com/manuelprogresos-lang) como portafolio personal de aprendizaje y práctica.

<sub>Proyecto independiente. No es material oficial de Cisco Networking Academy ni reproduce exámenes.</sub>

</div>
