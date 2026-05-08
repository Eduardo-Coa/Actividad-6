# CLAUDE.md — Sistema de Monitoreo de Comportamiento de Conductores

> Documento de contexto para Claude Code. Contiene el diseño completo del sistema, las decisiones tomadas, y la guía de implementación. **Lee este archivo antes de generar o modificar código.**

---

## 📌 Resumen del proyecto

**Nombre:** Sistema de Monitoreo de Comportamiento de Conductores
**Lenguaje:** Python 3.10+
**Persistencia:** JSON (un solo archivo)
**Dominio:** Gestión de flotas de transporte (taxis, mensajería, transporte público) con registro de trayectos, infracciones y evaluación del desempeño de conductores.

### Objetivo académico

Demostrar la aplicabilidad de los siguientes conceptos de POO:

- ✅ Herencia
- ✅ Reutilización de código (vía `super()`)
- ✅ Polimorfismo
- ✅ Modularidad (separación en módulos)
- ✅ Manejo de archivos (JSON)
- ✅ Pruebas unitarias (`unittest`)

---

## 🏗️ Arquitectura del proyecto

### Estructura de carpetas y archivos

```
sistema_monitoreo/
│
├── modelos/
│   ├── __init__.py
│   ├── conductor.py          → clase Conductor
│   ├── vehiculo.py           → Vehiculo (abstracta), Taxi, Mensajeria, TransportePublico
│   ├── trayecto.py           → clase Trayecto
│   ├── infraccion.py         → Infraccion (abstracta), ExcesoVelocidad, SemaforoRojo, MalParqueo
│   └── evaluacion.py         → clase EvaluacionConduccion
│
├── persistencia/
│   ├── __init__.py
│   └── gestor_archivos.py    → clase GestorArchivos (JSON)
│
├── tests/
│   ├── __init__.py
│   └── test_sistema.py       → pruebas unitarias con unittest
│
├── main.py                   → programa principal con menú interactivo
├── datos.json                → archivo de persistencia (creado en ejecución)
├── README.md                 → instrucciones de uso
└── CLAUDE.md                 → este archivo
```

---

## 📚 Definición completa de clases

### 1. `Conductor` (clase concreta, NO hereda de Persona)

> **Nota de diseño:** Se decidió no usar una clase abstracta `Persona` porque solo había una subclase. Mantener una jerarquía con un solo hijo es sobreingeniería.

**Atributos:**
- `nombre: str`
- `cedula: str` — sirve también como identificador único (en Colombia coincide con el número de licencia)
- `telefono: str`
- `categoria_licencia: str` — ej: "C1" (taxi), "C2" (bus), "C3" (carga pesada)

**Métodos:**
- `mostrar_info() -> str`
- `to_dict() -> dict`
- `from_dict(data: dict) -> Conductor` (classmethod)

---

### 2. `Vehiculo` (clase ABSTRACTA)

**Atributos:**
- `placa: str`
- `marca: str`
- `modelo: str`
- `anio: int`

**Métodos:**
- `tipo_servicio() -> str` **[ABSTRACTO]** — debe implementarse en cada subclase
- `mostrar_info() -> str` — implementación base, las hijas la extienden con `super()`
- `to_dict() -> dict` — debe incluir `"tipo": self.__class__.__name__` para deserialización polimórfica
- `from_dict(data: dict)` (classmethod)

**Importante:** Usar `from abc import ABC, abstractmethod`. La clase debe heredar de `ABC` y `tipo_servicio` debe llevar `@abstractmethod`.

---

### 3. `Taxi` (hereda de `Vehiculo`)

**Atributos propios:**
- `numero_movil: str` — ej: "Móvil 245"
- `empresa_afiliada: str` — ej: "Taxis Libres"

