# Estado de PokeL-ARecomp en Linux

**Actualizado el 22 de diciembre de 2026** · Base v0.27.3 · Rama local `main`

La compilación de prueba funciona en la Radeon 890M. Los diálogos se leen y el usuario confirmó la corrección del suelo. Se amplió el ajuste a ramas y rocas. Falta validar los pinos y otras zonas durante una partida normal.

Los cambios siguen en el espacio de trabajo local. El AppImage instalado y la partida original se conservan. El ejecutable de prueba, los ajustes y las partidas de prueba están en `build/`, fuera del control de versiones.

## Cómo jugar con los cambios

Desde la raíz del proyecto, ejecuta `./tools/linux/probe-ground.sh --field`. El lanzador usa `build/test/lasrecomp`, los archivos de juego de `build/probe/extracted` y el progreso independiente de `build/field/save`. Sin `--field` se abre el entorno de la introducción.

El perfil de campo ajusta la resolución a la ventana. Usa **F11** para jugar a pantalla completa. En una pantalla de 1920 × 1080 se obtiene la resolución probada. Una ventana de 1280 × 720 dibuja a 720p. Las pantallas de mayor resolución requieren otra medición.

## Estado de las correcciones

| Área | Resultado y alcance |
|---|---|
| Diálogos | Verificado en la introducción. La inicialización en Linux permite que Vulkan elija el bloque físico que usan los shaders de Arceus. Se recuperó el cambio de la copia local anterior. |
| Profundidad | Se recuperaron el estado fijo de profundidad y los parámetros de caché asociados. El lanzador activa la compatibilidad STRIX1 en Mesa 26.3.2. La comparación en Villa Jubileo no reprodujo un parpadeo concluyente. |
| Brillo del suelo | Confirmado por el usuario. El brillo dependía del ángulo de visión. Se suprime el tinte violeta de borde en una copia del bloque de iluminación. |
| Ramas, piedras y laderas | En la comparación con el mismo recorrido desaparecieron las líneas violetas intensas de ramas y rocas. El ajuste reconoce el color de las entradas 20 y 21 de CB3 en las variantes de iluminación de Arceus. Es un ajuste visual específico del perfil, sin modificar las texturas del juego. |
| Pase de iluminación | Las capturas F9 recientes mostraron que el tinte rosado aparecía al pasar del pase oscuro al pase de iluminación, no en las texturas. El filtro ahora reconoce cualquier variante de Arceus que use el CB3 de 2472 bytes y esos valores violeta, en lugar de limitarse a dos hashes de shader. El objeto `e97c08a2e5b3846a` quedó identificado como una variante que antes no se corregía. |
| Follaje y pinos | La captura nueva todavía contiene tonalidad ambiental residual en follaje y pinos; debe validarse con el ejecutable recompilado para distinguirla del tinte global del pase. Neutralizar los términos 44 y 45 no mejoró claramente las capturas y se retiró esa prueba. |
| Captura `4717` | La sesión más reciente conserva el pase lavado rosáceo y una dominante rosada en montañas lejanas y sombras de árboles. No es una validación del parche nuevo: `build/test/lasrecomp` era anterior a `exec.o` y el log no contiene `violet rim disabled`. |
| Captura `2312` | Validación con el ejecutable nuevo y `LARECOMP_NO_VIOLET_RIM=1`: el log confirmó `material mask=3` para `9c2656bd44467b79` y `1f805599a6b15df8`. El lavado rosado sigue visible en pases intermedios F9 (`061`/`062`), pero la salida final (`063`/`064`) recupera contraste y no presenta el tinte global intenso; la dominante rosada de las montañas lejanas queda como atmósfera/iluminación ambiental pendiente de distinguir. |
| Diagnóstico | F9 guarda pases y entradas de iluminación en `build/field/build/`. El registro está en `build/field/logs/PokeL-ARecomp.log`. El registro de parámetros ya usa el mismo índice que Vulkan. La captura puede producir una pausa. |

