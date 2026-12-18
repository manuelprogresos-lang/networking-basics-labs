<div align="center">

<img src="assets/homeland-networking-banner.png" width="100%" alt="HOMELAND Networking Basics — Branch Network"/>

# Networking Basics — Hands-on Labs

**Portafolio de redes e infraestructura digital · HOMELAND PROJECT**

[![Cisco Networking Academy](https://img.shields.io/badge/Formación-Cisco%20Networking%20Academy-049FD9?style=for-the-badge)](https://www.netacad.com/)
![Packet Tracer](https://img.shields.io/badge/Simulación-Packet%20Tracer-167C80?style=for-the-badge)
![Python](https://img.shields.io/badge/Validación-Python%203-3776AB?style=for-the-badge&logo=python&logoColor=white)

![Curso completado](https://img.shields.io/badge/Curso-completado-238636?style=flat-square)
![Laboratorios](https://img.shields.io/badge/Labs-6-0EA5E9?style=flat-square)
![Evidencias](https://img.shields.io/badge/Evidencias-pendientes-D69E2E?style=flat-square)

[🎓 Formación](#formación) · [🧪 Laboratorios](#laboratorios) · [🗺️ Arquitectura](#arquitectura) · [🚀 Comenzar](#comenzar) · [📋 Evidencias](#evidencias)

</div>

## Formación

| 🎓 Networking Basics | 🔧 Entorno práctico | 🏗️ Objetivo HOMELAND |
| :--- | :--- | :--- |
| Cisco Networking Academy | Cisco Packet Tracer | Infraestructura de red |
| Curso completado: 18 oct 2026 | 6 laboratorios de refuerzo originales | Diseñar, configurar y diagnosticar redes |

Este repositorio documenta mi camino desde los fundamentos de conectividad hasta el diseño de una red de oficina simulada. Es parte de HOMELAND, mi proyecto de aprendizaje de Linux, servidores, redes e infraestructura digital.

> [!NOTE]
> El curso de referencia está completado. Los laboratorios incluidos son prácticas originales de refuerzo y sus evidencias personales están pendientes. El plan de direcciones cuenta con un script de validación; no se incluyen archivos de simulación completados ni resultados inventados.

## Laboratorios

| Lab | Módulo | Qué vas a practicar | Guía |
| :--: | :--- | :--- | :---: |
| 01 | 🔌 **LAN & Ethernet** | Switch, cableado y conectividad local | [LAB 01](labs/01-lan.md) |
| 02 | 🔢 **IPv4 Addressing** | IP, máscara y red | [LAB 02](labs/02-ipv4.md) |
| 03 | 🔀 **Routing** | Dos subredes, gateways y router | [LAB 03](labs/03-routing.md) |
| 04 | 📦 **Packet Analysis** | ARP, ICMP y modo simulación | [LAB 04](labs/04-packets.md) |
| 05 | 🌐 **Network Services** | DNS, HTTP y servidor de pruebas | [LAB 05](labs/05-services.md) |
| 06 | 🛠️ **Troubleshooting** | Diagnosticar, corregir y verificar fallos | [LAB 06](labs/06-troubleshooting.md) |

## Arquitectura

<div align="center">

### HOMELAND — BRANCH NETWORK

**2 redes locales · 1 router · 2 switches · 3 PCs · 1 servidor**

</div>

```mermaid
flowchart TB
    R["R1 · Router<br/>Gateway de ambas LAN"]

    subgraph A["LAN-A · 192.168.10.0/24"]
        direction TB
        SWA["SW-A · Switch"]
        PA["PC-A · .11"]
        PB["PC-B · .12"]
        SWA --- PA
        SWA --- PB
    end

    subgraph B["LAN-B · 192.168.20.0/24"]
        direction TB
        SWB["SW-B · Switch"]
        PC["PC-C · .11"]
        SRV["SRV-1 · .10<br/>DNS + HTTP"]
        SWB --- PC
        SWB --- SRV
    end

    R ---|"G0/0 · 192.168.10.1"| SWA
    R ---|"G0/1 · 192.168.20.1"| SWB

    classDef core fill:#133C51,stroke:#35D5C5,color:#F0FAFF,stroke-width:2px
    classDef switch fill:#17395F,stroke:#67B8FB,color:#FFFFFF
    classDef pc fill:#20364C,stroke:#8FCEF8,color:#FFFFFF
    classDef server fill:#164E45,stroke:#59E2C4,color:#FFFFFF
    class R core
    class SWA,SWB switch
    class PA,PB,PC pc
    class SRV server
```

### Plan de direccionamiento

| Dispositivo | LAN | Dirección IPv4 | Puerta de enlace |
| :--- | :---: | :--- | :--- |
| R1 G0/0 | A | `192.168.10.1/24` | — |
| PC-A | A | `192.168.10.11/24` | `192.168.10.1` |
| PC-B | A | `192.168.10.12/24` | `192.168.10.1` |
| R1 G0/1 | B | `192.168.20.1/24` | — |
| PC-C | B | `192.168.20.11/24` | `192.168.20.1` |
| SRV-1 | B | `192.168.20.10/24` | `192.168.20.1` |

**DNS del laboratorio:** `192.168.20.10` · **Máscara:** `255.255.255.0`

| 📐 Proyecto final | 📄 Plan técnico | ⚙️ Router |
| :---: | :---: | :---: |
| [Guía del proyecto](project/README.md) | [Tabla CSV](configs/address-plan.csv) | [Configuración IOS](configs/router-ios.txt) |

## Comenzar

1. Abre Cisco Packet Tracer y crea una simulación nueva.
2. Sigue los seis laboratorios en orden y aplica las configuraciones de ejemplo.
3. Guarda tus archivos `.pkt` y las capturas reales de tus pruebas en el directorio de evidencias.
4. Verifica opcionalmente el direccionamiento usando Python 3 desde la raíz del repositorio:

```bash
python3 scripts/check_address_plan.py
```

La validación comprueba que las direcciones son únicas, que las subredes no se solapan y que las puertas de enlace y DNS son válidos. La conectividad y los servicios deben comprobarse en la simulación.

## Evidencias

| Hito | Resultado a documentar | Estado |
| :--- | :--- | :--- |
| Topología | Captura de la red y cableado | ⏳ Pendiente |
| IPv4 | Configuración de los dispositivos | ⏳ Pendiente |
| Routing | Ping entre LAN-A y LAN-B | ⏳ Pendiente |
| Paquetes | Observación de ARP e ICMP | ⏳ Pendiente |
| DNS / HTTP | Resolución interna y página accesible | ⏳ Pendiente |
| Diagnóstico | Avería, causa, corrección y nueva prueba | ⏳ Pendiente |

[📓 Abrir plantilla de evidencias](evidence/README.md)

<details>
<summary><strong>📁 Explorar estructura del repositorio</strong></summary>

```text
networking-basics-labs/
├── assets/      # Identidad visual
├── configs/     # Plan IPv4 y ejemplo IOS
├── evidence/    # Registro de resultados personales
├── labs/        # Seis prácticas guiadas
├── project/     # HOMELAND Branch Network
├── scripts/     # Validación del plan
└── README.md
```

</details>

> [!IMPORTANT]
> Todos los ejercicios están destinados a una simulación aislada. Esta topología no es una infraestructura de producción ni expone servicios en internet.

---

<div align="center">

### HOMELAND PROJECT

**Linux · Networking · Servers · Infrastructure**

Creado por [Manuelito](https://github.com/manuelprogresos-lang) como portafolio personal de aprendizaje.

<sub>Proyecto independiente. No es material oficial de Cisco Networking Academy ni reproduce sus exámenes.</sub>

</div>