**Métodos:**
- `tipo_servicio()` → retorna `"Taxi - servicio urbano de pasajeros"`
- `mostrar_info()` → extiende con `super().mostrar_info()` y agrega móvil + empresa
- `to_dict()` → extiende con `super().to_dict()` y agrega los campos propios
- `from_dict(data)` (classmethod)

---

### 4. `Mensajeria` (hereda de `Vehiculo`)

**Atributos propios:**
- `capacidad_carga_kg: float` — ej: 1500.0
- `empresa: str` — ej: "Servientrega"

**Métodos:**
- `tipo_servicio()` → retorna `"Mensajería - reparto de paquetería"`
- `mostrar_info()`, `to_dict()`, `from_dict()` (mismo patrón que Taxi)

---

### 5. `TransportePublico` (hereda de `Vehiculo`)

**Atributos propios:**
- `numero_ruta: str` — ej: "R-12"
- `capacidad_pasajeros: int` — ej: 40

**Métodos:**
- `tipo_servicio()` → retorna `"Transporte público - ruta fija de pasajeros"`
- `mostrar_info()`, `to_dict()`, `from_dict()` (mismo patrón)

---

### 6. `Infraccion` (clase ABSTRACTA)

**Atributos:**
- `fecha: str` — formato ISO "YYYY-MM-DD HH:MM" (usar str para simplicidad de JSON)
- `monto: float` — valor de la multa en pesos colombianos
- `descripcion: str`
- `ubicacion: str` — dirección o intersección

**Métodos:**
- `calcular_gravedad() -> str` **[ABSTRACTO]** — retorna "leve", "grave" o "gravísima"
- `mostrar_info() -> str`
- `to_dict() -> dict` — debe incluir `"tipo": self.__class__.__name__`
- `from_dict(data)` (classmethod)

---

### 7. `ExcesoVelocidad` (hereda de `Infraccion`)

**Atributos propios:**
- `velocidad_registrada: float`
- `velocidad_limite: float`

**Lógica de `calcular_gravedad()`:**
```python
exceso = self.velocidad_registrada - self.velocidad_limite
porcentaje = (exceso / self.velocidad_limite) * 100
if porcentaje <= 20:
    return "leve"
elif porcentaje <= 50:
    return "grave"
else:
    return "gravísima"
```

---

### 8. `SemaforoRojo` (hereda de `Infraccion`)

**Atributos propios:**
- `tiempo_en_rojo: int` — segundos que llevaba en rojo el semáforo
- `con_camara: bool` — True si fue detectada por cámara, False si por agente

**Lógica de `calcular_gravedad()`:**
```python
if self.tiempo_en_rojo <= 2:
    return "leve"
elif self.tiempo_en_rojo <= 5:
    return "grave"
else:
    return "gravísima"
```

**`mostrar_info()`** debe mostrar también si fue detectada por cámara o por agente.

---

### 9. `MalParqueo` (hereda de `Infraccion`)

**Atributos propios:**
- `tipo_zona: str` — ej: "frente a hidrante", "zona amarilla", "doble fila"
- `vehiculo_inmovilizado: bool` — True si la grúa lo se llevó
- `tiempo_estacionado: float` — minutos

**Lógica de `calcular_gravedad()`:**
```python
zonas_gravisimas = ["frente a hidrante", "paradero de bus", "rampa de discapacitados"]
zonas_graves = ["zona amarilla", "sobre andén", "doble fila"]

if self.tipo_zona in zonas_gravisimas:
    gravedad = "gravísima"
elif self.tipo_zona in zonas_graves:
    gravedad = "grave"
else:
    gravedad = "leve"

# Si fue inmovilizado, sube un nivel
if self.vehiculo_inmovilizado and gravedad == "leve":
    gravedad = "grave"

# Si llevaba más de 1 hora, también sube
if self.tiempo_estacionado > 60 and gravedad == "leve":
    gravedad = "grave"

return gravedad
```

---

### 10. `Trayecto` (clase concreta)

