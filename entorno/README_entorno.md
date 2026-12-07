# Entorno de pruebas — Cómo levantar la caja negra

> El **`Vagrantfile` y la caja (imagen ~2–3 GB) los entrega el profesor por el Campus Virtual.**
> Esta carpeta NO contiene esos archivos: son material del curso. Aquí está solo la guía para
> levantar y verificar el entorno en tu equipo.

---

## Requisitos del equipo anfitrión

| Requisito | Mínimo |
|---|---|
| VirtualBox | 7.0 o superior |
| Vagrant | 2.4 o superior |
| Memoria libre para la caja | 4 GB |
| Disco libre | 10 GB |
| Procesador | x86-64 (Intel o AMD) |

> ⚠️ Las Mac con Apple Silicon (M1–M4) **no** pueden ejecutar la caja en VirtualBox.
> Si un integrante tiene ese equipo, usen la máquina del otro integrante o una del laboratorio.

---

## Pasos para levantar la caja

1. Descargar el `Vagrantfile` que entregó el profesor en el Campus Virtual.
2. Colocarlo en una carpeta vacía **fuera de este repo** (la caja es muy pesada y no debe subirse a Git).
3. Desde esa carpeta, correr:

```bash
vagrant up
```

La primera vez descarga la caja (~2–3 GB). Levanta una máquina Debian con las 8 aplicaciones,
en la red host-only de VirtualBox con IP fija **192.168.56.80**.

### Comandos útiles

```bash
vagrant up                        # Levanta la caja
vagrant halt                      # La apaga
vagrant destroy -f && vagrant up  # La reconstruye desde cero (estado limpio para la defensa)
```

> La caja **no permite** `vagrant ssh` ni consola. Todo se hace por HTTP/HTTPS. Es parte del ejercicio.

---

## Si el navegador no resuelve el dominio

El DNS público ya resuelve `*.iti922.tusandbox.com` a `192.168.56.80`. Si tu router bloquea
respuestas DNS a IPs privadas, agregá las líneas del archivo [`hosts.txt`](hosts.txt) a:

- **Linux / macOS:** `/etc/hosts`
- **Windows:** `C:\Windows\System32\drivers\etc\hosts`

---

## Sistema atacante

- **Recomendado:** Kali Linux (en VirtualBox o instalado). Alternativa: Parrot OS o cualquier Linux con las herramientas.
- Si Kali es VM, agregarle un adaptador en la **misma red host-only** (`vboxnet0`, `192.168.56.0/24`) para alcanzar la caja.
- Configurar **Burp Suite o OWASP ZAP** como proxy interceptor + instalar su certificado CA en el navegador de pruebas.

---

## ✅ Checklist de verificación (antes de empezar las pruebas)

- [ ] La caja levantó y **Room 404** abre en el navegador con candado válido:
      `https://room404.iti922.tusandbox.com`
- [ ] El sistema atacante alcanza `192.168.56.80` (probar con `ping` o `curl`).
- [ ] Burp Suite o ZAP intercepta el tráfico HTTPS de Room 404.
- [ ] La bitácora (`bitacora/lab_notebook.md`) y el repositorio Git están creados. ✔️
