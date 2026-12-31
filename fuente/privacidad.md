# Política de privacidad de Revia

Última modificación: 31 de diciembre de 2026.

Esta política explica qué datos trata Revia, la app para revisar y diseñar interfaces en Android, Windows, Linux y macOS, y qué ocurre con ellos. Sigue el Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).

<section class="sum" markdown="1">
## De un vistazo

- **¿Tengo que crear una cuenta?** No. Revia no tiene cuentas propias.
- **¿Dónde están mis proyectos?** En tu dispositivo. El desarrollador no los recibe.
- **¿Hay publicidad?** No, y tus datos no se venden.
- **¿Qué recibe el desarrollador?** Lo que tú le escribas y, solo si los aceptas, informes de fallos. Además, si conectas GitHub, puede consultar allí qué cuentas han instalado la conexión de Revia.
- **¿Sale algo más del dispositivo?** Tus proyectos, solo si usas una función que lo necesita: GitHub, Nextcloud, Drime, la IA o los agentes de código. Van directamente de tu dispositivo al servicio que eliges.
- **¿Hay algo que se envíe sin que yo lo elija?** En Android, el componente de Google que lee el texto de las grabaciones de pantalla le envía datos técnicos de uso. No incluyen las imágenes ni el texto. Lo explica el apartado 4.
</section>

## 1. ¿Quién es el responsable del tratamiento?

| | |
|---|---|
| **Responsable** | Saúl Castellano Pacheco, desarrollador de Revia (cpsauldev) |
| **País** | España |
| **Correo para asuntos de privacidad** | [hello@cpsaul.com](mailto:hello@cpsaul.com) |

No hay un delegado de protección de datos, porque no es obligatorio en este caso.

El desarrollador es responsable de los datos del apartado 2. En las funciones del apartado 3, tu dispositivo se comunica directamente con un servicio que tú eliges, y ese servicio trata los datos según su propia política.

## 2. ¿Qué datos recibe el desarrollador, para qué y durante cuánto tiempo?

Revia no envía estadísticas de uso al desarrollador.

### 2.1. Informes de fallos

Están desactivados hasta que los aceptas. La app te lo pregunta una vez. No se envían los fallos anteriores a tu permiso. Cuando Revia se cierra por un error o, en Android, también cuando se bloquea, envía:

- El tipo de error, en qué parte del programa ocurrió y cuándo.
- La versión de Revia, el sistema y su versión.
- En Android, el fabricante, la marca y el modelo del dispositivo, el tipo de procesador y la memoria.
- Un número aleatorio, distinto en cada informe.

No incluyen el mensaje del error, tus diseños, capturas o textos, los nombres de tus proyectos o repositorios, tus cuentas ni un identificador tuyo o del dispositivo. Los recibe Sentry, que los guarda por encargo del desarrollador. Tu dirección IP llega a Sentry con la conexión, pero no se guarda en el informe.

- **Finalidad**: encontrar y corregir fallos.
- **Base jurídica**: tu consentimiento (artículo 6.1.a del RGPD). Puedes retirarlo cuando quieras en Ajustes > Informes de fallos. La app deja de enviarlos y borra los que estaban pendientes.
- **Conservación**: cada informe se borra como máximo a los 90 días.

### 2.2. Lo que tú envías

Si escribes al desarrollador, recibe tu dirección de correo y lo que le cuentes. En Android, la opción «Diagnóstico de captura» guarda en el dispositivo los últimos 64 eventos técnicos de las grabaciones, con el modelo, la versión de Android y la de la app, sin imágenes, audio ni comentarios. Está desactivada hasta que la activas, y no sale del dispositivo hasta que tú la compartes con quien elijas.

- **Finalidad**: responderte y resolver el problema.
- **Base jurídica**: el interés legítimo en atender a quien escribe (artículo 6.1.f del RGPD) y, si ejerces un derecho, la obligación legal de atenderlo (artículo 6.1.c).
- **Conservación**: hasta resolver tu consulta y, como máximo, un año después, salvo que una ley obligue a conservarlo más tiempo.

### 2.3. La conexión con GitHub