**Atributos:**
- `origen: str`
- `destino: str`
- `fecha: str`
- `distancia_km: float`
- `duracion_min: int`
- `conductor: Conductor` — referencia al objeto
- `vehiculo: Vehiculo` — referencia al objeto (puede ser cualquier subclase)
- `infracciones: list[Infraccion]` — inicializar como lista vacía

**Métodos:**
- `agregar_infraccion(infraccion: Infraccion)` — añade a la lista
- `calcular_velocidad_promedio() -> float` — calculado, no almacenado
- `mostrar_info() -> str`
- `to_dict() -> dict` — debe serializar conductor, vehículo e infracciones recursivamente
- `from_dict(data)` (classmethod) — debe reconstruir conductor, vehículo e infracciones según el campo `"tipo"`

**Patrón crítico para `from_dict()` de Trayecto:**
```python
@classmethod
def from_dict(cls, data):
    conductor = Conductor.from_dict(data["conductor"])

    # Reconstrucción polimórfica del vehículo
    tipo_v = data["vehiculo"]["tipo"]
    if tipo_v == "Taxi":
        vehiculo = Taxi.from_dict(data["vehiculo"])
    elif tipo_v == "Mensajeria":
        vehiculo = Mensajeria.from_dict(data["vehiculo"])
    elif tipo_v == "TransportePublico":
        vehiculo = TransportePublico.from_dict(data["vehiculo"])

    # Reconstrucción polimórfica de las infracciones
    infracciones = []
    for inf_data in data["infracciones"]:
        tipo_i = inf_data["tipo"]
        if tipo_i == "ExcesoVelocidad":
            infracciones.append(ExcesoVelocidad.from_dict(inf_data))
        elif tipo_i == "SemaforoRojo":
            infracciones.append(SemaforoRojo.from_dict(inf_data))
        elif tipo_i == "MalParqueo":
            infracciones.append(MalParqueo.from_dict(inf_data))

    trayecto = cls(
        origen=data["origen"],
        destino=data["destino"],
        # ... resto de campos
        conductor=conductor,
        vehiculo=vehiculo
    )
    trayecto.infracciones = infracciones
    return trayecto
```

---

### 11. `EvaluacionConduccion` (clase concreta)

**Atributos:**
- `conductor: Conductor`
- `periodo: str` — ej: "2026-04", "2026-Q1"
- `trayectos_evaluados: list[Trayecto]`
- `puntaje: float` — calculado y almacenado (es un valor histórico)
- `fecha_evaluacion: str`

**Métodos:**
- `calcular_puntaje() -> float` — recorre trayectos e infracciones aplicando polimorfismo
- `obtener_clasificacion() -> str` — convierte puntaje a etiqueta cualitativa
- `generar_reporte() -> str` — reporte completo en texto
- `to_dict()`, `from_dict()`

**Lógica de `calcular_puntaje()`:**
```python
def calcular_puntaje(self):
    puntaje = 100
    for trayecto in self.trayectos_evaluados:
        for infraccion in trayecto.infracciones:
            gravedad = infraccion.calcular_gravedad()  # ← POLIMORFISMO
            if gravedad == "leve":
                puntaje -= 5
            elif gravedad == "grave":
                puntaje -= 15
            elif gravedad == "gravísima":
                puntaje -= 30
    self.puntaje = max(0, puntaje)
    return self.puntaje
```

**Lógica de `obtener_clasificacion()`:**
```python
if self.puntaje >= 90: return "Excelente"
elif self.puntaje >= 70: return "Bueno"
elif self.puntaje >= 50: return "Regular"
else: return "Deficiente"
```

---

### 12. `GestorArchivos` (clase concreta utilitaria)

**Atributos:**
- `ruta_archivo: str` — por defecto `"datos.json"`

**Métodos:**
- `guardar_todo(conductores, trayectos, evaluaciones)` — serializa todo a JSON
- `cargar_todo() -> tuple[list, list, list]` — lee JSON y reconstruye objetos
- `archivo_existe() -> bool`