## Calidad y rendimiento

Se seleccionó **modo TV, resolución ajustada a pantalla, filtrado anisotrópico 16×, SMAA y filtro de color desactivado**. Se mantienen 60 FPS, sin generación de cuadros, presentación mailbox y sombras a 1×. El perfil anterior usaba modo portátil, con una escena de 853 × 480 en la prueba y el filtro Hisui Vibrant.

Comparación con salida de 1920 × 1080 en Bazzite, Radeon 890M, RADV Mesa 26.3.2. Se usó la misma partida, con cámara automatizada, audio silenciado y ventana oculta. Cada fila comprende 720 intervalos de presentación de los fotogramas 680 a 1399, después de la carga y antes de la captura. P99 indica el intervalo que no superó el 99 % de los cuadros. Menos milisegundos implica una entrega más regular.

| Perfil | FPS medios | P99 | Máximo | Intervalos >20 ms |
|---|---:|---:|---:|---:|
| Portátil anterior | 59,99 | 19 ms | 21 ms | 1 |
| TV 900p con FSR 1 | 60,00 | 19 ms | 24 ms | 1 |
| TV 1080p con Hisui Vibrant | 59,99 | 19 ms | 26 ms | 1 |
| **TV 1080p sin filtro** | **60,00** | **19 ms** | **20 ms** | **0** |
| TV 1350p reducido a 1080p | 58,20 | 23 ms | 28 ms | 26 |

**Verificación final de 1080p sin filtro.** En 3600 intervalos de presentación con varios giros de cámara, la compilación final promedió **59,92 FPS** a partir de intervalos redondeados a milisegundos. P99 de 19 ms, máximo de 21 ms y tres intervalos por encima de 20 ms. La medición excluye la carga inicial y la captura posterior. El ejecutable final coincide byte por byte con el de la comparación visual de ramas y rocas.

Las diferencias entre recorridos cortos no bastan para atribuir una mejora de rendimiento al filtro de color. Se desactivó para evitar la saturación adicional. El rendimiento puede cambiar con el clima, los combates, la compilación de shaders y el perfil de energía.

## Evidencias locales y reversión

- [Ramas y rocas antes y después](build/field/arbol-rocas.png) · [Detalle de imagen](build/field/calidad-1080.png) · [Mediciones](build/field/rendimiento.txt)
- Para recalcular los resultados locales, ejecuta `python3 tools/linux/measure-field.py build/bench-{classic,balanced,full,neutral,super}/logs/PokeL-ARecomp.log` en Bash.
- Para revisar la prueba larga, ejecuta `python3 tools/linux/measure-field.py --end 4280 build/bench-extended/logs/PokeL-ARecomp.log`.
- Para comparar el brillo original en una sesión, ejecuta `LARECOMP_NO_VIOLET_RIM=0 ./tools/linux/probe-ground.sh --field`.
- Los ajustes actuales están en `build/field/larecomp.ini`. Se guardó una copia previa en `build/field/larecomp-antes-calidad.ini`. Restaurar ese archivo con el juego cerrado solo revierte los ajustes del perfil de campo.

## Próximas comprobaciones

1. Revisar los pinos y las laderas con el nuevo perfil en otras horas del día. Distinguir las líneas brillantes de la tonalidad ambiental.
2. Recompilar y repetir la captura F9 del mismo encuadre; el objeto `exec.c` compiló con Clang, pero el enlace local sigue bloqueado por la toolchain incompleta (`clang++`/`g++`, `libvulkan.so`, `libshaderc.so` y runtime C++).
3. Comprobar áreas densas, combate y desplazamiento rápido antes de generalizar el resultado de 60 FPS.
4. Mantener este documento al día con cada cambio de perfil, corrección o prueba relevante. Registrar la fecha, el resultado observado y cualquier limitación pendiente.
