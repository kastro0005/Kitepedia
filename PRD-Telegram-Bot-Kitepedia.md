# Documento de Especificaciones Tecnicas (PRD)
## Proyecto: Telegram Bot - Asistente Tecnico de Kitesurf y Foil (Trim & Tuning Expert)

**Version:** 1.0  
**Fecha:** 2026-06-05  
**Proposito:** Guia detallada para el desarrollo de un bot de soluciones tecnicas de emergencia en playa y mantenimiento de equipos.

---

## 1. Objetivo del sistema

El sistema consiste en un bot de Telegram interactivo, estructurado como un sistema experto de diagnostico rapido. Esta optimizado para entornos de playa (baja conectividad, pantallas bajo luz solar), utilizando menus estrictamente basados en botones integrados (`InlineKeyboardMarkup`).

El bot guia al usuario mediante arboles de decision para resolver fallos en:
- Cometas tipo Foil (cajones)
- Cometas LEI (inflables)
- Geometria y ajuste de barras de control

### 1.1 Alcance funcional
- Navegacion guiada por menus y submenus.
- Diagnosticos por sintoma con causa tecnica + solucion rapida + mantenimiento.
- Navegacion segura con acciones `Volver` e `Inicio` en todos los nodos hoja.
- Alerta critica para incompatibilidad de geometria de lineas (`V baja` vs `V alta`).

### 1.2 Fuera de alcance (v1.0)
- Procesamiento de imagen/video para deteccion automatica.
- Integracion con sensores, estaciones meteorologicas o telemetria IoT.
- Perfilado de usuario avanzado o historial en base de datos externa.

---

## 2. Arquitectura de flujo y navegacion

El bot operara con una maquina de estados simple basada en callbacks. Cada interaccion debe actualizar el mismo mensaje cuando sea posible (`editMessageText`) para mantener flujo limpio y evitar ruido en chat.

Comando inicial: `/start`

```text
                  [ Comando /start ]
                           |
         +-----------------+-----------------+
         v                 v                 v
  [ Foil Kites ]    [ LEI Kites ]    [ Barras de Control ]
```

### 2.1 Principios UX (movil y playa)
- Textos cortos y escaneables (bloques de 3-5 lineas).
- Uso de encabezados visuales con iconos y etiquetas de severidad.
- Botones grandes y consistentes.
- Evitar scroll extenso: dividir contenido largo en pasos.

### 2.2 Reglas de navegacion
- Todo nodo hoja debe incluir:
  - `Volver` al submenu anterior.
  - `Inicio` al menu raiz.
- El callback de botones debe ser estable (no cambiar IDs entre versiones menores).
- Si falla un callback no registrado, mostrar mensaje de recuperacion y volver a `menu_raiz`.

---

## 3. Modulo de diagnostico: Foil Kites

Prioridad maxima por complejidad del bridle y Mixer Test en perfiles deformables.

### 3.1 Sintoma: Caida hacia atras / Backstall

**Analisis tecnico:**  
Las lineas traseras (direccion/freno) estan mas cortas de lo debido respecto a las delanteras, o la linea de freno (Z) ha encogido. Al tirar de barra o en viento suave, se corta flujo en borde de fuga y la cometa retrocede.

**Solucion inmediata en playa:**
1. Aplicar despotenciacion completa (tirar cabo de depower).
2. Alargar lineas traseras usando nudos de ajuste bajo flotadores.

**Solucion permanente (mantenimiento):**
- Ejecutar Mixer Test en tierra.
- Reajustar B y C contra referencia A.
- Si Z esta corta, liberar nudo de mezclador para retrasar freno.

### 3.2 Sintoma: Colapso de frente / Frontstall ("Hindenburg")

**Analisis tecnico:**  
Lineas delanteras excesivamente cortas o perfil demasiado plano en borde de ataque, entrada de flujo por intrados y perdida de sustentacion en borde de ventana.

**Solucion aplicable:**
1. Retrasar o acortar un punto traseras en barra para mantener tension minima estructural.
2. En Mixer Test, desplazar poleas para aumentar camber y estabilidad en rachas.

### 3.3 Sintoma: Perdida de velocidad de giro / Respuesta lenta

**Analisis tecnico:**  
Destensado de linea Z, estiramiento de traseras o encogimiento de bridas A/B por carga constante.

**Solucion:**
- Verificar simetria de bridas principales.
- Aplicar acortamiento controlado en pigtails traseros de direccion.

---

## 4. Modulo de diagnostico: LEI Kites

### 4.1 Ajuste de velocidad de giro y presion de barra

**Giro rapido / presion ligera:**  
Conectar traseras en pigtail del borde de fuga mas cercano al extremo de ala.

**Giro lento / freestyle (presion pesada):**  
Conectar traseras en pigtail mas alejado del borde de fuga para mayor feedback sin mirar la cometa.

### 4.2 Ajuste de potencia base en pigtails

**Viento limite inferior (poco viento):**  
Anclar traseras en nodo mas cercano a cometa para maximizar angulo de ataque base (vigilar backstall).

**Viento limite superior (rachas fuertes):**  
Anclar delanteras en nodo mas corto y traseras en nodo mas largo para forzar angulo de ataque minimo de seguridad.

---

## 5. Modulo avanzado: Tuning y comprobacion de barras

### 5.1 Test de lineas a cero (barra a 0 nudos)

Procedimiento:
1. Fijar 4 (o 5) lineas a anclaje solido.
2. Desenrollar completo y aplicar tension constante.
3. Depower en maxima potencia (completamente liberado).
4. Llevar barra al tope inferior (tocando chicken loop).