**Estructura del JSON:**
```json
{
  "conductores": [...],
  "trayectos": [...],
  "evaluaciones": [...]
}
```

**Importante:** Usar `json.dump(datos, f, indent=2, ensure_ascii=False)` para que los acentos y caracteres especiales del español se vean bien.

---

## 🔗 Relaciones entre clases (UML)

| # | Clase A | Tipo | Clase B | Mult. A | Mult. B |
|---|---|---|---|---|---|
| 1-3 | Subclases Vehiculo | Herencia ──▷ | `Vehiculo` | — | — |
| 4-6 | Subclases Infraccion | Herencia ──▷ | `Infraccion` | — | — |
| 7 | `Conductor` | Asociación ──▶ | `Trayecto` | 1 | 0..* |
| 8 | `Vehiculo` | Asociación ──▶ | `Trayecto` | 1 | 0..* |
| 9 | `Trayecto` | **Composición ◆──** | `Infraccion` | 1 | 0..* |
| 10 | `EvaluacionConduccion` | Asociación ──▶ | `Conductor` | 0..* | 1 |
| 11 | `EvaluacionConduccion` | Asociación ──▶ | `Trayecto` | 1 | 1..* |
| 12 | `GestorArchivos` | Dependencia - -▶ | Conductor, Trayecto, Evaluacion | 1 | 0..* |

**Notas importantes:**
- `Conductor` y `Vehiculo` **NO tienen relación directa** — se conectan a través de `Trayecto` (intermediario)
- La relación `Trayecto ◆── Infraccion` es **composición**: las infracciones nacen y mueren con el trayecto

---

## ✅ Lista de tareas para implementar

### Fase 1: Modelos base
- [ ] Crear `modelos/conductor.py` con clase `Conductor`
- [ ] Crear `modelos/vehiculo.py` con `Vehiculo` (abstracta), `Taxi`, `Mensajeria`, `TransportePublico`
- [ ] Crear `modelos/infraccion.py` con `Infraccion` (abstracta), `ExcesoVelocidad`, `SemaforoRojo`, `MalParqueo`
- [ ] Crear `modelos/trayecto.py` con clase `Trayecto`
- [ ] Crear `modelos/evaluacion.py` con clase `EvaluacionConduccion`
- [ ] Crear archivos `__init__.py` con imports adecuados

### Fase 2: Persistencia
- [ ] Crear `persistencia/gestor_archivos.py` con clase `GestorArchivos`
- [ ] Verificar que el JSON serializa y deserializa correctamente con polimorfismo

### Fase 3: Programa principal
- [ ] Crear `main.py` con menú interactivo en consola
- [ ] Opciones del menú:
  1. Registrar conductor
  2. Registrar vehículo (con submenú: taxi/mensajería/transporte público)
  3. Registrar trayecto
  4. Agregar infracción a un trayecto (con submenú: exceso/semáforo/parqueo)
  5. Generar evaluación de un conductor
  6. Ver reporte de evaluación
  7. Listar conductores / vehículos / trayectos
  8. Guardar en archivo
  9. Cargar desde archivo
  0. Salir
- [ ] Cargar datos automáticamente al iniciar si existe `datos.json`
- [ ] Preguntar si guardar al salir

### Fase 4: Pruebas unitarias
- [ ] Crear `tests/test_sistema.py` con `unittest`
- [ ] Casos de prueba mínimos:
  - `test_crear_conductor` — verifica atributos
  - `test_polimorfismo_vehiculo` — verifica que `tipo_servicio()` retorna distinto en cada subclase
  - `test_polimorfismo_infraccion` — verifica `calcular_gravedad()` en cada subclase
  - `test_calculo_velocidad_promedio` — caso normal y caso de duración cero
  - `test_calculo_puntaje_sin_infracciones` — debe ser 100
  - `test_calculo_puntaje_con_infracciones` — verifica descuentos
  - `test_obtener_clasificacion` — todos los rangos
  - `test_persistencia_completa` — guardar, cargar y verificar igualdad
  - `test_composicion_trayecto_infraccion` — agregar infracción y verificar
