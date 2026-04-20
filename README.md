# Proyecto: Seguimiento de Rutinas de Gimnasio con Microservicios + Kubernetes (DOKS)

Este proyecto está diseñado para cumplir con una entrega académica basada en:
- Docker
- Kubernetes en DigitalOcean (DOKS)
- Helm
- GitHub Actions
- DigitalOcean Container Registry (DOCR)

## Arquitectura

El sistema se divide en 3 microservicios:

1. **auth-service**
   - Gestiona usuarios.
   - Endpoints principales:
     - `GET /users`
     - `GET /users/{id}`
     - `POST /users`

2. **routines-service**
   - Gestiona rutinas de entrenamiento.
   - Endpoints principales:
     - `GET /routines`
     - `GET /routines/{id}`
     - `GET /users/{user_id}/routines`
     - `POST /routines`

3. **progress-service**
   - Gestiona progreso semanal del usuario.
   - Endpoints principales:
     - `GET /progress`
     - `GET /progress/{id}`
     - `GET /users/{user_id}/progress`
     - `POST /progress`

Todos incluyen `GET /health` para validación de contenedores y Kubernetes.

---

## Estructura del proyecto

```text
.
├── auth-service/
├── routines-service/
├── progress-service/
├── docker-compose.yml
├── helm/
│   └── gym-routines/
├── k8s/
└── .github/
    └── workflows/
        └── deploy.yml
```

---

## Cómo correrlo localmente

### Requisitos
- Docker Desktop
- Git

### Paso 1. Levantar servicios localmente

```bash
docker compose up --build
```

### Paso 2. Probar endpoints

**Usuarios**
```bash
curl http://localhost:8001/health
curl http://localhost:8001/users
```

**Rutinas**
```bash
curl http://localhost:8002/health
curl http://localhost:8002/routines
```

**Progreso**
```bash
curl http://localhost:8003/health
curl http://localhost:8003/progress
```

---

## Cómo desplegar en DigitalOcean (DOKS)

## 1) Crear el clúster de Kubernetes
En DigitalOcean:
- Create -> Kubernetes
- Elige la región
- Elige un nodo básico para ahorrar costo
- Nombre sugerido: `gym-routines-cluster`

## 2) Crear el Container Registry
En DigitalOcean:
- Container Registry -> Create Registry
- Nombre sugerido: `gymregistry`

## 3) Integrar DOCR con DOKS
En el clúster:
- Settings
- DigitalOcean Container Registry Integration
- Selecciona tu registry y guárdalo

## 4) Subir tu proyecto a GitHub
Crea un repositorio y sube esta carpeta completa.

## 5) Crear token de DigitalOcean
Genera un Personal Access Token con permisos para Kubernetes y Registry.

## 6) Agregar secrets en GitHub
En tu repositorio de GitHub:
- Settings -> Secrets and variables -> Actions

Agrega estos secrets:
- `DIGITALOCEAN_ACCESS_TOKEN`
- `DOCR_REGISTRY_NAME`
- `DOKS_CLUSTER_NAME`

Ejemplo:
- `DOCR_REGISTRY_NAME = gymregistry`
- `DOKS_CLUSTER_NAME = gym-routines-cluster`

## 7) Hacer push a main
Cada vez que hagas push a `main`, GitHub Actions hará lo siguiente:
1. Construirá las 3 imágenes Docker
2. Las subirá a DigitalOcean Container Registry
3. Obtendrá acceso al clúster DOKS
4. Desplegará con Helm

---

## Despliegue manual opcional
Si quieres hacerlo manual antes del CI/CD:

### Login al registry
```bash
doctl auth init
doctl registry login
```

### Build y push
```bash
docker build -t registry.digitalocean.com/TU_REGISTRY/auth-service:latest ./auth-service
docker build -t registry.digitalocean.com/TU_REGISTRY/routines-service:latest ./routines-service
docker build -t registry.digitalocean.com/TU_REGISTRY/progress-service:latest ./progress-service

docker push registry.digitalocean.com/TU_REGISTRY/auth-service:latest
docker push registry.digitalocean.com/TU_REGISTRY/routines-service:latest
docker push registry.digitalocean.com/TU_REGISTRY/progress-service:latest
```

### Conectar kubectl al clúster
```bash
doctl kubernetes cluster kubeconfig save TU_CLUSTER
```

### Desplegar con Helm
```bash
helm upgrade --install gym-routines ./helm/gym-routines \
  --set registry=registry.digitalocean.com/TU_REGISTRY \
  --set imageTag=latest
```

---

## Cómo demostrar que funciona
Para tu evidencia o exposición puedes mostrar:

1. `docker compose up --build` funcionando localmente
2. `GET /health` en los 3 servicios
3. GitHub Actions ejecutándose correctamente
4. Imágenes subidas al Container Registry
5. Pods corriendo en Kubernetes con:

```bash
kubectl get pods -n gym-routines
kubectl get svc -n gym-routines
```

---

## Qué decir si te preguntan cómo interactúan
- `auth-service` administra usuarios.
- `routines-service` administra rutinas asociadas a usuarios.
- `progress-service` guarda el avance de cada usuario en una rutina.
- Docker permite contenerizar cada servicio por separado.
- DOCR almacena las imágenes.
- DOKS ejecuta los contenedores en Kubernetes.
- Helm simplifica el despliegue.
- GitHub Actions automatiza build, push y deploy.

---

## Nota importante
Este proyecto está hecho para que puedas entregar una base funcional hoy mismo. Es una versión mínima académica, simple y clara, ideal para que la expliques y la despliegues rápido.
