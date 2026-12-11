# Buddy: Manual completo de instalación y chat gratis

**Guía profesional para usar Buddy en Android: instalación, configuración, chat gratis con modelos locales y en la nube, conexión con la computadora y solución de problemas.**

| | |
|---|---|
| **Versión del manual** | 1.0 |
| **Fecha** | 11 de diciembre de 2026 |
| **Versión de Buddy cubierta** | 2.7.1 (F-Droid, 10 de diciembre de 2026) |
| **Idioma** | Español (México) |
| **Autoría** | Preparado por Valente Isidro con ayuda de Muse, para la comunidad |
| **Licencia del manual** | Libre para compartir y adaptar; menciona la fuente |
| **Licencia de Buddy** | Apache License 2.0 (código abierto) |

> **Nota sobre la versión.** La página de Buddy en F-Droid muestra la versión **2.7.1** (actualizada el 10 de diciembre de 2026). El archivo README del proyecto todavía muestra la línea de estado "2.6, early". Este manual toma 2.7.1 como versión de referencia y señala las diferencias cuando existen. Si tu teléfono muestra otra versión, los menús pueden variar ligeramente.

> **A quién va dirigido.** A cualquier persona que quiera usar agentes de inteligencia artificial en su teléfono Android sin pagar, con modelos gratis o con un modelo corriendo en su propia computadora. No necesitas saber programar. Los pasos están numerados, con una sola acción por paso.

---

## Contenido

