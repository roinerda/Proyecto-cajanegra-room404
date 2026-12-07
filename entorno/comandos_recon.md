# Cheatsheet de comandos — Reconocimiento de Room 404

> Comandos listos para copiar/pegar desde Kali (o tu Linux de ataque) contra **Room 404**.
> Objetivo: `https://room404.iti922.tusandbox.com` · IP: `192.168.56.80`
>
> Guardá las salidas en `evidencias/tool_outputs/` y anotá cada prueba en `bitacora/lab_notebook.md`
> (incluidas las que no encuentren nada: eso es evidencia de caja negra).

---

## 0. Variables (pegá esto primero)

```bash
TARGET="room404.iti922.tusandbox.com"
URL="https://$TARGET"
mkdir -p ~/room404_out            # carpeta temporal para salidas
```

## 1. Conectividad y TLS

```bash
ping -c 3 192.168.56.80
curl -sI "$URL"                               # cabeceras de respuesta
openssl s_client -connect $TARGET:443 -servername $TARGET </dev/null 2>/dev/null | openssl x509 -noout -issuer -subject -dates
```

## 2. Fingerprinting tecnológico (WSTG-INFO)

```bash
whatweb -a 3 "$URL" | tee ~/room404_out/whatweb.txt
curl -s "$URL" -D - -o /dev/null              # ver todas las cabeceras (Server, X-Powered-By, cookies)
nmap -Pn -sV -p 443 --script http-headers,http-title $TARGET -oN ~/room404_out/nmap_443.txt
```

> Anotá: servidor web, lenguaje/framework, tipo de cookie de sesión (¿`Set-Cookie`? ¿JWT?),
> cabeceras de seguridad ausentes (CSP, HSTS, X-Frame-Options).

## 3. Archivos y rutas expuestas (WSTG-CONF)

```bash
# Archivos comunes
for f in robots.txt sitemap.xml .git/HEAD .env backup.zip README.md; do
  echo "== /$f =="; curl -s -o /dev/null -w "%{http_code}\n" "$URL/$f";
done

# Fuzzing de directorios con ffuf (ajustá la wordlist a tu Kali)
ffuf -u "$URL/FUZZ" -w /usr/share/wordlists/dirb/common.txt -mc 200,204,301,302,307,401,403 \
  -o ~/room404_out/ffuf_dirs.json

# Alternativa con gobuster
gobuster dir -u "$URL" -w /usr/share/wordlists/dirb/common.txt -k -o ~/room404_out/gobuster.txt
```

## 4. Mapeo de endpoints de la app (hotel de reservas)

> Navegá la app con Burp/ZAP abierto para capturar el sitemap real. Buscá especialmente:

- Registro / login / recuperación de contraseña
- Listado y detalle de habitaciones
- Crear / ver / modificar / cancelar **reserva** (fijate en IDs tipo `?id=`, `/booking/123`)
- Perfil de usuario / datos personales
- Panel de administración (`/admin`, `/dashboard`)
- Endpoints de API (`/api/...`)

```bash
# Buscar endpoints de API en el JS del front
curl -s "$URL" | grep -oE '/(api|v1|v2)/[a-zA-Z0-9_/-]+' | sort -u
```

## 5. Escaneo de configuraciones inseguras (apoyo, verificar a mano)

```bash
nikto -h "$URL" -o ~/room404_out/nikto.txt
```

## 6. Análisis del token de sesión / JWT (WSTG-SESS, WSTG-CRYP)

```bash
# Si la cookie o Authorization trae un JWT (empieza con eyJ...), analizalo:
jwt_tool "eyJ...PEGA_EL_TOKEN_AQUI..."
# Pruebas clásicas: algoritmo 'none', secreto débil, falta de verificación de firma.
```

---

## Recordatorio de alcance

- **Solo** `room404.iti922.tusandbox.com`. No tocar las otras 7 apps, el proxy, Docker, el SO ni la VM.
- **Nada de DoS** ni pruebas que dejen la app inutilizable a propósito.
- Toda post-explotación se queda **dentro del contenedor** de Room 404.