La conexión con GitHub es una aplicación registrada por el desarrollador en GitHub. Por eso GitHub le permite consultar qué cuentas la han instalado y si es para todos sus repositorios o solo para algunos. Quien registra una aplicación así también podría, técnicamente, pedir a GitHub acceso a los repositorios autorizados. El desarrollador no lo hace, y tampoco copia esa lista ni la usa para otra cosa.

- **Finalidad**: que la conexión funcione y sea segura.
- **Base jurídica**: prestar la función que pides (artículo 6.1.b del RGPD).
- **Conservación**: la lista está en GitHub, y tu cuenta sale de ella cuando desinstalas la aplicación allí.

### 2.4. La página web

La web de Revia no tiene cookies, formularios ni estadísticas. Está alojada en GitHub Pages, y GitHub registra la dirección IP de quien la visita por seguridad, según su [declaración de privacidad](https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement). El desarrollador no recibe esas direcciones. La base jurídica es el interés legítimo en ofrecer la página de forma segura (artículo 6.1.f del RGPD).

## 3. ¿Qué datos van a los servicios que tú eliges?

Ninguna de estas funciones está activada hasta que la usas. En todas, el servicio recibe además tu dirección IP. No todas las versiones de Revia incluyen todas las funciones.

### 3.1. GitHub

Autorizas la conexión en el navegador, y Revia no ve tu contraseña. Tú decides a qué repositorios tiene acceso. La app lee la lista de esos repositorios y descarga los diseños del que elijas. Cuando exportas o preparas un proyecto, sube los archivos a ese repositorio, en un commit con tu cuenta. Pueden incluir capturas, marcas, comentarios, transcripciones y, si lo marcas, vídeos.

Si el repositorio es público, cualquiera puede verlos. La app te avisa antes de subirlos. GitHub es de GitHub, Inc. (Estados Unidos), y se aplica su [declaración de privacidad](https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement).

También puedes escribir un token tuyo en lugar de conectar la cuenta. En ese caso, la app no lo guarda.

### 3.2. Copia y sincronización con Nextcloud

Eliges tú el servidor. La app le envía tus diseños y tus capturas anotadas, con sus imágenes, marcas y comentarios, y el nombre del repositorio de los que vienen de GitHub. Todo, también los nombres, se cifra antes en el dispositivo. La clave se guarda en el servidor, cifrada con una contraseña que eliges tú y que no se envía. No se incluyen las grabaciones de pantalla, los ajustes ni las cuentas.

El servidor puede ver tu nombre de usuario, y cuántos archivos hay, su tamaño y cuándo cambian. Entras con el navegador, y la app guarda una contraseña propia de ese dispositivo, no la tuya. Solo acepta servidores con `https://`.

Mientras la conexión está activa, la app sincroniza sola: al abrirla, después de un cambio, cada pocos minutos si la tienes abierta y, en Android, también en segundo plano.

### 3.3. Copia y sincronización con Drime

Funciona igual que con Nextcloud: envía los mismos datos, cifrados antes en el dispositivo, y en los mismos momentos. La clave se guarda en Drime, cifrada con tu contraseña, que no se envía.

Drime puede ver los datos de tu cuenta, y cuántos archivos hay, su tamaño y sus fechas. Inicias sesión en el navegador, y la app no ve tu contraseña de Drime. Solo tiene acceso a su propia carpeta, y no al resto de tus archivos. Lee tu correo para mostrarlo en los ajustes, y lo guarda en el dispositivo.