- [ ] Mínimo 10 pruebas para que sea robusto

### Fase 5: Datos de ejemplo y documentación
- [ ] Crear función `cargar_datos_ejemplo()` en `main.py` con 2-3 conductores, 3-4 vehículos de distintos tipos, 4-5 trayectos con varias infracciones
- [ ] Crear `README.md` con:
  - Descripción del proyecto
  - Cómo ejecutar (`python main.py`)
  - Cómo correr las pruebas (`python -m unittest discover tests`)
  - Explicación breve de cada módulo
  - Captura de pantalla del menú (opcional)

---

## ⚠️ Decisiones de diseño importantes (NO cambiar sin justificación)

1. **No usar clase Persona** — Conductor es la única clase de personas, una jerarquía con un solo hijo es innecesaria.
2. **Cédula = identificador único** — En Colombia coincide con el número de licencia, no se necesitan ambos.
3. **No incluir `años_experiencia` en Conductor** — No se usa en ninguna lógica del sistema.
4. **No incluir método `conducir()` en Conductor** — Era decorativo; el registro de trayectos se hace al instanciar `Trayecto`.
5. **`ubicacion` está en Infraccion (no en SemaforoRojo)** — Aplica a todas las infracciones, debe estar en el padre.
6. **Velocidad promedio NO se almacena** — Se calcula con un método (atributo derivado).
7. **`GestorArchivos` usa Opción A (un solo archivo `datos.json`)** — Más simple para el alcance académico.
8. **Conductor y Vehiculo no tienen relación directa** — Se conectan vía Trayecto. Refleja la realidad de las flotas.
9. **JSON con campo `"tipo"`** — Necesario para reconstruir la subclase correcta al deserializar (polimorfismo en serialización).
10. **Código y comentarios en español** — Es un trabajo académico colombiano, mantener el lenguaje natural.

---

## 🎯 Puntos donde el polimorfismo se evidencia más claramente

Estos son los lugares "estrella" donde mostrar polimorfismo en la entrega:

1. **`EvaluacionConduccion.calcular_puntaje()`** — Recorre infracciones de tipos distintos y llama `calcular_gravedad()` en cada una sin saber su tipo concreto.
2. **Listas mixtas de vehículos** — `for v in flota: print(v.tipo_servicio())` funciona con Taxi, Mensajeria y TransportePublico indistintamente.
3. **Patrón `super().mostrar_info()`** — Cada subclase extiende el comportamiento del padre sin reescribirlo.
4. **`GestorArchivos.cargar_todo()`** — Reconstruye objetos de tipos distintos según el campo `"tipo"` del JSON.

---

## 📝 Convenciones de código

- **Nombres de clases:** `PascalCase` (ej: `EvaluacionConduccion`)
- **Nombres de métodos y atributos:** `snake_case` (ej: `calcular_puntaje`, `numero_movil`)
- **Docstrings:** Usar comentarios en español al inicio de cada clase y método importante
- **Type hints:** Usar siempre que sea posible (`def __init__(self, nombre: str, cedula: str)`)
- **Importaciones:** Agrupar por origen (estándar / proyecto)
- **No usar emojis en el código**, solo en mensajes de consola del menú si se desea

---

## 🚦 Estado actual del proyecto

**Diseño:** ✅ Completo
**Implementación:** ⏳ Pendiente

Cuando retomes el trabajo en Claude Code, este `CLAUDE.md` te dará todo el contexto necesario. Empieza por la **Fase 1** y avanza secuencialmente. Si tienes dudas sobre alguna decisión, está documentada en la sección "Decisiones de diseño importantes".

¡Éxitos con la implementación! 🚗💨