**Logica de evaluacion:**
- Resultado optimo: las 4 lineas iguales bajo tension.
- Traseras largas: perdida de respuesta. Ajustar nudos ocultos bajo flotadores.
- Delanteras largas: causa backstall cronico. Compensar estirando traseras o agregando pigtails/extensores en delanteras.

### 5.2 Geometria de lineas: V baja vs V alta

**V baja (Low V Split):**
- Separacion frontal cerca del depower.
- Sensacion de barra directa.
- Mayor rango de depower activo.

**V alta (High V Split):**
- Delanteras unidas hasta distribuidor a distancia (tipico 4 a 6 m).
- Cierra arco, estabiliza en viento fuerte.
- Reduce deformacion lateral en ciertos foils y kites de alto aspect.

**Advertencia obligatoria del bot (si hay incompatibilidad):**

`Aviso critico: El uso de V baja provocara el cierre involuntario de los extremos del ala (wingtips), inestabilidad en rafagas y perdida de reactividad en el despotenciador. Instala un hub distribuidor de V alta en tus lineas de potencia.`

### 5.3 Configuracion del recorrido del depower

El bot debe guiar ajuste de longitud del cabo de depower segun alcance del usuario para que:
- Al soltar barra por completo, el ala reduzca potencia de forma efectiva.
- El usuario mantenga alcance ergonomico de mandos criticos.

---

## 6. Estructura de datos para implementacion

### 6.1 Modelo JSON conceptual (nodos de menu)

```json
{
  "menu_raiz": {
    "text": "Selecciona el componente a diagnosticar en la playa:",
    "buttons": [
      {"text": "Foil Kites", "callback_data": "menu_foil"},
      {"text": "LEI Kites", "callback_data": "menu_lei"},
      {"text": "Barras de Control", "callback_data": "menu_bar"}
    ]
  },
  "menu_foil": {
    "text": "Diagnostico de Foil Kites. Selecciona el comportamiento:",
    "buttons": [
      {"text": "Caida hacia atras (Backstall)", "callback_data": "foil_backstall"},
      {"text": "Colapso de frente (Frontstall)", "callback_data": "foil_frontstall"},
      {"text": "Perdida de giro (Respuesta lenta)", "callback_data": "foil_slow_turn"},
      {"text": "Volver", "callback_data": "menu_raiz"}
    ]
  },
  "foil_backstall": {
    "text": "DIAGNOSTICO: BACKSTALL CRONICO\\n\\nLineas traseras cortas o linea Z sobretensada.\\n\\nAjuste rapido: suelta depower o alarga traseras desde nudos del flotador.\\nMantenimiento: realiza Mixer Test alineando A, B y C.",
    "buttons": [
      {"text": "Volver", "callback_data": "menu_foil"},
      {"text": "Inicio", "callback_data": "menu_raiz"}
    ]
  }
}
```

### 6.2 Contrato de nodo recomendado

```json
{
  "id": "string",
  "text": "string",
  "parse_mode": "Markdown | HTML | null",
  "buttons": [
    { "text": "string", "callback_data": "string" }
  ],
  "meta": {
    "severity": "info | warning | critical",
    "category": "foil | lei | bar",
    "tags": ["backstall", "mixer", "depower"]
  }
}
```

### 6.3 Convencion de callbacks
- `menu_*`: nodos de navegacion.
- `foil_*`, `lei_*`, `bar_*`: nodos de diagnostico.
- Longitud maxima callback Telegram: 64 bytes.

---

## 7. Requisitos no funcionales

- Compatibilidad: Telegram Bot API estable.
- Latencia objetivo por accion: < 1.5 s en conectividad media.
- Tolerancia a conectividad pobre: reintentos ligeros en envio/edicion.
- Legibilidad: mensajes de alto contraste semantico (texto directo, poco ruido).

---

## 8. Manejo de errores y fallback

- Callback inexistente: responder con `Estado no reconocido. Volviendo a Inicio.` y renderizar `menu_raiz`.
- Error de edicion de mensaje (mensaje viejo/no editable): enviar nuevo mensaje con mismo contenido.
- Excepcion general: log tecnico interno + mensaje corto al usuario.

---

## 9. Criterios de aceptacion (v1.0)

1. `/start` muestra menu raiz con 3 rutas principales.
2. Cada ruta permite navegar y regresar sin bloquear flujo.
3. Modulo Foil incluye al menos: Backstall, Frontstall y Respuesta lenta.
4. Modulo LEI incluye ajustes de giro/presion y potencia base por viento.
5. Modulo Barras incluye test a cero, V baja/V alta y ajuste depower.
6. El bot muestra alerta critica al detectar incompatibilidad V baja vs cometa para V alta.
7. Todas las pantallas hoja tienen botones `Volver` e `Inicio`.
8. Ante callback invalido, el sistema se recupera automaticamente a menu raiz.

---

## 10. Roadmap sugerido

### Fase 1 (MVP)
- Motor de estados por diccionario JSON.
- Menus principales + diagnosticos criticos.
- Navegacion robusta y fallback.

### Fase 2
- Perfil de usuario (peso, spot, rango de viento habitual).
- Recomendaciones contextualizadas por condicion.

### Fase 3
- Modo offline parcial con cache local.
- Version multilenguaje.

---

## 11. Stack tecnico recomendado

- Lenguaje: Node.js (TypeScript) o Python.
- Libreria Telegram:
  - Node.js: `telegraf`
  - Python: `python-telegram-bot`
- Estructura minima:
  - `src/data/menus.json`
  - `src/bot/handlers/*`
  - `src/bot/router/*`
  - `src/utils/fallback.ts|py`

Este PRD define la base tecnica para implementar un asistente de trim y tuning utilizable en playa con interaccion rapida, robusta y de bajo error operativo.