Drime es un servicio de DRIME SAS (Francia), que aloja los archivos en la Unión Europea. Se aplica su [política de privacidad](https://drime.cloud/privacy-policy).

### 3.4. Inteligencia artificial

Sirve para proponer cambios en un diseño y para revisar una captura. Cuando la usas con ChatGPT o con un servidor tuyo, la app envía lo que pides, los últimos mensajes de esa conversación, y los textos, la estructura y los comentarios de la pantalla que tienes abierta. Solo envía el proyecto completo o una imagen si tú lo marcas o la añades.

- **ChatGPT**: lo recibe OpenAI. Al iniciar sesión, la app le envía un identificador aleatorio de la instalación, y guarda el identificador de tu cuenta y un permiso que caduca. OpenAI también te pide permiso para compartir tu perfil y tu correo, pero la app no los guarda. La app pide a OpenAI que no guarde las respuestas. Se aplica su [política de privacidad](https://openai.com/policies/eu-privacy-policy).
- **Servidor propio**: lo recibe el servidor cuya dirección escribes. La app no guarda el token.
- **Modelo local** (solo en Android): todo ocurre en el dispositivo.

Las opciones para copiar un texto o guardar una solicitud no envían nada: la llevas tú a la IA que quieras.

### 3.5. Agentes de código

Puedes enviar los cambios aprobados de un diseño a una tarea de Claude Code, que recibe Anthropic, o a tu propio servicio de Codex. La app envía las capas, los textos y las rutas que han cambiado, sin capturas ni comentarios, y antes de enviarlos puedes verlos. Guarda en el dispositivo la dirección y el token de esa conexión. Para Claude Code se aplica la [política de privacidad de Anthropic](https://www.anthropic.com/legal/privacy) o las condiciones de tu cuenta.

### 3.6. Modelo de voz

Para pasar tu voz a texto, la app descarga una vez un modelo en español de Vosk. El sitio que lo aloja, [alphacephei.com](https://alphacephei.com/vosk/), recibe tu dirección IP y qué archivo pides. Después funciona sin conexión.

## 4. Datos técnicos que recibe Google en Android

Al grabar la pantalla y al revisar esas grabaciones, Revia lee el texto que aparece para medirlo y reconocer los controles. Lo hace con ML Kit, un componente de Google. La lectura ocurre en el dispositivo: ni las imágenes ni el texto se envían a Google.

ML Kit sí le envía datos técnicos: el modelo del dispositivo y la versión de Android, el nombre y la versión de la app, un identificador de la instalación que no está pensado para identificarte, el rendimiento, el tamaño y el formato de lo que procesa, y los errores. Google los usa para medir y mejorar ML Kit y para detectar abusos, según [explica en su documentación](https://developers.google.com/ml-kit/android-data-disclosure). El desarrollador no los recibe.

- **Finalidad**: ofrecer la lectura de texto en el dispositivo.
- **Base jurídica**: el interés legítimo en que esa función sea fiable (artículo 6.1.f del RGPD). Puedes oponerte.
- **Cómo evitarlo**: no uses la grabación de pantalla. El resto de la app no lo necesita. Las versiones de Windows, Linux y macOS no incluyen ML Kit.

Se aplica la [política de privacidad de Google](https://policies.google.com/privacy?hl=es).

## 5. ¿Qué se queda en tu dispositivo?

Los diseños, las capturas, las marcas, los comentarios, las grabaciones, las transcripciones, los ajustes y las sesiones se guardan en la carpeta de la app. En Android es privada, y las demás apps no tienen acceso a ella. Revia no se incluye en las copias de seguridad de Android. Si exportas o compartes algo, va a donde tú elijas.

**Tu voz.** Se convierte en texto en el dispositivo. Solo se guarda el texto, no el audio.

**La pantalla.** Al grabarla se guardan el vídeo, imágenes de ella, lo que señalas y lo que dices, en texto. Puede aparecer información privada, como notificaciones. Para evitarlo, elige «Una aplicación» cuando Android te pregunte qué grabar.

En Android, la app usa estos permisos:

- **Internet y estado de la red**: para las funciones de los apartados 2, 3 y 4, y para que los proyectos grandes esperen al wifi.
- **Micrófono**: solo mientras hablas para anotar o grabar.
- **Grabar la pantalla**: Android te lo pregunta cada vez.
- **Mostrarse sobre otras apps**: para señalar encima de la app que grabas.
- **Acceso a los archivos**: opcional. Sirve para mostrarte los archivos `.revia` del dispositivo. Sin él, puedes elegirlos con el explorador de Android.
- **Funcionar en segundo plano**: para grabar, terminar de guardar y sincronizar.

En Windows, Linux y macOS, solo usa el micrófono cuando dictas.

## 6. ¿A quién se comunican los datos?

Los datos que recibe el desarrollador no se venden ni se ceden, salvo obligación legal. Los informes de fallos los trata, por encargo suyo, [Sentry](https://sentry.io/privacy/) (Functional Software, Inc.). Los demás van a los servicios de los apartados 3 y 4.

## 7. ¿Hay transferencias internacionales?

Los informes de fallos se guardan en Alemania. Sentry es una empresa de Estados Unidos, y podría tratarlos desde allí o desde otros países. Se apoya en el Marco de Privacidad de Datos entre la UE y Estados Unidos y en las cláusulas contractuales tipo de la Comisión Europea, según explica en [su documento sobre transferencias](https://sentry.io/astro-assets/trust/International-Data-Transfers-With-Sentry-2025-12-26.pdf).

GitHub, OpenAI, Anthropic, Google y el sitio del modelo de voz pueden tratar datos fuera del Espacio Económico Europeo, sobre todo en Estados Unidos. Sus políticas explican con qué garantías. Si usas un Nextcloud o un servidor propio, depende de dónde esté.

## 8. ¿Qué derechos tienes?

Puedes pedir el acceso a tus datos, su rectificación o supresión, la limitación de su tratamiento y su portabilidad, y oponerte a los tratamientos basados en el interés legítimo. También puedes retirar tu consentimiento en cualquier momento, sin que eso afecte a lo que se hizo antes.

Escribe a [hello@cpsaul.com](mailto:hello@cpsaul.com). Es gratis, y recibirás una respuesta en el plazo de un mes. Los informes de fallos no llevan nada que te identifique, así que puede que no sea posible saber cuál es el tuyo.

Si crees que tus datos no se tratan bien, puedes reclamar ante la [Agencia Española de Protección de Datos](https://www.aepd.es) o la autoridad de tu país.

Para los datos que están en un servicio de los apartados 3 y 4, dirígete a ese servicio.

## 9. ¿Cómo borras tus datos?

- **En Android**: borra los proyectos y las grabaciones en la app. Al desinstalarla se borra todo lo que guarda en su carpeta.
- **En Windows, Linux y macOS**: al desinstalar la app, los proyectos se quedan. Para borrarlos, elimina la carpeta `%LOCALAPPDATA%\Revia` en Windows, `~/Library/Application Support/Revia` en macOS o `~/.local/share/revia` en Linux.
- **En Nextcloud y Drime**: un proyecto eliminado se puede recuperar durante 30 días. Después, su contenido se borra de la nube en la siguiente sincronización, y queda un archivo pequeño y cifrado para avisar a tus otros dispositivos. Al desconectar, la app borra tus datos de acceso y pide al servicio que retire el permiso, pero los archivos se quedan allí. Para borrarlo todo, elimina la carpeta de Revia en ese servicio. Si no había conexión al desconectar, quita también el permiso allí.
- **En GitHub**: borra los archivos en el repositorio. Los commits anteriores pueden conservarlos. Para retirar el permiso, desinstala la aplicación y revoca su autorización en los ajustes de tu cuenta de GitHub.
- **En ChatGPT**: cierra la sesión en la app. El identificador de la instalación se queda en el dispositivo hasta que borras los datos de la app o la desinstalas. Lo que tenga OpenAI se gestiona en los ajustes de tu cuenta.
- **En un agente de código**: elimina la conexión en la app, y anula el token en ese servicio.
- **Informes de fallos**: se borran solos en el plazo del apartado 2.1.

## 10. ¿Están seguros tus datos?

Las conexiones van cifradas. En Android, las sesiones y los tokens se guardan cifrados con el almacén de claves del sistema. En Windows, Linux y macOS también se guardan cifrados, pero la clave está en otro archivo de tu usuario: un programa que se ejecute con tu cuenta podría leerla. Los proyectos no se cifran en el dispositivo, solo en la copia de Nextcloud y Drime.

Ningún sistema es infalible. Bloquea tu dispositivo y guarda bien la contraseña de la copia: el desarrollador no puede recuperarla.

## 11. ¿Es obligatorio dar datos? ¿Y si eres menor?

No es obligatorio. Sin los datos que necesita una función, solo deja de funcionar esa función. Sin los informes de fallos, la app funciona igual.

Para aceptar los informes de fallos tienes que tener la edad que pide la ley de tu país, que en España son 14 años. Si tienes menos, tiene que aceptarlos tu padre, tu madre o quien te tutele. Los servicios del apartado 3 tienen sus propias edades mínimas.

El desarrollador no toma decisiones automatizadas ni elabora perfiles.

## 12. Enlaces y cambios

La app y esta política tienen enlaces a otros sitios, que tienen sus propias políticas. El sitio desde el que descargues la app, también.

Si esta política cambia, cambiará la fecha del principio.
