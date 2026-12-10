# D-38 — Guía de instalación de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | **D-38 · Guía de instalación** |
| Bloque / momento | Bloque 3 — Entregables técnicos · **Final** |
| Proyecto / curso | SERVITEC · Proyecto Integrador 02423 |
| Contenido (JSON) | Requisitos, configuración, despliegue y solución de problemas |
| Artefacto instalado | Monorepo `SERVITEC-Monorepo` — `https://github.com/DevJuanP/SERVITEC-Monorepo` |
| Rama auditada | `feat/paul-cambios` |
| HEAD auditado | `824491c8c928f526c32a1a9c910139a267b8b7b9` |
| Versión exacta en el navegador | `https://github.com/DevJuanP/SERVITEC-Monorepo/tree/824491c8c928f526c32a1a9c910139a267b8b7b9` |
| Identificación completa | **D-36** → [`D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md) |
| Fuentes de esta guía | `README.md` y `tools/db-setup/README.md` del monorepo en ese HEAD |
| Remisiones | **D-30** (arquitectura y puertos) · **D-34** (contrato API) · **D-36** (identificación) |
| Trazabilidad de fuentes | [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md) |

> **Advertencia de secretos.** Esta guía **no contiene** valores de contraseñas, de `JWT_SECRET` ni de API keys. El `README.md` del monorepo advierte que su `.env` versionado contiene credenciales de desarrollo —incluida la API key de Gemini— que **no deben reutilizarse en producción**. No copies ese `.env` como tu configuración: define tus propios valores en tu copia local y en el dashboard de Render. Del bloque-ejemplo del README solo se reproducen aquí puertos y URLs `localhost`, que son públicos.

Los comandos se transcriben **tal como constan** en la fuente (PowerShell, salvo donde se indique bash), con la sección citada al pie de cada bloque. Esta guía no aporta capturas ni evidencia de ejecución: describe el procedimiento documentado, no una instalación realizada por el autor.

---

## 1. Requisitos

### 1.1 Versiones exigidas por la fuente

| Requisito | Versión según la fuente | Fuente | Nota / atribución |
| --- | --- | --- | --- |
| **Node.js** + **npm** | 20+ (recomendado 24) | `README.md` §«Requisitos previos», l.52 | `db-setup` concreta que npm hace falta para instalar el driver `pg` (`tools/db-setup/README.md` §«Requisitos», l.51) |
| **JDK** | **21 (LTS)** | `README.md` l.53; `db-setup` l.53 | El README anota: «el equipo trabaja hoy con JDK 17; el backend requiere 21». `db-setup` añade: «JDK 21 para el paso 3 (Maven lo necesita). El script avisa si detecta otro JDK» |
| **PostgreSQL** | **18** en local | `README.md` l.54 | `db-setup` matiza: «el backend documenta 18; 13+ funciona» (l.52). Divergencia declarada en §8 |
| **Git** | sin versión mínima declarada | `README.md` l.55 | La fuente solo lo nombra |
| **Maven** | No se instala como herramienta: se usa el wrapper del repo (`mvnw` / `mvnw.cmd`) | `README.md` §«0» l.76 y §«2» l.141; `db-setup` l.17 | **Instalación de Maven como herramienta: No consta en el README** |
| **Credencial del superusuario de PostgreSQL** | — | `db-setup` §«Requisitos» l.54–55; tabla «Otra máquina» l.135 | Necesaria solo para los pasos 1 y 4 del script: es el único usuario que puede crear rol y bases. El valor lo pone cada máquina y **no se transcribe** |

### 1.2 Comprobación previa

Antes de empezar, verifica en tu máquina:

- [ ] **Node.js 20+ y npm** disponibles en el `PATH` (`README.md` l.52).
- [ ] **Git** instalado, para clonar el repositorio (`README.md` l.55).
- [ ] **PostgreSQL corriendo** y accesible; el backend lo espera en `:5432` (`README.md` l.135) y el script admite otro puerto vía `PGPORT` (`db-setup` l.52 y l.136).
- [ ] **JDK 21** instalado y `JAVA_HOME` apuntándolo (`README.md` l.135).
- [ ] **Credencial del superusuario** de *tu* PostgreSQL a mano para escribirla en `tools/db-setup/.env` (`db-setup` l.54–55, l.135). No se documenta su valor.
- [ ] Permiso para crear rol y bases en esa instancia: el paso 1 del script crea/actualiza el rol `servitec` y las bases `servitec` y `servitec_test` (`db-setup` §«Qué hace», l.15).

---

## 2. Obtención de la versión auditada

Esta guía está fijada al commit que identifica **D-36**; **no** describe la punta móvil de una rama. Los comandos son la comprobación 2 de D-36 §5:

```bash
git clone https://github.com/DevJuanP/SERVITEC-Monorepo.git
cd SERVITEC-Monorepo
git checkout 824491c8c928f526c32a1a9c910139a267b8b7b9
git rev-parse HEAD
```

> **Fuente:** D-36 §5, comprobación 2 (clonación, checkout del SHA y `git rev-parse HEAD`); URL de clonación de la tabla inicial de D-36. Alternativa admitida por esa misma comprobación: `git checkout feat/paul-cambios` y verificar después el SHA.

El último comando **debe devolver exactamente** `824491c8c928f526c32a1a9c910139a267b8b7b9`.

> **Si el HEAD clonado difiere del auditado:** detente y contrasta con D-36 §5. La identidad del artefacto no coincide y este documento queda desactualizado; **no** «actualices» la guía a otro commit por tu cuenta.

---

## 3. Configuración

### 3.1 Variables de entorno

**Origen de verdad local.** El único archivo que se edita a mano es `tools/db-setup/.env`: «si editas a mano el `.env` de la raíz o los `dev-env.*`, el siguiente `npm run setup` los sobrescribe: **el origen de verdad es `tools/db-setup/.env`**» (`db-setup` §«Otra máquina», l.149–150). A partir de ahí, el script genera el `.env` de la raíz, `apps/front/.env`, `apps/admin/.env`, `dev-env.ps1` y `dev-env.sh` (`db-setup` §«Archivos que genera», l.106–114).

Dos precisiones de la fuente:

- La API importa automáticamente el `.env` de la raíz como propiedades de desarrollo (`spring.config.import`, `README.md` l.119–122); en Render/Docker se usan las variables de entorno del servicio y el archivo es opcional.
- **Spring Boot no lee el `.env` de la raíz**: por eso hay que cargar `dev-env.ps1` en la terminal antes de arrancar la API (`db-setup` l.123–124).

**Tabla 3.1 — Variables con defecto público** (puertos y URLs; los defectos provienen de `application.yml`, `vite.config.js` y los README).

| Variable | Para qué | Dónde se define | Defecto público (si consta y no es secreto) |
| --- | --- | --- | --- |
| `SERVER_PORT` | Puerto HTTP de la API | `.env` raíz y `dev-env.*` (generados desde `API_PORT`) | `8080` (`application.yml` l.51; `README.md` l.95 y nota l.110–116) |
| `VITE_PORT` | Puerto del dev server de cada front | `apps/front/.env` y `apps/admin/.env` (generados desde `FRONT_PORT`/`ADMIN_PORT`) | `5173` (front) y `5174` (admin) (`apps/front/vite.config.js` l.18; `apps/admin/vite.config.js` l.13) |
| `VITE_API_URL` | URL de la API que consumen los fronts | `.env` raíz y `.env` de cada front | `http://localhost:8080` (`README.md` l.96) |
| `VITE_ADMIN_URL` | URL del panel que enlaza el front público | `.env` raíz y `apps/front/.env` | `http://localhost:5174` (`README.md` l.97) |
| `CORS_ALLOWED_ORIGINS` | Orígenes que el backend admite | `.env` raíz y `dev-env.*` | `http://localhost:5173,http://localhost:5174` (`README.md` l.107; `application.yml` l.48) |
| `API_PORT`, `FRONT_PORT`, `ADMIN_PORT` | Puertos de entrada del script que se propagan a `SERVER_PORT`, `VITE_PORT` y a las URLs/CORS | `tools/db-setup/.env` | `8080` / `5173` / `5174` (`db-setup` §«Puertos: un solo lugar», l.20–36) |
| `PGHOST` | Host de PostgreSQL para el script | `tools/db-setup/.env` | `localhost` (`db-setup` l.137) |
| `PGPORT` | Puerto de PostgreSQL para el script | `tools/db-setup/.env` | `5432` (`db-setup` l.136) |
| `SPRING_DATASOURCE_URL` | URL JDBC del backend | `.env` raíz y `dev-env.*` | Patrón `jdbc:postgresql://localhost:5432/servitec` — sin credenciales (`application.yml` l.13; `README.md` l.101) |
| `DB_HOST`, `DB_PORT`, `DB_NAME` | Host, puerto y nombre de la BD cuando no existe `SPRING_DATASOURCE_URL` | Entorno del servicio en Render; si no, defectos de `application.yml` | `localhost` / `5432` / `servitec` (`application.yml` l.13) |
| `SPRING_FLYWAY_LOCATIONS` | Ruta de las migraciones que aplica Flyway | Entorno del servicio en Render (definido en el `Dockerfile`); en local, `dev-env.*` | `filesystem:/app/db/migrations` en Render/Docker (`README.md` l.215; `apps/api/Dockerfile` l.21); en local, `filesystem:../../db/migrations` (`application.yml` l.22) |
| `CHAT_PROVIDER` | Proveedor del asistente de IA | `.env` / entorno del servicio | Acepta `gemini`, `deepseek`, `local` o `watson` (`README.md` l.233); por defecto `gemini` (`application.yml` l.28) |
| `DEEPSEEK_MODEL` | Modelo a usar si el proveedor es DeepSeek | `.env` / entorno del servicio | `deepseek-chat` (`README.md` l.240) |
| `DEEPSEEK_URL` | Endpoint de DeepSeek | `.env` / entorno del servicio | `https://api.deepseek.com/chat/completions` (`README.md` l.241) |

**Tabla 3.2 — Variables sin valor en esta guía.** Su contenido depende de tu máquina o del servicio; se definen en tu `.env` local o como secreto en Render, y **no se documentan aquí**.

| Variable | Para qué | Dónde se define | Defecto |
| --- | --- | --- | --- |
| `SPRING_DATASOURCE_USERNAME` | Usuario de la BD para el backend | `.env` raíz / `dev-env.*` (lo escribe `npm run setup`); en Render, desde `servitec-db` (`DB_USER`) | **Definir en tu `.env` / secreto del servicio** |
| `SPRING_DATASOURCE_PASSWORD` | Contraseña de ese usuario | `.env` raíz / `dev-env.*` (lo escribe `npm run setup`); en Render, desde `servitec-db` (`DB_PASSWORD`) | **Definir en tu `.env` / secreto del servicio** |
| `JWT_SECRET` | Firma de los JWT (HS256) | `.env` raíz / `dev-env.*`; en Render **lo genera el blueprint** (`generateValue`) | **Definir en tu `.env` / generado por Render** |
| `DB_USER`, `DB_PASSWORD` | Credenciales de la BD inyectadas por Render | `.env` del servicio en Render (propiedades de `servitec-db`) | **Secreto del servicio** |
| `GEMINI_API_KEY` | API key del proveedor Gemini | Se escribe en el dashboard de Render, servicio `servitec-api`, como secreto (`sync: false`) | **Secreto del servicio** |
| `DEEPSEEK_API_KEY` | API key de DeepSeek, si se cambia de proveedor | `.env` / entorno del servicio | **Secreto del servicio** |
| `PGSUPERPASSWORD` | Contraseña del superusuario de PostgreSQL de tu máquina | `tools/db-setup/.env` | **Obligatoria** para los pasos 1 y 4 del script (`db-setup` l.135) |
| `APP_DB_PASSWORD` | Contraseña que tendrá el rol `servitec` (el script la aplica con `ALTER ROLE`) | `tools/db-setup/.env` | **Definir en tu `.env`** (`db-setup` l.138) |

> `JAVA_HOME` **no** es una variable del `.env`: es una variable de la terminal, se fija en el bloque de arranque del §4.1.

### 3.2 Base de datos y migraciones Flyway

#### Camino automatizado (recomendado)

`tools/db-setup` deja PostgreSQL listo en un solo comando. Los cuatro pasos que declara (`db-setup` §«Qué hace», l.13–18):

| Paso | Acción | Herramienta |
| --- | --- | --- |
| 1 | Crea/actualiza el rol `servitec` y las bases `servitec` + `servitec_test` | `pg` (TCP) |
| 2 | Genera `.env` de la raíz, `apps/front/.env`, `apps/admin/.env`, `dev-env.ps1`, `dev-env.sh` | Node (`fs`) |
| 3 | Aplica las migraciones (`V1`–`V4` + repetibles `R__01`–`R__04`) | `apps/api/mvnw flyway:migrate` |
| 4 | Verifica historial de Flyway y volumen de la semilla | `pg` (TCP) |

Comandos (PowerShell):

```powershell
copy tools\db-setup\.env.example tools\db-setup\.env   # y edita la contraseña del superusuario
cd tools\db-setup
npm install
npm run setup
```

> **Fuente:** `README.md` §«0. Camino automatizado» l.64–69; `tools/db-setup/README.md` §«Uso» l.59–68. El script «no necesita `psql`» y se conecta por TCP (l.40–41); es idempotente (l.47).

Comandos disponibles (`db-setup` §«Comandos», l.78–84):

| Comando | Qué hace |
| --- | --- |
| `npm run setup` | Flujo completo: rol + bases + `.env` + migraciones + verificación |
| `npm run db:create` | Solo el rol y las bases |
| `npm run db:migrate` | Solo las migraciones Flyway |
| `npm run db:verify` | Solo verifica el estado actual |
| `npm run db:reset` | Elimina y recrea las bases (**borra todos los datos**) |

> **`npm run db:reset` borra todos los datos.** La propia fuente lo advierte dos veces (tabla de comandos l.84 y opción `--reset` l.94). Úsalo solo en desarrollo.

Opciones (`db-setup` §«Opciones», l.88–104):

| Opción | Efecto |
| --- | --- |
| `--only-create` | Solo crea el rol y las bases (no migra ni verifica) |
| `--skip-create` | No crea rol/bases (útil sin superusuario) |
| `--skip-migrate` | No aplica las migraciones Flyway |
| `--skip-env-files` | No regenera `.env` ni `dev-env.ps1` / `dev-env.sh` |
| `--verify` | Solo verifica el estado actual |
| `--reset` | Elimina y recrea las bases (requiere `--yes`) |
| `--yes` | Confirma `--reset` sin preguntar |
| `--help` | Ayuda |

Para pasar opciones a través de npm se usa `--` (`db-setup` l.99–104):

```powershell
npm run setup -- --skip-create      # ya tengo rol y bases creados a mano
npm run setup -- --reset --yes      # reconstruir todo desde cero
```

**Las migraciones siempre pasan por Flyway.** El script no ejecuta los `.sql` por su cuenta: si lo hiciera, la tabla de historial quedaría vacía y la API fallaría al arrancar con `Found non-empty schema but no schema history table` (`db-setup` l.42–47). No apliques los archivos de `db/migrations` a mano. El inventario es `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql` y `R__04_seed_citas.sql` (solo nombres; también en D-30 §3.2). El porqué del plugin: `apps/api/pom.xml` declara `flyway-maven-plugin` sin enlazarlo a ninguna fase, lo que permite migrar sin arrancar la API (`db-setup` §«Por qué Flyway y no el SQL directo», l.234–241).

#### Camino manual

El alcance real de lo documentado es limitado:

- Crear el rol y las bases **a mano** solo consta remitido a `docs/specs/07-install-guide.md` (`db-setup` l.170). **Ese archivo no existe en el checkout auditado** (D-36 §7), de modo que el **procedimiento manual completo: No consta**.
- Sí constan los comandos que se ejecutan **después** de haber creado rol y bases de esa forma: `db:migrate` y `db:verify`, con `PGSUPERPASSWORD` vacío (`db-setup` §«Si no tienes la contraseña del superusuario», l.168–176):

```bash
npm run db:migrate   # esquema + semilla
npm run db:verify
```

> **Fuente:** `tools/db-setup/README.md` l.168–176. No se redacta aquí el procedimiento manual de creación de rol/bases porque la fuente no lo contiene: se declara «No consta» (§8).

### 3.3 Puertos y URLs por defecto

| Servicio | URL por defecto | Variable que la define | Fuente |
| --- | --- | --- | --- |
| Backend API | `http://localhost:8080` | `SERVER_PORT` | `README.md` §«5. URLs finales» l.182; **contraste monorepo**: `application.yml` l.51 |
| Front público | `http://localhost:5173` | `VITE_PORT` (`apps/front`) + `VITE_API_URL` | `README.md` l.183; **contraste monorepo**: `apps/front/vite.config.js` l.18 |
| Panel de administración | `http://localhost:5174` | `VITE_PORT` (`apps/admin`) + `VITE_ADMIN_URL` | `README.md` l.184; **contraste monorepo**: `apps/admin/vite.config.js` l.13 |
| CORS del backend | `5173` y `5174` | `CORS_ALLOWED_ORIGINS` | `README.md` l.185 |
| PostgreSQL (JDBC) | `localhost:5432` | `SPRING_DATASOURCE_URL` / `DB_HOST` + `DB_PORT` | **contraste monorepo**: `application.yml` l.13; `db-setup` l.136–137 |

Ningún puerto está escrito en el código: el backend lee `SERVER_PORT` y `CORS_ALLOWED_ORIGINS`, y cada front lee su `VITE_PORT` (`README.md` l.110–116). Arquitectura, vistas y el contraste completo: **D-30** ([`D-30-arquitectura-monorepo.md`](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md), §§3–4).

---

## 4. Arranque local

Orden: primero la base de datos (§3.2), después la API y, con la API disponible, los dos fronts. Variante compacta que la fuente imprime al terminar el setup (`db-setup` §«Después del setup», l.197–202):

```powershell
. .\dev-env.ps1                            # carga los puertos y las credenciales
cd apps/api; .\mvnw.cmd spring-boot:run    # API en $SERVER_PORT (por defecto 8080)
cd apps/front; npm run dev                 # front en su VITE_PORT (5173 por defecto)
cd apps/admin; npm run dev                 # panel en su VITE_PORT (5174 por defecto)
```

> **Fuente:** `tools/db-setup/README.md` §«Después del setup» l.197–202. Cada comando se ejecuta desde la raíz del repo; `dev-env.ps1` hay que cargarlo en **cada** terminal nueva (`db-setup` l.123–124). Los bloques siguientes detallan cada aplicación.

### 4.1 Backend (`apps/api`)

Camino recomendado, justo después de `npm run setup` (`README.md` §«0», l.73–77):

```powershell
. .\dev-env.ps1                          # desde la raíz del repo
cd apps/api
.\mvnw.cmd spring-boot:run
```

Variante de la fuente que fija `JAVA_HOME` explícitamente (`README.md` §«2», l.138–142):

```powershell
$env:JAVA_HOME = "C:\Program Files\Java\jdk-21"
cd apps/api
.\mvnw.cmd spring-boot:run   # aplica Flyway de db/migrations
```

> La ruta `C:\Program Files\Java\jdk-21` es un **ejemplo de la fuente**: ajústala a la instalación de JDK 21 de tu máquina. El backend requiere JDK 21 y PostgreSQL corriendo (`README.md` l.135); el puerto sale de `SERVER_PORT` (por defecto `8080`).

Si el puerto está ocupado, no se toca el código (`README.md` l.144–148):

```powershell
$env:SERVER_PORT = "8092"    # y ajusta VITE_API_URL de los fronts al mismo valor
```

### 4.2 Front público (`apps/front`)

```powershell
cd apps/front
copy .env.example .env   # si aún no lo hiciste
npm install              # solo la primera vez
npm run dev              # http://localhost:5173
```

> **Fuente:** `README.md` §«3. Levantar el front público», l.160–165. Puerto `VITE_PORT` (por defecto 5173). Si `tools/db-setup` ya generó el `.env`, la copia no es necesaria.

### 4.3 Panel de administración (`apps/admin`)

```powershell
cd apps/admin
copy .env.example .env
npm install
npm run dev              # http://localhost:5174
```

> **Fuente:** `README.md` §«4. Panel de administración», l.171–176. Apunta a la misma API (`VITE_API_URL`) y usa el puerto `VITE_PORT` (por defecto 5174).

### 4.4 Pruebas del backend (opcional)

Las pruebas usan la base `servitec_test`, no la de desarrollo. **Con `dev-env.ps1` cargado hay que reasignar la URL antes de lanzarlas**, porque ese script exporta la conexión a `servitec` (`README.md` l.150–155; `db-setup` l.204–212):

```powershell
$env:SPRING_DATASOURCE_URL = "jdbc:postgresql://localhost:5432/servitec_test"
.\mvnw.cmd test
```

> **Fuente:** `README.md` §«2» l.153–155 y `tools/db-setup/README.md` §«Después del setup» l.209–212. Si la ejecución se hace desde la raíz del repo, entra antes en `apps/api`.

---

## 5. Verificación de la instalación

Checklist mínimo: que la base quedó migrada, que las tres aplicaciones responden en sus URLs y que la API sirve el catálogo. Cada punto se describe **solo** con lo que declaran las fuentes citadas.

- [ ] **Base de datos migrada.** Ejecutar `npm run db:verify` («solo verifica el estado actual», `db-setup` l.83). Ese paso comprueba el historial de Flyway y el volumen de la semilla (`db-setup` §«Qué hace», l.18).
- [ ] **API arriba.** Debe responder en `http://localhost:8080` (`README.md` l.182). La fuente no documenta una página de bienvenida en la raíz de la API: la comprobación concreta que sí declara es el punto siguiente.
- [ ] **Catálogo servido.** `GET /api/productos` es una ruta **pública** y **paginada**, con filtros `categoria` y `subcategoria` (**D-34** §2 y §3, filas 4 y §5.2). Es la misma ruta que el blueprint usa como `healthCheckPath` de la API en Render (`render.yaml` l.24).
- [ ] **Front público arriba.** Abrir `http://localhost:5173` (`README.md` l.183).
- [ ] **Panel de administración arriba.** Abrir `http://localhost:5174` (`README.md` l.184).
- [ ] **CORS coherente.** Los orígenes de ambos fronts deben estar en `CORS_ALLOWED_ORIGINS` (`README.md` l.185); `tools/db-setup` los genera junto con los puertos (`db-setup` l.20–36).

Alcance de la verificación: aquí solo se nombra `GET /api/productos`. Las **29 operaciones** del contrato, sus roles y sus formatos de error están en **D-34** ([`D-34-especificacion-api-rest.md`](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md), §§1–3) y no se duplican en esta guía. Un endpoint local de salud o `actuator`: **No consta** (§8).

---

## 6. Despliegue en Render

El monorepo se despliega como **4 recursos independientes** definidos en `render.yaml` (`README.md` §«Despliegue en Render», l.187–197). No se pueden juntar los tres fronts y la API en un solo servicio: son procesos distintos y Render asigna una URL a cada uno.

### 6.1 Recursos del blueprint

| Recurso | Tipo | Carpeta | Qué hace |
| --- | --- | --- | --- |
| `servitec-api` | Web Service (Docker) | `apps/api` | Spring Boot; aplica Flyway y expone `/api/**` |
| `servitec-front` | Static Site | `apps/front` | React público (Vite) |
| `servitec-admin` | Static Site | `apps/admin` | Panel de administración (Vite) |
| `servitec-db` | PostgreSQL | — | Base de datos gestionada |

> **Fuente:** `README.md` l.192–197; `render.yaml` (§`databases` y §`services`: `type`, `runtime`, `rootDir`, `dockerContext`, `dockerfilePath`). Solo nombres, tipos y carpetas: no se reproducen URLs asignadas.

### 6.2 Pasos

1. `Render Dashboard → New → Blueprint` → conecta el repo y la rama (`main` o `feat/paul-cambios`). Render lee `render.yaml` y crea todo (`README.md` l.204–205).
2. En el servicio `servitec-api` → **Environment**, escribe `GEMINI_API_KEY`; queda como secreto y no se versiona (`README.md` l.206–207).
3. Cuando termine el primer deploy, **copia las URLs reales que asigna Render en tu despliegue** y ajústalas (`README.md` l.208–213):
   - `CORS_ALLOWED_ORIGINS` de la API = URL del front + URL del admin.
   - `VITE_API_URL` de ambos fronts = URL de la API (y `VITE_ADMIN_URL` del front = URL del admin).
   - Vite incrusta `VITE_*` **en tiempo de build**: tras cambiarlas hay que **redeployar** los static sites (`Manual Deploy → Clear build cache & deploy`).
4. Las migraciones se aplican solas al arrancar la API (`SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations`, definido en el `Dockerfile`); las semillas crean el usuario de administración (`README.md` l.214–216).

> Las URLs de los servicios son las que Render asigna a **tu** despliegue; esta guía no transcribe ninguna.

### 6.3 Variables que inyecta el blueprint

Solo nombres y origen (`README.md` §«Variables que inyecta el blueprint», l.218–229; claves de `render.yaml`):

| Variable | Origen |
| --- | --- |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | Propiedades de `servitec-db` |
| `JWT_SECRET` | **Generado por Render** (`generateValue`) |
| `GEMINI_API_KEY` | Se pide en el dashboard (`sync: false`) |
| `CORS_ALLOWED_ORIGINS` | Valor fijo; actualizar con las URLs reales |
| `VITE_API_URL`, `VITE_ADMIN_URL` | Valor fijo; actualizar con las URLs reales |
| `NODE_VERSION` | Fijado en `render.yaml` para los dos static sites (por contraste con el requisito del README; ver §8) |

`application.yml` arma el `jdbc:postgresql://...` con `DB_*` cuando no existe `SPRING_DATASOURCE_URL`, así que en local todo sigue funcionando igual (`README.md` l.228–229).

**Estado actual de las bases:** el despliegue no recrea el esquema local; aplica las migraciones al arrancar la API, y `db-setup` no se ejecuta en Render (su ámbito es la máquina del desarrollador).

### 6.4 Limitaciones del plan gratuito

Tal como las declara el README (`README.md` §«Limitaciones del plan gratuito», l.246–251):

- El Web Service **se suspende por inactividad** (~50 s de arranque en frío).
- PostgreSQL gratuito **caduca a los 30 días** y no tiene backups: sirve para la demo académica, no para producción.
- El disco es efímero: no guardes archivos subidos en el contenedor.

### Nota de rama

El README admite desplegar `main` **o** `feat/paul-cambios` (l.204–205). Esta guía está fijada a `feat/paul-cambios` @ `824491c8c928f526c32a1a9c910139a267b8b7b9` según **D-36**; desplegar otra rama queda **fuera de lo auditado** aquí.

---

## 7. Solución de problemas

Las siete filas siguientes se transcriben de `tools/db-setup/README.md` §«Problemas frecuentes» (l.243–253). Las dos últimas se derivan directamente de un prerrequisito documentado y así se etiquetan.

| Síntoma | Causa probable | Solución | Fuente / tipo |
| --- | --- | --- | --- |
| `No hay respuesta de PostgreSQL en localhost:5432` | El servicio no está corriendo o el puerto es otro (`PGPORT`). En Windows: servicios `postgresql-x64-*` | Arranca el servicio o ajusta `PGPORT` en `tools/db-setup/.env` | `db-setup` l.247 (transcrita) |
| `Autenticación fallida para el usuario "postgres"` | `PGSUPERPASSWORD` incorrecta en `tools/db-setup/.env` | Corrige esa variable con la contraseña de superusuario de tu máquina | `db-setup` l.248 (transcrita) |
| `El usuario "..." no puede crear roles ni bases` | No es superusuario | Usa `postgres`, o crea rol/bases a mano y corre `npm run db:migrate` | `db-setup` l.249 (transcrita) |
| `Falta configurar PGSUPERPASSWORD, APP_DB_PASSWORD` | Copiaste `.env.example` pero no editaste `tools/db-setup/.env` | Edita ese archivo (el único que se toca a mano) | `db-setup` l.250 (transcrita) |
| Flyway falla con error de conexión | El rol de la app no puede conectarse | Verifica con `npm run db:verify` (usa el usuario de la app) | `db-setup` l.251 (transcrita) |
| Las pruebas (`mvnw test`) tocan tu base de desarrollo | `dev-env.ps1` exporta `SPRING_DATASOURCE_URL` apuntando a `servitec` | Reasígnala a `servitec_test` antes de `mvnw test` (ver §4.4) | `db-setup` l.252 (transcrita) |
| `Flyway terminó con código 1` y `validate` | Alguien editó un `V*.sql` ya aplicado | Reconstruye con `npm run db:reset` (en desarrollo) | `db-setup` l.253 (transcrita) |
| Un front no arranca porque su puerto está ocupado | El puerto `VITE_PORT` (5173 / 5174) está en uso; `strictPort` hace **fallar** en vez de saltar a otro puerto | Edita solo `FRONT_PORT`/`ADMIN_PORT` en `tools/db-setup/.env` y vuelve a ejecutar `npm run setup`; se regeneran `dev-env`, los `.env` de los fronts y el CORS | `README.md` l.144–148 + `db-setup` l.30–33 + `apps/*/vite.config.js` l.19–20 — derivado directo del prerrequisito documentado |
| El backend no arranca o el script avisa de «otro JDK» | `JAVA_HOME` apunta a un JDK distinto de 21, o no está definido | Fija `JAVA_HOME` al JDK 21 antes de `mvnw.cmd spring-boot:run`; el script avisa si detecta otro JDK | `README.md` l.53 y l.135–139 + `db-setup` l.53 — derivado directo del prerrequisito documentado |

No se documentan otros problemas: el README raíz no trae una sección de troubleshooting propia y aquí no se inventan fallos del sistema.

---

## 8. Divergencias, ausencias y «No consta»

**Divergencias (atribuidas por fuente, sin reconciliar):**

| # | Punto | Lo que dice cada fuente |
| --- | --- | --- |
| D1 | Versión de Java | `README.md` exige **JDK 21** y anota que el equipo usa JDK 17 (l.53); la infografía del capítulo 4 dice «Java 17+» — divergencia ya declarada en **D-30 §8.3-D1**. No se reconcilian |
| D2 | PostgreSQL | `README.md` exige **18** (l.54); `db-setup` dice «el backend documenta 18; 13+ funciona» (l.52) |
| D3 | Node | `README.md` pide **20+ (recomendado 24)** (l.52); `render.yaml` fija `NODE_VERSION` en **22.12.0** para los static sites. No se mezclan: el primer dato es el requisito local, el segundo la configuración de despliegue |

**Ausencias:**

- **`docs/specs/07-install-guide.md`: No consta.** El README lo lista como «Guía de instalación» (l.263) y `db-setup` remite a él para crear rol/bases a mano (l.170), pero el archivo **no existe** en el checkout auditado (verificado en D-36 §7 y su manifiesto §5.2). En consecuencia, el **procedimiento manual completo de creación de rol y bases: No consta**; solo constan los comandos `db:migrate`/`db:verify` posteriores.
- **Endpoint local de salud / `actuator`: No consta.** El único health check documentado es `healthCheckPath: /api/productos` de `render.yaml` (l.24), y esa ruta se usa en §5 como verificación del catálogo.
- **Sistemas operativos soportados: No consta.** Solo constan ejemplos PowerShell y la variante bash de `dev-env.sh` (`db-setup` l.106–114, l.152–162).
- **Licencia: No consta** (D-36 §7).
- **Desinstalación: No consta** en las fuentes ni en el contenido JSON del entregable; no se inventan pasos.
- **Instalación de Maven como herramienta: No consta**; se usa el wrapper del repo.
- **Contraseña de la semilla de desarrollo:** existe en `db-setup` §«Después del setup» (l.214) y **no se transcribe** en este documento; se remite a esa sección en el clon del lector.

---

## 9. Trazabilidad y referencias

### 9.1 Pieza de la guía → fuente exacta

| Pieza | Fuente exacta |
| --- | --- |
| Identificación (repositorio, rama, HEAD, URL del árbol) | **D-36** tabla inicial; §5 |
| Clonación y fijación del commit | **D-36** §5, comprobación 2 |
| Requisitos y versiones (§1.1) | `README.md` §«Requisitos previos» l.50–55 y §«Stack» l.28–38; `db-setup` §«Requisitos» l.49–55 |
| Variables de entorno y su origen (§3.1) | `README.md` §«1» l.82–131, nota de puertos l.110–116 y tabla del blueprint l.218–229; `db-setup` §«Puertos» l.20–36 y §«Otra máquina» l.131–150; `application.yml` (13, 22, 28, 36, 48, 51) y `vite.config.js` (18 / 13) |
| Base de datos y Flyway (§3.2) | `db-setup` §«Qué hace» l.11–18, §«Uso» l.57–68, §«Comandos» l.76–84, §«Opciones» l.86–104, §«Detalles de diseño» l.38–47, §«Por qué Flyway» l.234–241; `README.md` l.45 y l.59–80 |
| Puertos y URLs por defecto (§3.3) | `README.md` §«5» l.178–185; **D-30** tabla 4.1; contraste en `application.yml` l.13/51 y `vite.config.js` l.18/13 |
| Arranque local (§4) | `README.md` §«0» l.59–80, §«2» l.133–156, §«3» l.158–165, §«4» l.167–176; `db-setup` §«Después del setup» l.195–212 |
| Verificación (§5) | `db-setup` paso 4 (l.18) y `npm run db:verify` (l.83); tabla de URLs del README (l.178–185); `render.yaml` `healthCheckPath` (l.24); **D-34** §§2–3 |
| Despliegue en Render (§6) | `README.md` §«Despliegue en Render» l.187–251; `render.yaml` (nombres, tipos, carpetas, `healthCheckPath`, política de cada variable) |
| Solución de problemas (§7) | `db-setup` §«Problemas frecuentes» l.243–253; puerto ocupado: `README.md` l.144–148 y `db-setup` l.30–33; JDK/`JAVA_HOME`: `README.md` l.53 y l.135–139 y `db-setup` l.53 |
| Matriz completa y método | [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md) |

### 9.2 Referencias del proyecto

- `README.md` del monorepo (`SERVITEC-Monorepo`, `feat/paul-cambios` @ `824491c…`) — fuente principal.
- `tools/db-setup/README.md` del monorepo — fuente del flujo de base de datos.
- `render.yaml` del monorepo — blueprint de despliegue (**citado por nombres**, sin URLs ni valores).
- **D-30** — [`D-30-arquitectura-monorepo.md`](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md): arquitectura, vistas, puertos (tabla 4.1) y despliegue (4.2).
- **D-34** — [`D-34-especificacion-api-rest.md`](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md): las 29 operaciones del contrato REST.
- **D-36** — [`D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md): identificación trazable (URL, rama, SHA).
- [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md): manifiesto de este entregable.

### 9.3 Marco de formato (no describe el sistema)

Las siguientes fuentes se consultaron para **justificar la forma** de la guía; no describen SERVITEC y de ellas no se toma ningún dato técnico del proyecto:

- indoc.pro — *Write a great installation guide for a software application* — <https://indoc.pro/documentation-types/installation-guide> (introducción versionada, requisitos con versiones exactas, pasos copiables como texto, configuración con valores esperados, checklist post-instalación, troubleshooting).
- Document360 — *Software Installation Guide: Best Practices and Examples* — <https://document360.com/blog/installation-guide/> (visión general → requisitos → pasos numerados → configuración → verificación → troubleshooting).
- Wiggins, A. — *Store config in the environment* (The Twelve-Factor App, factor III) — <https://12factor.net/config> (configuración por variables de entorno, separada del código).
- Vite — *Env Variables and Modes* — <https://vite.dev/guide/env-and-mode> (solo `VITE_*` llega al cliente y se incrusta en build; no debe contener secretos).
- Spring Boot — *System Requirements* — <https://docs.spring.io/spring-boot/system-requirements.html> (contraste genérico del framework; **no** sustituye el requisito de JDK 21 del proyecto, que fija la fuente del monorepo).