1. [Qué es Buddy](#1-qué-es-buddy)
2. [Requisitos](#2-requisitos)
3. [Instalación](#3-instalación)
4. [Primera configuración](#4-primera-configuración)
5. [Chat gratis: todas las rutas](#5-chat-gratis-todas-las-rutas)
6. [Cómo usar los agentes y la burbuja flotante](#6-cómo-usar-los-agentes-y-la-burbuja-flotante)
7. [Conectar Buddy con una computadora](#7-conectar-buddy-con-una-computadora)
8. [Solución de problemas](#8-solución-de-problemas)
9. [Seguridad y privacidad](#9-seguridad-y-privacidad)
10. [Preguntas frecuentes](#10-preguntas-frecuentes)
11. [Fuentes e historial de versiones](#11-fuentes-e-historial-de-versiones)

**Convenciones de este manual**

- Las rutas de menú se escriben así: **Ajustes → API keys → Add API key**.
- Los comandos de terminal van en bloques de código. Cópialos tal cual.
- Escribe `<IP-de-tu-PC>` en lugar de la dirección real de tu computadora (por ejemplo, `192.168.1.100`).
- **Nunca** escribas `localhost` en Buddy para conectarte a tu computadora: `localhost` en el teléfono significa el propio teléfono, no la PC.
- Las llaves de API se muestran como `<TU-LLAVE>`. Nunca compartas una llave real ni la publiques en internet.

---

## 1. Qué es Buddy

Buddy es una aplicación gratuita y de código abierto para Android que pone agentes de inteligencia artificial en una **burbuja flotante de chat** sobre tus aplicaciones. Tú escribes o dices lo que quieres, y el agente lee la pantalla, toca botones y escribe por ti. Antes de que se envíe, se publique, se compre o se borre algo, Buddy te pide permiso con una tarjeta de aprobación.

Los agentes corren **dentro de la aplicación**, en un pequeño Linux (Alpine, con proot) instalado por Buddy en el teléfono. No necesitan una PC, ni root, ni adb para funcionar. Buddy usa el servicio de accesibilidad de Android — el mismo tipo de permiso que usan los lectores de pantalla — y entrega las herramientas del teléfono al agente a través de un servidor MCP local en `127.0.0.1`.

**Agentes que Buddy puede ejecutar:**

| Agente | Qué necesitas |
|---|---|
| Claude Code | Tu plan de Claude |
| Codex | Tu plan de ChatGPT |
| OpenCode | Nada: sus modelos gratis no piden cuenta |
| Antigravity CLI | Tu cuenta de Google (tiene plan gratis) |
| Grok Build | Tu cuenta de Google o de X |
| GitHub Copilot CLI | Tu plan de GitHub Copilot (Copilot Free también funciona) |
| Pi | El plan o la llave que le conectes |

Buddy es un proyecto independiente. No está hecho por Anthropic, OpenAI, Google, xAI ni GitHub, ni está afiliado a ellos. Buddy no tiene servidores propios ni niveles de pago: la aplicación es gratis y el agente usa los límites de tu plan, o nada en absoluto con los modelos gratis de OpenCode o el plan gratis de Antigravity.

**Qué puede hacer Buddy:**

- Usar tus aplicaciones: mensajes, compras, casa inteligente, ajustes, cualquier cosa en pantalla.
- Pedir permiso antes de actuar: Aprobar, Rechazar o Cambiar antes de enviar, publicar, comprar o borrar.
- Mostrarte cómo: "muéstrame cómo activar el modo oscuro" y señala cada paso esperando tu toque.
- Actuar sobre notificaciones: por ejemplo, responder a un cliente en WhatsApp con tus horarios, con tu permiso.
- Voz: hablarle y que te lea las respuestas.
- Modo en segundo plano: el agente trabaja en tus aplicaciones en una pantalla propia que no ves, mientras tú sigues usando el teléfono.
- Equipos (Teams): varios agentes en un mismo chat, cada uno con su agente y su modelo.
- Navegador en segundo plano: páginas web dentro de Buddy sin tomar tu pantalla, incluso con el teléfono bloqueado.
- Rutinas: guardar los pasos de una tarea que el agente ya hizo y repetirla en segundos.
- Computadora: ver tus chats, tarjetas, archivos y las pantallas del teléfono en un navegador de la computadora, por Tailscale.
- Archivos: explorar el Linux de Buddy, subir archivos y sacar lo que los agentes crearon.
- Crear aplicaciones: con las herramientas de Linux activadas, "hazme una app de calculadora" construye un APK real en el teléfono.

[DIAGRAM: arquitectura general del sistema — Un diagrama de bloques que muestra, de izquierda a derecha: (1) el teléfono Android con la burbuja flotante de Buddy en la parte superior de la pantalla; (2) dentro del teléfono, un recuadro "Linux Alpine (proot)" con los agentes Claude Code, Codex, OpenCode, Antigravity, Grok, Copilot y Pi; (3) debajo, el "servicio de accesibilidad" conectado a un "servidor MCP local en 127.0.0.1" con las herramientas del teléfono (leer pantalla, tocar, escribir, abrir apps); (4) a la derecha, tres destinos externos con flechas: la nube de cada proveedor (Anthropic, OpenAI, Google, xAI, OpenCode, OpenRouter), la computadora del usuario con Ollama o LM Studio (puerto 11434 o 1234) y la computadora con Tailscale para ver los chats. Cada flecha debe llevar una etiqueta: "tu plan o llave", "modelo local, nada va a la nube" y "Tailscale, sin cuenta ni servidor".]

---

## 2. Requisitos

### 2.1 Teléfono

| Requisito | Detalle |
|---|---|
| Sistema | Android 11 o superior, 64 bits |
| Cuenta | Depende del agente: Claude, ChatGPT o Google para los agentes de pago; ninguna cuenta para los modelos gratis de OpenCode |
| Batería | En algunas marcas, pon el uso de batería de Buddy en **Sin restricciones** para que Android no lo cierre en segundo plano |
| Permiso clave | Servicio de accesibilidad de Buddy (se activa en la guía de configuración) |
| Permiso opcional | Mostrar sobre otras aplicaciones (para la burbuja flotante) |

### 2.2 Modelo dentro del teléfono (opcional)

Buddy puede descargar un modelo en el propio teléfono: Gemma 4 o Qwen3.5, de **1.2 a 5.2 GB**. Corre con llama.cpp, sin internet, en modo ligero (pocas herramientas). En las pruebas del proyecto, un teléfono potente (OnePlus 12) lee unos 2,000 tokens por segundo y escribe unos 24 por segundo: sirve para peticiones simples, como el nivel de batería o un temporizador, no para tareas largas.

**Advertencia de hardware.** Un modelo local necesita memoria RAM libre para cargarse. En un teléfono de gama baja (por ejemplo, 3.5 GB de RAM total con la mayor parte ocupada), el modelo local va lento o no cabe. En ese caso, usa un modelo gratis en la nube (capítulo 5.1, 5.2 o 5.5) o un modelo en tu computadora (capítulo 5.3 o 5.4).

### 2.3 Computadora (opcional, solo para modelos locales)

| Requisito | Detalle |
|---|---|
| Sistema | Windows 10/11, macOS o Linux |
| Programas | Ollama (ollama.com) o LM Studio (lmstudio.ai), o el servidor de llama.cpp |
| Red | El teléfono y la computadora en el mismo Wi-Fi, o conectados por Tailscale |
| Modelo recomendado | Qwen3 4B para una laptop normal; Qwen3 8B si la computadora tiene más memoria o una tarjeta gráfica |

---

## 3. Instalación

Buddy **no está en Google Play** para producción: Google Play rechazó la aplicación porque su política no permite aplicaciones que usan accesibilidad para realizar tareas. Existen dos vías oficiales de instalación. Ambas instalan la misma aplicación, con la misma firma, así que puedes cambiar de una a otra sin reinstalar.

[DIAGRAM: flujo de métodos de instalación — Un diagrama de flujo vertical con tres ramas desde un nodo inicial "Quiero instalar Buddy": rama A "F-Droid (recomendado)": instalar cliente F-Droid → buscar Buddy → Instalar → actualizaciones automáticas; rama B "APK directo (GitHub)": abrir Releases → descargar buddy.apk → permitir instalar apps desconocidas → abrir el APK → se actualiza solo; rama C "Google Play": un recuadro marcado con una X roja y el texto "No disponible para producción (rechazado por política de accesibilidad); existe un enlace de pruebas cerradas, no recomendado". Al final, las ramas A y B convergen en "Buddy instalado → guía de configuración".]

### 3.1 Método A — F-Droid (recomendado)

F-Droid es una tienda de aplicaciones de código abierto. Cada versión llega a F-Droid unos días después que a GitHub, y F-Droid la actualiza por ti.

1. Abre el navegador del teléfono y entra a **f-droid.org**.
2. Descarga e instala la aplicación cliente de F-Droid.
3. Abre F-Droid.
4. Busca **Buddy**.
5. Abre la ficha "Buddy" (paquete `app.buddy.assistant`).
6. Toca **Instalar**.
7. Cuando termine, toca **Abrir**.

### 3.2 Método B — APK directo desde GitHub

El APK se actualiza solo. Instala la versión nueva sobre la vieja: los chats, los ajustes y los inicios de sesión se conservan.

1. Abre el navegador del teléfono y entra a **github.com/ghorbelhamdi/buddy-android**.
2. Toca **Releases** (versiones) en la parte derecha de la página.
3. Abre la versión más reciente.
4. Descarga el archivo **buddy.apk**.
5. Cuando el navegador pregunte, permite **instalar aplicaciones desconocidas** desde ese navegador.
6. Abre el archivo descargado y toca **Instalar**.
7. Cuando termine, toca **Abrir**.

**Si la instalación se bloquea o aparece "Ajuste restringido".** Android bloquea algunos permisos en aplicaciones instaladas fuera de las tiendas. Buddy documenta este caso en su guía "Setup in detail" (en el repositorio, carpeta `docs`). No desactives protecciones del sistema sin leer esa guía.

### 3.3 Método C — Google Play (no disponible)

Google Play rechazó Buddy para producción. Existe un enlace de pruebas cerradas, pero no es la vía recomendada ni está verificada en este manual. Usa F-Droid o el APK de GitHub.

### 3.4 Actualizar Buddy

- **Desde el APK:** instala la versión nueva sobre la vieja. **No desinstales primero**, o perderás los chats y los ajustes.
- **Desde F-Droid:** F-Droid actualiza la aplicación por ti.
- **Desde la aplicación:** puedes pedirle a Buddy que se actualice solo ("actualízate").
- **Con Obtainium:** también puedes seguir las versiones de GitHub con Obtainium.

---

## 4. Primera configuración

Al abrir Buddy por primera vez, se abre una **guía de configuración** que te lleva paso a paso. La guía tiene 5 puntos de verificación (en la aplicación se muestra como 5/5 cuando está completa). Si la cierras, puedes volver a abrirla desde **Ajustes → la tarjeta de configuración → Open the step-by-step guide**.

### 4.1 Pasos de la guía

1. **Elige tu agente.** Toca el agente que quieres usar primero. Si no tienes ningún plan de pago, elige **OpenCode**: sus modelos gratis no piden cuenta.
2. **Activa el servicio de accesibilidad.** Toca el paso y Android te lleva a **Ajustes → Accesibilidad**. Busca **Buddy** en la lista de servicios y actívalo. Este permiso es el que permite a Buddy leer la pantalla y tocar por ti.
3. **Permite la burbuja flotante.** Si Android lo pide, permite que Buddy se muestre sobre otras aplicaciones. Sin este permiso no aparece la burbuja.
4. **Instala el agente y entra con tu cuenta.** Buddy instala el agente elegido dentro de su Linux. Si el agente es de pago (Claude Code, Codex, Antigravity, Grok, Copilot), entra con tu cuenta o tu plan cuando te lo pida. OpenCode gratis no pide nada.
5. **Prueba una primera tarea.** Escribe algo simple, por ejemplo: "¿qué nivel de batería tengo?". Si el agente responde, la configuración está completa.

### 4.2 Ajuste de batería (importante en Samsung y otras marcas)

En algunos teléfonos, Android cierra las aplicaciones en segundo plano para ahorrar batería. Si Buddy se detiene solo, haz esto:

1. Abre **Ajustes** del teléfono.
2. Ve a **Cuidado del dispositivo → Batería → Límites de uso en segundo plano** (el nombre exacto cambia según la marca).
3. Busca **Aplicaciones que nunca duermen**.
4. Toca **+**, elige **Buddy** y toca **Agregar**.

También puedes poner el uso de batería de Buddy en **Sin restricciones** desde **Ajustes → Aplicaciones → Buddy → Batería**.

### 4.3 Dónde están los ajustes principales

| Ajuste | Ruta en Buddy |
|---|---|
| Elegir agente y modelo | Abre un chat y toca el nombre del agente o del modelo |
| Agregar una llave de API | **Ajustes → API keys → Add API key** |
| Agregar un modelo local o un servidor | **Ajustes → Agents and models → Add a connection** |
| Ver los chats en la computadora | **Ajustes → Other devices** |
| Herramientas del teléfono en tus propias sesiones | **Ajustes → Phone tools in your own sessions** |
| Volver a abrir la guía de configuración | **Ajustes → tarjeta de configuración → Open the step-by-step guide** |

---

## 5. Chat gratis: todas las rutas

Buddy no cobra nada. El chat gratis se consigue de seis formas. Todas están verificadas. Empieza por la ruta 5.1: es la más rápida.

### 5.1 Ruta 1 — Modelos gratis de OpenCode (la más fácil, 2 minutos)

No necesita cuenta, ni instalar nada más, ni llave.

1. Abre Buddy en el teléfono.
2. Toca **+ Nuevo chat**.
3. En agente, elige **OpenCode**.
4. En modelo, elige uno que diga **gratis** o **free**.
5. Escribe tu mensaje y chatea.

**Límites.** Los modelos gratis tienen un límite de uso y se saturan cuando mucha gente los usa. Si un día te dice que llegaste al tope, espera un rato o cambia a otro modelo gratis.

**Si aparece "Model unavailable".** Significa que ese modelo gratis está saturado en ese momento. No es un error de tu teléfono. Toca el nombre del modelo, elige otro modelo gratis y escribe "Hola" para probar. Si fallan dos o tres, espera unos 15 minutos y vuelve a intentar.

### 5.2 Ruta 2 — Plan gratis de Antigravity (con tu cuenta de Google)

Antigravity es el agente de Google (Gemini) y tiene un plan gratis.

1. Abre Buddy en el teléfono.
2. Toca **+ Nuevo chat**.
3. En agente, elige **Antigravity**.
4. Entra con tu cuenta de Google cuando te lo pida.
5. Escribe tu mensaje y chatea.

### 5.3 Ruta 3 — Ollama en tu computadora (chat privado, nada va a la nube)

El modelo corre en tu computadora. Gratis y privado, pero la computadora tiene que estar prendida y con Ollama corriendo. Sirve en Windows, macOS y Linux.

#### A. En la computadora: instalar Ollama y descargar un modelo

**Windows:**

1. Entra a **ollama.com** y descarga Ollama para Windows. Instálalo.
2. Abre una terminal: pulsa la tecla Windows, escribe `cmd` y pulsa Enter.
3. Descarga un modelo chico. Escribe esto y pulsa Enter:
   ```
   ollama pull qwen3:4b
   ```
4. Espera a que termine la descarga.
5. Para que el teléfono pueda ver a Ollama, escribe estos dos comandos en la misma terminal, uno por uno:
   ```
   setx OLLAMA_HOST "0.0.0.0"
   setx OLLAMA_CONTEXT_LENGTH "49152"
   ```
   El primero permite conexiones desde otros aparatos. El segundo le da al modelo un contexto de 48,000 tokens, que es lo mínimo que recomienda la documentación oficial de Buddy para OpenCode (con menos, el modelo puede fallar antes de la primera respuesta).
6. Cierra Ollama por completo: haz clic derecho en su icono junto al reloj y toca **Quit**.
7. Vuelve a abrir Ollama desde el menú Inicio. Así toma los cambios.
8. Permite el puerto 11434 en el cortafuegos de Windows: abre **Windows Defender Firewall → Permitir una aplicación** o crea una regla de entrada para el puerto TCP 11434. Sin esto, el teléfono no podrá conectar aunque todo lo demás esté bien.
9. Busca la dirección de la computadora en el Wi-Fi. En la misma terminal escribe:
   ```
   ipconfig
   ```
10. Busca la línea **Dirección IPv4**. Anota ese número, algo como `192.168.1.100`.

**macOS:**

1. Entra a **ollama.com** y descarga Ollama para Mac. Instálalo.
2. Abre la Terminal.
3. Descarga el modelo:
   ```
   ollama pull qwen3:4b
   ```
4. Escribe estos dos comandos:
   ```
   launchctl setenv OLLAMA_HOST "0.0.0.0:11434"
   launchctl setenv OLLAMA_CONTEXT_LENGTH "49152"
   ```
5. Cierra Ollama por completo y vuelve a abrirlo.
6. Busca la dirección IP de la Mac en **Ajustes → Wi-Fi → Detalles**, o escribe en la Terminal:
   ```
   ipconfig getifaddr en0
   ```

**Linux:**

1. Instala Ollama desde **ollama.com** (o con el comando de instalación de la página oficial).
2. Descarga el modelo:
   ```
   ollama pull qwen3:4b
   ```
3. Escribe:
   ```
   sudo systemctl edit ollama.service
   ```
4. En el editor, agrega estas dos líneas bajo `[Service]`:
   ```
   Environment="OLLAMA_HOST=0.0.0.0:11434"
   Environment="OLLAMA_CONTEXT_LENGTH=49152"
   ```
5. Guarda, y luego escribe:
   ```
   sudo systemctl daemon-reload
   sudo systemctl restart ollama
   ```
6. Busca la dirección IP con:
   ```
   hostname -I
   ```

#### B. En Buddy (en el teléfono)

1. Abre Buddy.
2. Ve a **Ajustes → Agents and models → Add a connection**.
3. Elige **Servers** y luego **Ollama**. (También puedes usar la guía: elige **Local model** en la guía de configuración y Buddy prepara OpenCode con tu servidor.)
4. En dirección, escribe la de la computadora, con el puerto. Por ejemplo:
   ```
   http://192.168.1.100:11434
   ```
   Cambia `192.168.1.100` por tu número. **No escribas `localhost`.**
5. Deja la clave **vacía**.
6. Abre un chat nuevo con **OpenCode** y elige el modelo de Ollama.

**Qué esperar.** En las pruebas del proyecto (una PC con RTX 2060 Super de 8 GB), Qwen3 8B y Qwen3 4B hacen bien las peticiones simples de un paso, como el nivel de batería o el estado del teléfono. Las tareas largas con varios pasos en la pantalla son otra cosa: en una prueba con calculadora, el modelo de 4B tocó los botones equivocados y luego dijo que había funcionado. Para tareas reales, usa un modelo más grande que sea bueno llamando herramientas. La primera respuesta de un chat tarda más, porque el modelo primero lee unos 13,000 tokens de instrucciones y descripciones de herramientas.

**Seguridad.** Ollama no tiene contraseña. Solo expongas el puerto 11434 en una red en la que confíes (tu casa). Nunca lo abras a internet.

### 5.4 Ruta 4 — LM Studio en tu computadora (la local más fácil, todo con botones)

Igual que Ollama, pero sin comandos: casi todo se hace con botones. Sirve en Windows, macOS y Linux.

#### A. En la computadora

1. Entra a **lmstudio.ai** y descarga LM Studio. Instálalo.
2. Ábrelo y busca un modelo. Escribe `Qwen3 4B` en el buscador y descárgalo.
3. Carga el modelo: toca **Load** junto al modelo descargado.
4. Ve a la pestaña **Developer** (en versiones recientes se llama así; antes era **Server**) y toca **Start Server**. El puerto es `1234`.
5. **Para que el teléfono pueda conectar:** por defecto el servidor solo escucha en tu propia computadora. En los ajustes del servidor (**Server Settings**), activa la opción de servir en la red local. Antes de abrirlo a la red, activa los **API tokens** en esos mismos ajustes, para que no cualquiera pueda usar tu computadora.
6. Busca la dirección de la computadora igual que en la ruta 3: en Windows escribe `ipconfig` en la terminal y anota la **Dirección IPv4**; en macOS, en **Ajustes → Wi-Fi → Detalles**; en Linux, con `hostname -I`.

#### B. En Buddy (en el teléfono)

1. Abre Buddy.
2. Ve a **Ajustes → Agents and models → Add a connection**.
3. Elige **Servers** y luego **LM Studio**.
4. En dirección, escribe la de la computadora, con el puerto. Por ejemplo:
   ```
   http://192.168.1.100:1234
   ```
   Cambia `192.168.1.100` por tu número. **No escribas `localhost`.**
5. Deja la clave **vacía** (salvo que hayas activado los API tokens en LM Studio; en ese caso, escribe el token).
6. Abre un chat nuevo con **OpenCode** y elige el modelo de LM Studio.

### 5.5 Ruta 5 — OpenRouter (modelos gratis en la nube, con llave gratuita)

OpenRouter es un servicio que reúne modelos de muchos proveedores detrás de una sola llave. Sus modelos con `:free` no cuestan nada. Necesita internet.

**Límites oficiales de los modelos gratis (verificados en diciembre de 2026):**

| Créditos comprados en la cuenta | Peticiones por minuto | Peticiones por día |
|---|---|---|
| Menos de 10 créditos | 20 | 50 |
| 10 créditos o más | 20 | 1,000 |

Los modelos gratis cuestan $0. La lista de modelos gratis cambia cada pocas semanas: consulta la lista actual en `openrouter.ai/models?max_price=0` antes de elegir. La llave empieza con `sk-or-v1-` y se muestra **una sola vez** al crearla.

#### A. Crear la llave gratis

1. Abre el navegador y entra a **openrouter.ai**.
2. Crea una cuenta o entra con Google.
3. Abre la página de llaves: **openrouter.ai/keys**.
4. Toca **Create Key** (Crear llave).
5. Ponle un nombre que diga dónde la vas a usar, por ejemplo `Buddy`.
6. **Ponle un límite de gasto a la llave.** OpenRouter recomienda poner un límite en cada llave, para que una llave filtrada o un agente descontrolado no pueda gastar todo tu saldo. Puedes poner el límite en $0 si solo vas a usar modelos gratis.
7. Copia la llave **en ese momento**. No la podrás ver de nuevo. No la compartas con nadie ni la pegues en ningún chat público.

#### B. En Buddy (en el teléfono)

1. Abre Buddy.
2. Ve a **Ajustes → API keys → Add API key**.
3. Elige **OpenRouter**.
4. Pega tu llave.
5. Abre un chat nuevo con **OpenCode** y elige un modelo que diga **:free**.

Si la llave no funciona, revisa que la copiaste completa (empieza con `sk-or-v1-`) y que no tenga espacios al principio ni al final.

### 5.6 Ruta 6 — Modelo dentro del teléfono

Buddy también puede descargar un modelo en el propio teléfono y correrlo sin internet.

1. Abre Buddy.
2. Ve a **Ajustes → Agents and models → Add a connection → This phone**.
3. Descarga **Gemma 4** o **Qwen3.5** (de 1.2 a 5.2 GB, según el modelo).
4. Espera a que termine la descarga.
5. Abre un chat nuevo y elige el modelo del teléfono.

**Qué esperar.** Los chats con el modelo del teléfono usan el modo ligero: un mensaje corto y unas doce herramientas. Sirve para peticiones simples de un paso. Para tareas largas, mejor usa los modelos gratis de OpenCode (ruta 5.1) o el plan gratis de Antigravity (ruta 5.2). En teléfonos con poca RAM (por ejemplo, 3.5 GB en total), el modelo local va lento y solo sirve para cosas muy simples. Mejor no empieces por aquí.

### 5.7 ¿Cuál ruta elijo?

| Tu caso | Ruta recomendada |
|---|---|
| Quiero chatear hoy, sin instalar nada más | 5.1 OpenCode gratis |
| Tengo cuenta de Google y quiero el plan gratis de Gemini | 5.2 Antigravity |
| Quiero privacidad total y tengo una computadora | 5.4 LM Studio (botones) o 5.3 Ollama (comandos) |
| Quiero muchos modelos gratis con una sola llave | 5.5 OpenRouter |
| Quiero chatear sin internet | 5.6 Modelo en el teléfono (solo si el teléfono tiene RAM de sobra) |
| Tengo plan de GitHub Copilot | Copilot CLI en Buddy (Copilot Free también funciona) |

[DIAGRAM: flujo de decisión de chat gratis — Un diagrama de flujo que empieza con la pregunta "¿Quieres chatear gratis en Buddy?" y se ramifica con preguntas sí/no: "¿Tienes computadora prendida?" → sí: "¿Prefieres botones o comandos?" → botones: LM Studio (ruta 5.4); comandos: Ollama (ruta 5.3); no: "¿Tienes cuenta de Google?" → sí: Antigravity (ruta 5.2); no: "¿Quieres una llave con muchos modelos?" → sí: OpenRouter (ruta 5.5); no: OpenCode gratis (ruta 5.1). Una rama aparte abajo: "¿Sin internet?" → modelo en el teléfono (ruta 5.6), con una advertencia: "solo si el teléfono tiene RAM de sobra". Cada hoja del flujo muestra el tiempo aproximado y lo que se necesita.]

---

## 6. Cómo usar los agentes y la burbuja flotante

### 6.1 La burbuja

1. Abre Buddy. La burbuja flotante aparece sobre tus aplicaciones.
2. Toca la burbuja para abrir el chat.
3. Escribe o di lo que quieres, por ejemplo: "contesta a Sam que llego tarde" o "agrega un Switch 2 a mi carrito de Amazon".
4. El agente lee la pantalla, toca y escribe por ti.
5. Cuando el agente va a enviar, publicar, comprar o borrar algo, aparece una **tarjeta de aprobación**. Toca **Aprobar**, **Rechazar** o **Cambiar**.

Puedes arrastrar la burbuja para moverla. Para esconderla, arrástrala hacia abajo o ciérrala desde la notificación de Buddy.

### 6.2 Cambiar de agente o de modelo

1. Abre un chat.
2. Toca el nombre del agente o del modelo en la parte superior.
3. Elige otro agente (Claude Code, Codex, OpenCode, Antigravity, Grok, Copilot o Pi) o un modelo distinto.
4. Cada chat puede tener su propio agente y su propio modelo.

**Modo Auto (versión 2.7.0 y superior).** Buddy puede pasar tu mensaje por varios agentes gratis, uno tras otro: si uno está saturado, el mensaje pasa al siguiente. Tú eliges el orden. Útil cuando los modelos gratis están ocupados.

### 6.3 Funciones avanzadas

- **Mostrarme cómo.** Pide "muéstrame cómo activar el modo oscuro": Buddy señala cada paso y espera tu toque.
- **Reglas de notificaciones.** "Cuando un cliente pregunte en WhatsApp, responde con nuestros horarios": Buddy actúa solo con tu permiso, con una cuenta atrás que puedes parar, o de inmediato.
- **Equipos (Teams).** Varios agentes en un mismo chat, cada uno con su agente y su modelo ("Claude Code dirige, Codex construye, Pi revisa"). Elige una forma (líder + trabajadores, tubería, hacedor + revisor) y el agente del chat dirige.
- **Rutinas.** "Guarda esto como rutina": los pasos de una tarea que el agente ya hizo se repiten en segundos desde Ajustes, con espacios para lo que cambia (un nombre, una hora).
- **Navegador en segundo plano.** Páginas web dentro de Buddy sin tomar tu pantalla, incluso con el teléfono bloqueado. Buddy marca lo que tienes que hacer tú (iniciar sesión, un captcha) y nunca escribe tus contraseñas.
- **Voz.** Habla con Buddy y escucha las respuestas en voz alta.
- **Crear aplicaciones.** Activa las herramientas de Linux en un chat y pide "hazme una app de calculadora": Buddy construye un APK real en el teléfono y, en la versión de GitHub, también lo instala.
- **Archivos.** Explora el Linux de Buddy, sube archivos de cualquier tamaño desde el teléfono o la computadora, y saca lo que los agentes crearon. Puedes darle a un chat una carpeta de proyecto para trabajar en ella.

---

## 7. Conectar Buddy con una computadora

Hay tres formas de conectar Buddy con una computadora. Son distintas: no las confundas.

[DIAGRAM: conexión teléfono–computadora — Un diagrama con el teléfono Android con Buddy a la izquierda y una computadora (laptop) a la derecha, unidos por una nube central etiquetada "Tailscale (red privada)". Tres flechas numeradas entre ambos: (1) "Ver los chats en el navegador" — del teléfono a la laptop, etiqueta "Ajustes → Other devices, sin cuenta ni servidor"; (2) "El teléfono como servidor MCP" — de la laptop al teléfono, etiqueta "buddy-phone-bridge, token por instalación"; (3) "La laptop como servidor de modelos" — de la laptop al teléfono, etiqueta "Ollama :11434 o LM Studio :1234, usa la IP, nunca localhost". Debajo, una nota: "Las flechas 1 y 2 usan Tailscale. La flecha 3 funciona en el mismo Wi-Fi o por Tailscale".]

### 7.1 Ver los mismos chats en la computadora (por Tailscale)

Tus chats, tarjetas, archivos y las pantallas del teléfono se ven en un navegador de la computadora, directo desde el teléfono por Tailscale. No hay cuenta ni servidor de por medio. Los agentes también pueden ejecutar comandos en tu computadora por SSH, cada uno con tu aprobación previa.

1. Instala **Tailscale** en el teléfono (desde F-Droid o Google Play) y en la computadora (desde tailscale.com).
2. Entra con la **misma cuenta** en ambos aparatos.
3. **Aprueba el aparato** cuando Tailscale lo pida (en la página de administración de Tailscale).
4. En Buddy, ve a **Ajustes → Other devices**.
5. Abre en el navegador de la computadora la dirección que Buddy te muestra.
6. Ahí verás los mismos chats, con las tarjetas de aprobación.

### 7.2 Usar las herramientas del teléfono desde tus propias sesiones en la computadora

Las mismas herramientas del teléfono (leer pantalla, tocar, escribir) se pueden usar como un servidor MCP local para tus propias sesiones de Claude Code, Codex, OpenCode, Antigravity, Grok, Copilot o Pi en la computadora, o por stdio con `mcp-bridge`.

1. En Buddy, ve a **Ajustes → Phone tools in your own sessions**.
2. Abre **Phone tools on Tailscale** para ver la dirección y el token de tu instalación.
3. En tu computadora, agrega el servidor MCP con el paquete `buddy-phone-bridge`. Ejemplo para Claude Code:
   ```
   claude mcp add buddy-phone-tools -e 'BUDDY_URL=<BUDDY_URL>' -e 'BUDDY_TOKEN=<tu-token>' -- npx -y buddy-phone-bridge@1.3.0
   ```
4. Sustituye `<BUDDY_URL>` y `<tu-token>` por los valores que muestra Buddy. Nunca compartas el token.

> Nota: este método usa documentación de la comunidad (paquete `buddy-phone-bridge`). Si la versión del paquete cambió, consulta la documentación actual del proyecto en GitHub.

### 7.3 La computadora como servidor de modelos

Es lo mismo que las rutas 5.3 (Ollama) y 5.4 (LM Studio) del capítulo 5: el modelo corre en tu computadora y Buddy en el teléfono lo usa por la red. Funciona en el mismo Wi-Fi o por Tailscale. Recuerda: en Buddy escribe la dirección IP de la computadora (`http://192.168.1.100:11434` o `http://192.168.1.100:1234`), nunca `localhost`, y deja la llave vacía (salvo que hayas activado tokens en LM Studio).

---

## 8. Solución de problemas

| Problema | Causa probable | Solución |
|---|---|---|
| "Model unavailable" en un modelo gratis de OpenCode | El modelo gratis está saturado | Elige otro modelo gratis; si fallan dos o tres, espera unos 15 minutos |
| Buddy no conecta con Ollama o LM Studio | La computadora está apagada, el servidor no corre, o escribiste `localhost` | Revisa que la computadora esté prendida, que Ollama o LM Studio esté corriendo, y que la dirección sea la IP de la computadora (no `localhost`) |
| Conexión rechazada con Ollama | Falta `OLLAMA_HOST=0.0.0.0` o el cortafuegos bloquea el puerto | Repite los pasos de la ruta 5.3, reinicia Ollama y permite el puerto TCP 11434 en el cortafuegos |
| Conexión rechazada con LM Studio | El servidor solo escucha en la computadora | En LM Studio, activa servir en la red local (Server Settings) y revisa que el modelo esté cargado y el servidor encendido |
| "Model unavailable" en todos los modelos | Límite diario alcanzado (por ejemplo, 50 peticiones por día en OpenRouter gratis) | Espera al día siguiente o cambia a otro proveedor gratis |
| El modelo responde muy lento | Modelo chico en CPU, o Wi-Fi débil | Usa un modelo más grande en la nube o un modelo gratis de OpenCode; acércate al Wi-Fi |
| El agente toca botones equivocados | El modelo local es demasiado chico para tareas de varios pasos | Usa un modelo más grande y bueno llamando herramientas, o un modelo de la nube |
| La burbuja no aparece | Falta el permiso de mostrar sobre otras aplicaciones, o el servicio de accesibilidad está apagado | Activa el servicio de accesibilidad de Buddy y el permiso de superposición en Ajustes |
| Buddy se cierra solo | Android lo cierra por la batería | Pon el uso de batería de Buddy en **Sin restricciones** y agrégalo a "Aplicaciones que nunca duermen" (capítulo 4.2) |
| Instalación bloqueada o "Ajuste restringido" | Android bloquea permisos en apps instaladas fuera de tiendas | Lee la guía "Setup in detail" en el repositorio de Buddy (carpeta `docs`) |
| La llave de OpenRouter no funciona | Llave copiada incompleta o con espacios | Cópiala de nuevo desde openrouter.ai/keys; debe empezar con `sk-or-v1-`, sin espacios |
| El modo en segundo plano no se activa | Falta configurar la depuración inalámbrica | El modo en segundo plano se configura una sola vez con la depuración inalámbrica del propio teléfono, sin computadora; sigue los pasos que muestra Buddy |

---

## 9. Seguridad y privacidad

Lee esta sección completa antes de dar permisos a un agente. Un servicio de accesibilidad es poderoso.

### 9.1 Lo que protege Buddy

- **Solo local.** Las herramientas del teléfono escuchan en `127.0.0.1` con un token aleatorio por instalación.
- **Buddy impone las aprobaciones, no el agente.** Las aplicaciones de mensajes, compras y dinero empiezan con un límite estricto: Buddy mismo se detiene en botones como Enviar, Pagar y Eliminar hasta que tú lo apruebes.
- **Sin contraseñas.** Buddy nunca escribe contraseñas, códigos ni datos de pago; te los entrega a ti.
- **Lo que sale del teléfono:** solo lo que el agente envía a su proveedor (Anthropic, OpenAI, Google, xAI, el servicio de OpenCode o el proveedor que conectaste) para responderte.

### 9.2 El riesgo principal: inyección de instrucciones

Un mensaje o una página web podría intentar darle órdenes al agente. El texto en pantalla se trata como contenido, y la tarjeta de aprobación es la última defensa: **lee la tarjeta antes de aprobar**. Si la tarjeta dice algo distinto de lo que pediste, toca **Rechazar**.

### 9.3 Llaves de API

- **Nunca compartas una llave.** Una llave es como una contraseña: quien la tenga puede gastar tu saldo.
- **Ponle un límite de gasto** a cada llave en el panel del proveedor (OpenRouter lo permite al crear la llave).
- **Guarda la llave en cuanto la copies.** OpenRouter la muestra una sola vez.
- **No pegues llaves en chats públicos, foros ni repositorios.** Si una llave se filtra en GitHub, OpenRouter te avisa por correo, pero debes revocarla de inmediato.
- Según la propia pantalla de Buddy al agregar una conexión, las llaves se guardan cifradas en el teléfono y los agentes no las ven. (Esto es lo que muestra la aplicación; no está verificado en la documentación pública del proyecto.)

### 9.4 Servidores locales sin contraseña

Ollama y LM Studio no tienen contraseña por defecto. Solo los abras en una red en la que confíes (tu casa). Si abres LM Studio a tu red local, activa primero los **API tokens** en los ajustes del servidor. Nunca expongas el puerto 11434 (Ollama) ni el 1234 (LM Studio) a internet.

### 9.5 Descargas

Descarga Buddy solo desde GitHub (releases oficiales) o F-Droid. Play Protect puede marcar el APK como dañino porque una aplicación de accesibilidad con permisos de lectura de SMS se parece al malware bancario; Buddy ya no pide el permiso de SMS, pero descarga solo de las fuentes oficiales.

### 9.6 Qué Buddy no hace

Buddy no cambia los ajustes del sistema de Android, no enciende la depuración por ti, no arregla otros servicios del teléfono y no opera la pantalla de otras aplicaciones más allá de lo que hace a través de su servicio de accesibilidad. Si algo del sistema no funciona (por ejemplo, un servicio que se reinicia solo), hay que arreglarlo en los ajustes del teléfono, no con Buddy.

---

## 10. Preguntas frecuentes

**¿Cuánto cuesta Buddy?**
Buddy es gratis. El agente usa los límites de tu plan, o nada en absoluto con los modelos gratis de OpenCode (sin cuenta) o el plan gratis de Antigravity (cuenta de Google).

**¿Hay Buddy para iPhone?**
No. iOS no permite que una aplicación opere otras aplicaciones.

**¿Qué teléfonos sirven?**
Android 11 o superior, de 64 bits. En algunas marcas, pon el uso de batería de Buddy en **Sin restricciones**.

**¿Necesito una computadora, adb o root?**
No. Todo funciona en el teléfono. La computadora solo hace falta si quieres correr el modelo en ella.

**¿Cuál agente uso para chatear gratis?**
OpenCode con sus modelos gratis (sin cuenta), Antigravity con el plan gratis de Google, o Copilot Free. Si quieres muchos modelos con una sola llave, OpenRouter.

**¿Funciona sin internet?**
Solo con un modelo dentro del teléfono (ruta 5.6) o con un modelo en tu computadora por Wi-Fi local (rutas 5.3 y 5.4). Los modelos gratis de la nube necesitan internet.

**¿Buddy puede arreglar mi teléfono o cambiar sus ajustes?**
No. Buddy opera aplicaciones a través de la pantalla. No cambia ajustes del sistema ni repara servicios del teléfono.

**¿Dónde se guardan mis chats?**
En el teléfono, dentro de Buddy. Puedes exportar un chat como archivo JSON y restaurarlo después.

**¿Puedo ver los mismos chats en mi computadora?**
Sí, por Tailscale: **Ajustes → Other devices** (capítulo 7.1).

**¿Qué hago si un modelo gratis dice "Model unavailable"?**
Elige otro modelo gratis. Si fallan varios, espera unos 15 minutos: los modelos gratis se saturan.

**¿Es seguro darle a Buddy el servicio de accesibilidad?**
El servicio de accesibilidad puede ver la pantalla y tocar por ti. Buddy es de código abierto (Apache 2.0) y las aprobaciones las impone Buddy, no el agente. Lee las tarjetas de aprobación y no apruebes nada que no pediste. Lee el capítulo 9 completo.

**¿Puedo contribuir al proyecto?**
Sí: reportes de errores, ideas, correcciones de traducción y código son bienvenidos. Para código, empieza abriendo un issue en GitHub. El proyecto está en `github.com/ghorbelhamdi/buddy-android`.

---

## 11. Fuentes e historial de versiones

### 11.1 Fuentes consultadas (11 de diciembre de 2026)

| Fuente | Dirección | Qué se verificó |
|---|---|---|
| Buddy — README oficial (GitHub) | github.com/ghorbelhamdi/buddy-android | Agentes, requisitos, instalación, modelos locales, computadora por Tailscale, seguridad, costo, actualización |
| Buddy — sitio web oficial | ghorbelhamdi.github.io/buddy-android | Descripción general y demostración |
| Buddy — F-Droid | f-droid.org/packages/app.buddy.assistant | Versión 2.7.1, canales de instalación |
| Buddy — Fossdroid | fossdroid.com/a/buddy.html | Versión 2.7.1, fecha de actualización 10 de diciembre de 2026 |
| Buddy — artículo del autor (dev.to) | dev.to/ghorbelhamdi (dos artículos) | Historia del proyecto, distribución, Play Protect, modelo local con llama.cpp |
| Ollama — documentación y guías | ollama.com | `OLLAMA_HOST`, puerto 11434, `setx` en Windows, cortafuegos |
| LM Studio — documentación y guías | lmstudio.ai | Servidor local, puerto 1234, pestaña Developer, acceso a red y API tokens |
| OpenRouter — documentación y guías | openrouter.ai | Llaves (`/keys`), modelos `:free`, límites 20/min y 50/1,000 por día, prefijo `sk-or-v1-` |
| Manual corto anterior | (manual interno, 10 de diciembre de 2026) | Rutas de Ollama/LM Studio/OpenRouter ya verificadas para Buddy |

### 11.2 Historial de versiones de este manual

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0 | 11 de diciembre de 2026 | Primera edición profesional. Buddy 2.7.1. Capítulos 1–11. |
| 0.1 | 10 de diciembre de 2026 | Manual corto en español con 4 rutas de chat gratis (OpenCode, Ollama, LM Studio, OpenRouter) y modelo en el teléfono. |

### 11.3 Notas de verificación

- La versión de Buddy se tomó de F-Droid (2.7.1, 10 de diciembre de 2026). El README del proyecto todavía dice "Status: 2.6, early": el texto del README va por detrás de las versiones publicadas.
- El valor recomendado de contexto de Ollama en este manual es `OLLAMA_CONTEXT_LENGTH=49152` (48k), según el README oficial de Buddy. El manual corto anterior usaba 24576; el valor de 48k es el recomendado por el proyecto.
- El enlace de pruebas cerradas de Google Play no se verificó en este manual; Google Play rechazó la producción y no es una vía recomendada.
- La afirmación de que Buddy guarda las llaves cifradas en el teléfono y que los agentes no las ven proviene de la propia pantalla de la aplicación; no se verificó en la documentación pública.
- Los nombres exactos de los menús de Buddy pueden variar entre versiones. Las rutas de este manual corresponden a la versión 2.7.x.

---

*Fin del manual. Si este manual te sirvió, compártelo: es para la comunidad.*
