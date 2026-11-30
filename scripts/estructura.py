"""Fuente única del mapa del wiki (aprobado por Aris): secciones, carpetas
(obras, niveles), entradas anidadas, títulos mostrados, tipo y serie.
Solo metadatos: el texto de las publicaciones no se toca.
Aplicar con: python3 scripts/aplicar_estructura.py"""

def e(slug, tipo, titulo, serie=None, n=None, t=None, label=None, hijos=None):
    return {'kind': 'entrada', 'slug': slug, 'tipo': tipo, 'titulo': titulo, 'serie': serie,
            'numero': n, 'total': t, 'label': label, 'hijos': hijos or []}

def c(slug, label, descripcion, hijos, obra=False, nota=None):
    """Carpeta: obra, nivel o grupo. Tiene página índice propia."""
    return {'kind': 'carpeta', 'slug': slug, 'label': label, 'descripcion': descripcion,
            'obra': obra, 'nota': nota, 'hijos': hijos}

def s(slug, label, descripcion, hijos):
    return {'kind': 'seccion', 'slug': slug, 'label': label, 'descripcion': descripcion, 'hijos': hijos}

N1, N2, N3, N4 = 'Nivel 1. Marco fundacional', 'Nivel 2. Categorías explicativas', 'Nivel 3. Contactos funcionales', 'Nivel 4. Factores adicionales'
AC = 'Análisis Contingencial'

SECCIONES = [
s('inicio', 'Inicio', 'Presentación del canal y su simbología.', [
    e('inicio/bienvenida', 'Nota', 'Bienvenida al canal'),
]),

s('kantor', 'I. J. R. Kantor', 'Publicaciones sobre la obra de J. R. Kantor: el manifiesto, los conceptos del campo interconductual, sus antecedentes históricos y las referencias.', [
    c('obras', 'Obras', 'Obras de Kantor revisadas en el canal.', [
        e('kantor/manifiesto-interconductista', 'Libro', 'Manifiesto interconductista'),
    ], obra=True),
    c('conceptos', 'Conceptos del campo interconductual', 'Los elementos del campo interconductual, en el orden en que se publicaron. Provienen de varias obras de Kantor (ver Referencias).', [
        e('kantor/campo-interconductual-parte-i', 'Concepto', 'Campo interconductual (parte I)', 'Campo interconductual', 1, 2),
        e('kantor/funcion-de-estimulo-y-funcion-de-respuesta', 'Concepto', 'Función de estímulo y función de respuesta'),
        e('kantor/medio-de-contacto', 'Concepto', 'Medio de contacto'),
        e('kantor/campo-interconductual-parte-ii', 'Concepto', 'Campo interconductual (parte II)', 'Campo interconductual', 2, 2),
        e('kantor/factores-ambientales-contextuales', 'Concepto', 'Factores ambientales (contextuales)'),
        e('kantor/limite-de-campo', 'Concepto', 'Límite de campo'),
        e('kantor/historia-interconductual-segmento-posterior-evolucion-de-estimulo', 'Concepto', 'Historia interconductual, segmento posterior y evolución de estímulo'),
        e('kantor/evento-psicologico', 'Concepto', 'Evento psicológico'),
        e('kantor/segmento-de-conductal', 'Concepto', 'Segmento conductual'),
        e('kantor/diferencias-entre-segmento-conductual-historia-interconductual-y-evento-psicolog', 'Comentario', 'Diferencias entre segmento conductual, historia interconductual y evento psicológico'),
        e('kantor/segmento-siguiente', 'Concepto', 'Segmento siguiente'),
    ]),
    c('historia', 'Historia y filosofía', 'Antecedentes históricos y filosóficos del modelo de Kantor.', [
        e('kantor/dato-historico', 'Historia', 'Dato histórico: Kantor y Aristóteles'),
    ]),
    c('referencias', 'Referencias', 'Bibliografía citada y la representación gráfica final de la sección.', [
        e('kantor/referencias', 'Cita', 'Referencias'),
        e('kantor/hola', 'Nota', '¡Hola! Representación del segmento conductual'),
    ]),
]),

s('temas', 'II. Temas', 'Notas sobre temas específicos desde la perspectiva interconductual, agrupadas por afinidad.', [
    c('conceptos-basicos', 'Conceptos en la vida diaria', 'Reforzador, evento privado, pensamiento, lenguaje, eventos y constructos.', [
        e('temas/y-donde-esta-mi-queso-reforzador', 'Comentario', '¿Y dónde está mi queso (reforzador)?'),
        e('temas/el-evento-privado', 'Comentario', 'El evento privado'),
        e('temas/que-es-elpensamiento', 'Comentario', '¿Qué es el pensamiento?'),
        e('temas/eventos-vs-constructos', 'Comentario', 'Eventos vs. constructos'),
        e('temas/el-lenguaje-como-estimulo-sustituto-de-la-realidad', 'Comentario', 'El lenguaje como estímulo sustituto de la realidad'),
    ]),
    c('filosofia-y-ciencia', 'Filosofía y ciencia', 'Dualismo, mentalismo, la génesis de la ciencia y el uso de fórmulas.', [
        e('temas/la-ineficiencia-del-dualismo-y-la-inexistencia-del-mentalismo', 'Comentario', 'La ineficiencia del dualismo y la inexistencia del mentalismo'),
        e('temas/el-mentalismo-el-infinito-y-mitologizacion', 'Historia', 'El mentalismo: el infinito y la mitologización'),
        e('temas/explicacion-de-la-genesis-de-la-ciencia', 'Comentario', 'Génesis de la ciencia (nivel 1: fundamentos)', 'Génesis de la ciencia', 1, 3),
        e('temas/2-nivel-2-marco', 'Comentario', 'Génesis de la ciencia (nivel 2: marco)', 'Génesis de la ciencia', 2, 3),
        e('temas/3-nivel-3-practica', 'Comentario', 'Génesis de la ciencia (nivel 3: práctica)', 'Génesis de la ciencia', 3, 3),
        e('temas/al-no-tener-formulas-el-interconductismo-es-sencillo', 'Por definir', '¿Al no tener fórmulas, el interconductismo es sencillo?'),
    ]),
    c('aplicaciones', 'Aplicaciones', 'Cómo se aplica el interconductismo: liderazgo, un relato, el duelo y el amor.', [
        e('temas/como-se-aplica-el-interconductismo', 'Comentario', '¿Cómo se aplica el interconductismo?'),
        e('temas/el-liderazgo-desde-el-interconductismo', 'Artículo', 'El liderazgo desde el interconductismo'),
        e('temas/link-directo-a', 'Enlace', 'Artículo sobre liderazgo (enlace)'),
        e('temas/un-video-de-uno-de-nuestros-colaboradores-jose-pachacama', 'Enlace', 'Video de José Pachacama'),
        e('temas/noches-de-sangre', 'Comentario', 'Noches de sangre (relato)'),
        e('temas/que-es-el-duelo-para-el-interconductismo', 'Comentario', '¿Qué es el duelo para el interconductismo?'),
        e('temas/la-insustancialidad-del-amor-un-esbozo-de-la-perspectiva-interconductual-del-amo', 'Por definir', 'La insustancialidad del amor'),
    ]),
]),

s('analisis-contingencial', 'III. Análisis Contingencial', 'Serie sobre el método de Análisis Contingencial (Ma. Lourdes Rodríguez Campuzano): presentación, los cinco pasos con sus ejemplos y notas del canal.', [
    c('presentacion', 'Presentación de la obra', 'Qué es el Análisis Contingencial y en qué bibliografía se sustenta.', [
        e('analisis-contingencial/analisis-contingencial-ac-la-clave-para-una-practica-psicologica-verdaderamente', 'Concepto', 'Análisis Contingencial (AC): ¿la clave para una práctica psicológica científica?'),
        e('analisis-contingencial/bibliografia-que-sustenta-el-analisis-contingencial', 'Libro', 'Bibliografía que sustenta el Análisis Contingencial'),
    ], obra=True),
    c('pasos', 'Pasos del método', 'Los cinco pasos del análisis; los ejemplos y comentarios van dentro de su paso.', [
        e('analisis-contingencial/1-analisis-microcontingencial', 'Paso', 'Paso 1. Análisis microcontingencial', AC, 1, 5, hijos=[
            e('analisis-contingencial/1-5-ejemplo-de-los-elementos-microcontingencial', 'Ejemplo', 'Paso 1.5. Ejemplo de los elementos microcontingenciales', AC, 1, 5),
        ]),
        e('analisis-contingencial/2-analisis-macro-contingencial', 'Paso', 'Paso 2. Análisis macrocontingencial', AC, 2, 5, hijos=[
            e('analisis-contingencial/2-5-1-ejemplo-de-los-elementos-macrocontingencial', 'Ejemplo', 'Paso 2.5.1. Ejemplo de los elementos macrocontingenciales', AC, 2, 5),
            e('analisis-contingencial/2-5-2-ejemplo-de-la-valoracion-usando-la-matriz-macro-contingencial', 'Ejemplo', 'Paso 2.5.2. Ejemplo de la valoración con la matriz macrocontingencial', AC, 2, 5),
        ]),
        e('analisis-contingencial/3-analisis-de-la-genesis-del-comportamiento-problema', 'Paso', 'Paso 3. Análisis de la génesis del comportamiento (problema)', AC, 3, 5, hijos=[
            e('analisis-contingencial/3-3-comentario-sobre-la-genesis-antes-de-continuar', 'Comentario', 'Paso 3.3. Comentario sobre la génesis', AC, 3, 5),
            e('analisis-contingencial/entonces-cual-es-el-genesis-del-comportamiento-mi-aris', 'Comentario', '¿Entonces cuál es la génesis del comportamiento?', AC, 3, 5),
        ]),
        e('analisis-contingencial/4-analisis-de-soluciones', 'Paso', 'Paso 4. Análisis de soluciones', AC, 4, 5, hijos=[
            e('analisis-contingencial/4-2-ejemplo-de-la-valoracion-usando-la-matriz-macro-contingencial', 'Ejemplo', 'Paso 4.2. Ejemplo de la valoración con la matriz macrocontingencial', AC, 4, 5),
        ]),
        e('analisis-contingencial/5-seleccion-diseno-aplicacion-y-evaluacion-de-las-estrategias-de-intervencion', 'Paso', 'Paso 5. Selección, diseño, aplicación y evaluación de las estrategias de intervención', AC, 5, 5),
    ], obra=True),
    c('notas', 'Notas del canal sobre la serie', 'Mensajes del canal publicados durante y después de la serie.', [
        e('analisis-contingencial/interludio-respiren-ahorita-seguimos-con-el-ac', 'Nota', 'Interludio'),
        e('analisis-contingencial/parentesis', 'Nota', 'Paréntesis: el libro en mejor calidad'),
        e('analisis-contingencial/estimada-comunidad', 'Nota', 'Estimada comunidad (cierre de la serie)'),
    ]),
]),

s('ribes', 'IV. Emilio Ribes', 'Publicaciones sobre Emilio Ribes: biografía, material previo a la obra, Teoría de la Psicología (TP) con sus cuatro niveles, TP2 y TP3, y otras obras.', [
    c('biografia', 'Biografía', 'La vida y obra de Emilio Ribes.', [
        e('ribes/mini-biografia-de-emilio-ribes', 'Historia', 'Mini biografía de Emilio Ribes'),
        e('ribes/dato-random-sobre-emilio-ribes', 'Por definir', 'Dato curioso sobre Emilio Ribes'),
    ]),
    c('antes-de-la-obra', 'Antes de la obra: de Kantor a Ribes', 'Material del canal que prepara la lectura: los conceptos de Kantor que Ribes actualiza y los diagramas RB-1 y RB-2. No forma parte del libro.', [
        e('ribes/teoria-de-la-psicologia-tp', 'Concepto', 'Actualizaciones conceptuales (parte I)', 'Actualizaciones conceptuales', 1, 3),
        e('ribes/teoria-de-la-psicologia-tp-2', 'Concepto', 'Actualizaciones conceptuales (parte II)', 'Actualizaciones conceptuales', 2, 3),
        e('ribes/teoria-de-la-psicologia-tp-3', 'Concepto', 'Actualizaciones conceptuales (parte III)', 'Actualizaciones conceptuales', 3, 3),
        e('diagramas/diagrama-rb-1', 'Comentario', 'Diagrama RB-1', 'Diagramas', 1, 2),
        e('diagramas/diagrama-rb-2', 'Comentario', 'Diagrama RB-2', 'Diagramas', 2, 2),
        e('ribes/ejemplo-del-diagrama', 'Ejemplo', 'Ejemplo del diagrama (la ducha con toallitas húmedas)'),
    ]),
    c('tp', 'Obra: Teoría de la Psicología (TP)', 'Revisión de Teoría de la Psicología: plan, primer capítulo, un artículo complementario y los cuatro niveles de la obra.', [
        e('ribes/teoria-de-la-psicologia', 'Concepto', 'Teoría de la Psicología: plan de revisión', label='Plan de revisión'),
        e('ribes/primer-capitulo-de-teoria-de-la-psicologia-tp', 'Concepto', 'Primer capítulo de Teoría de la Psicología'),
        e('ribes/la-funcion-logica-del-medio-de-contacto', 'Artículo', 'La función lógica del medio de contacto'),
        c('nivel-1', N1, 'Modelo interconductual, interconducta, contingencias y desligamiento funcional.', [
            e('ribes/nivel-1-marco-fundacional', 'Concepto', 'Nivel 1 · Parte 1. Modelo interconductual (1 de 3)', N1, 1, 6),
            e('ribes/nivel-1-marco-fundacional-2', 'Concepto', 'Nivel 1 · Parte 2. Modelo interconductual (2 de 3)', N1, 2, 6),
            e('ribes/nivel-1-marco-fundacional-3', 'Concepto', 'Nivel 1 · Parte 3. Modelo interconductual (3 de 3)', N1, 3, 6),
            e('ribes/nivel-1-marco-fundacional-4', 'Concepto', 'Nivel 1 · Parte 4. Interconducta: lo psicológico', N1, 4, 6),
            e('ribes/nivel-1-marco-fundacional-5', 'Concepto', 'Nivel 1 · Parte 5. Contingencia de ocurrencia y de función', N1, 5, 6),
            e('ribes/nivel-1-marco-fundacional-6', 'Concepto', 'Nivel 1 · Parte 6. Desligamiento funcional', N1, 6, 6),
        ]),
        c('nivel-2', N2, 'Las causas aristotélicas y su actualización en la teoría.', [
            e('ribes/nivel-2-categorias-explicativas', 'Concepto', 'Nivel 2 · Parte 1. Las causas aristotélicas', N2, 1, 2),
            e('ribes/nivel-2-categorias-explicativas-2', 'Concepto', 'Nivel 2 · Parte 2. Actualización conceptual', N2, 2, 2),
            e('ribes/ahora-vamos-paso-a-paso-para-explicar', 'Comentario', 'Nivel 2, paso a paso: la mediación'),
        ]),
        c('nivel-3', N3, 'Los cinco contactos funcionales, su contraste con otros paradigmas y sus ejemplos.', [
            e('ribes/nivel-3-contactos-funcionales', 'Concepto', 'Nivel 3 · Parte 1. Preámbulo', N3, 1, 11),
            e('ribes/nivel-3-contactos-funcionales-2', 'Concepto', 'Nivel 3 · Parte 2. Comportamiento biológico, ecológico y psicológico', N3, 2, 11),
            e('ribes/nivel-3-contactos-funcionales-3', 'Concepto', 'Nivel 3 · Parte 3. Contingencias de acoplamiento', N3, 3, 11, hijos=[
                e('ribes/ejemplo-laxo-con-animales', 'Ejemplo', 'Acoplamiento: ejemplo laxo con animales', N3, 3, 11),
                e('ribes/ejemplo-simple-del-acoplamiento-con-comportamiento-humano', 'Ejemplo', 'Acoplamiento: ejemplo simple con comportamiento humano', N3, 3, 11),
                e('ribes/ejemplo-complejo-del-acoplamiento-con-interacciones-linguisticas', 'Ejemplo', 'Acoplamiento: ejemplo complejo con interacciones lingüísticas', N3, 3, 11),
            ]),
            e('ribes/nivel-3-contactos-funcionales-4', 'Concepto', 'Nivel 3 · Parte 4. Contraste: condicionamiento clásico', N3, 4, 11),
            e('ribes/nivel-3-contactos-funcionales-5', 'Concepto', 'Nivel 3 · Parte 5. Contingencias de alteración', N3, 5, 11, hijos=[
                e('ribes/ejemplo-laxo-con-animales-2', 'Ejemplo', 'Alteración: ejemplo laxo con animales', N3, 5, 11),
                e('ribes/ejemplo-simple-de-alteracion-con-comportamiento-humano', 'Ejemplo', 'Alteración: ejemplo simple con comportamiento humano', N3, 5, 11),
                e('ribes/ejemplo-complejo-de-alteracion-con-interacciones-linguisticas', 'Ejemplo', 'Alteración: ejemplo complejo con interacciones lingüísticas', N3, 5, 11),
            ]),
            e('ribes/nivel-3-contactos-funcionales-6', 'Concepto', 'Nivel 3 · Parte 6. Contraste: condicionamiento operante', N3, 6, 11),
            e('ribes/nivel-3-contactos-funcionales-7', 'Concepto', 'Nivel 3 · Parte 7. Contacto de comparación', N3, 7, 11, hijos=[
                e('ribes/ejemplo-laxo-con-animales-3', 'Ejemplo', 'Comparación: ejemplo laxo con animales', N3, 7, 11),
                e('ribes/ejemplo-humano-sin-interaccion-linguistica', 'Ejemplo', 'Comparación: ejemplo humano sin interacción lingüística', N3, 7, 11),
            ]),
            e('ribes/nivel-3-contactos-funcionales-8', 'Concepto', 'Nivel 3 · Parte 8. Contraste: Gestalt, TMR y equivalencia de estímulos', N3, 8, 11),
            e('ribes/nivel-3-contactos-funcionales-9', 'Concepto', 'Nivel 3 · Parte 9. Contacto de extensión', N3, 9, 11, hijos=[
                e('ribes/ejemplo-del-contacto-de-extension', 'Ejemplo', 'Extensión: ejemplo', N3, 9, 11, label='Ejemplo de extensión'),
            ]),
            e('ribes/nivel-3-contactos-funcionales-10', 'Concepto', 'Nivel 3 · Parte 10. Contacto de transformación', N3, 10, 11, hijos=[
                e('ribes/ejemplo-del-contacto-de-transformacion', 'Ejemplo', 'Transformación: ejemplo', N3, 10, 11, label='Ejemplo de transformación'),
            ]),
            e('ribes/una-ultima-cosa-que-aclarar-sobre-el-contacto-de-extension-y-de-transformacion', 'Comentario', 'Aclaración sobre los contactos de extensión y transformación', N3, 10, 11),
            e('ribes/nivel-3-contactos-funcionales-11', 'Concepto', 'Nivel 3 · Parte 11. Contraste con extensión y transformación', N3, 11, 11),
            e('ribes/ejemplo-final-final-ahora-este-si-es-el-ejemplo-maximo-final-definitivo-asdasdas', 'Ejemplo', 'Ejemplo final integrador', N3, 11, 11),
        ]),
        c('nivel-4', 'Nivel 4. Factores adicionales y medidas molares', 'Factores que configuran el campo, dimensiones molares y un capítulo extra sobre sentimientos morales.', [
            e('ribes/nivel-4-factores-adicionales-y-medidas-molares', 'Concepto', 'Nivel 4 · Parte 1. Factores adicionales que configuran el campo', N4, 1, 4),
            e('ribes/nivel-4-factores-adicionales-y-medidas-molares-2', 'Concepto', 'Nivel 4 · Parte 2. Dimensiones del campo', N4, 2, 4),
            e('ribes/nivel-4-factores-adicionales-y-medidas-molares-3', 'Concepto', 'Nivel 4 · Parte 3. Relación con los contactos funcionales', N4, 3, 4),
            e('ribes/nivel-4-factores-adicionales-y-medidas-molares-4', 'Concepto', 'Nivel 4 · Parte 4. Capítulo extra: sentimientos morales y micro y macrocontingencias', N4, 4, 4),
        ]),
    ], obra=True),
    c('tp2', 'Obra: Teoría de la Psicología, Corolarios (TP2)', 'Segundo libro de la serie Teoría de la Psicología.', [
        e('ribes/libro-tp-colorarios-tp2', 'Comentario', 'Libro: TP Corolarios (TP2)'),
    ], obra=True),
    c('tp3', 'Obra: Teoría de la Psicología, Reflexiones últimas (TP3)', 'Tercer libro de la serie Teoría de la Psicología.', [
        e('ribes/libro-tp-reflexiones-ultimas-tp3', 'Comentario', 'Libro: TP Reflexiones últimas (TP3)'),
    ], obra=True),
    c('otras-obras', 'Otras obras y papers de Ribes', 'Aquí se reunirán las próximas obras de Ribes revisadas en el canal.', [
        e('ribes/coleccion-de-papers-y-libros-de-emilio-ribes', 'Enlace', 'Colección de papers y libros de Emilio Ribes'),
    ], nota='Próximamente se añadirán más obras. Mientras tanto, la colección de papers y libros está en la entrada de abajo.'),
]),

s('roca', 'V. Josep Roca i Balasch', 'Publicaciones sobre Josep Roca i Balasch: biografía, el ensayo La Ciencia General y el libro «Psicología: una introducción teórica».', [
    c('biografia', 'Biografía', 'La vida y obra de Josep Roca i Balasch.', [
        e('roca/mini-biografia-de-joseph-roca-i-balasch', 'Historia', 'Mini biografía de Josep Roca i Balasch'),
    ]),
    c('ciencia-general', 'Ensayo: La Ciencia General', 'Ensayo de Roca sobre la Ciencia General, distinto del libro.', [
        e('roca/pero-antes', 'Nota', '¡Pero antes! El ensayo de la Ciencia General'),
    ], obra=True),
    c('introduccion-teorica', 'Obra: Psicología, una introducción teórica', 'Revisión del libro por niveles: clasificación de las ciencias, conocimiento ordinario y diferencial, modelo de campo y taxonomía.', [
        e('roca/libro-psicologia-una-introduccion-teorica', 'Concepto', 'Libro: Psicología, una introducción teórica', label='Libro y actualización de términos clásicos'),
        e('roca/psicologia-una-introduccion-teorica', 'Concepto', 'Psicología, una introducción teórica: plan de revisión', label='Plan de revisión'),
        c('nivel-1', 'Nivel 1. Clasificación de las ciencias', 'Los tipos de conocimiento y de ciencias.', [
            e('roca/nivel-1-clasificacion-de-las-ciencias', 'Concepto', 'Nivel 1 · Parte 1. Clasificación de las ciencias', 'Nivel 1. Clasificación de las ciencias', 1, 2),
            e('roca/nivel-1-clasificacion-de-las-ciencias-2', 'Concepto', 'Nivel 1 · Parte 2. Comentario para repasar', 'Nivel 1. Clasificación de las ciencias', 2, 2),
        ]),
        e('roca/nivel-2-conocimiento-psicologico-ordinario-y-psicologia-diferencial', 'Concepto', 'Nivel 2. Conocimiento psicológico ordinario y psicología diferencial', label='Nivel 2. Conocimiento psicológico ordinario y psicología diferencial'),
        c('nivel-3', 'Nivel 3. Modelo de campo y taxonomía', 'El modelo de campo, sus postulados, el cuadro explicado y la taxonomía funcional.', [
            e('roca/nivel-3-el-modelo-de-campo', 'Concepto', 'Nivel 3 · Parte 1. El modelo de campo', 'Nivel 3. Modelo de campo', 1, 3),
            e('roca/nivel-3-postulados-explicativos-del-modelo-de-campo', 'Concepto', 'Nivel 3 · Parte 2. Postulados explicativos del modelo de campo', 'Nivel 3. Modelo de campo', 2, 3),
            e('roca/ahora-vamos-a-explicar-de-forma-sencilla-el-cuadro', 'Comentario', 'El cuadro, explicado de forma sencilla'),
            e('roca/nivel-3-taxonomia-funcional-psicologica', 'Concepto', 'Nivel 3 · Parte 3. Taxonomía funcional psicológica', 'Nivel 3. Modelo de campo', 3, 3),
        ]),
        e('roca/ejemplos-didacticos', 'Ejemplo', 'Ejemplos didácticos'),
    ], obra=True),
    c('otras-obras', 'Otras obras de Roca', 'Aquí se reunirán las próximas obras de Roca revisadas en el canal.', [], nota='Próximamente.'),
]),

s('cierre', 'Avisos y cierre del canal', 'Avisos del administrador y publicaciones finales del canal.', [
    c('avisos', 'Avisos', 'Mensajes del administrador publicados durante las series.', [
        e('ribes/una-disculpota-semana-dificil-pero-ya-volvemos-a-subir-contenido', 'Aviso', 'Una disculpa: semana difícil'),
        e('ribes/buenos-dias-a-todos', 'Aviso', 'Buenos días a todos (año nuevo)'),
        e('ribes/disculpen-todas-las-notificaciones', 'Aviso', 'Disculpen todas las notificaciones'),
        e('ribes/una-disculpa-ya-cambie-los-permisos', 'Aviso', 'Una disculpa: permisos corregidos'),
    ]),
    c('cierre', 'Cierre', 'Enlaces, el aporte de un colaborador y la despedida.', [
        e('cierre/enlaces', 'Enlace', 'Enlaces del canal'),
        e('cierre/aporte-de-uno-de-los-colaboradores-jose-pachacama', 'Nota', 'Aporte de José Pachacama'),
        e('cierre/felicidades', 'Nota', '¡Felicidades!'),
        e('cierre/sobre-el-canal', 'Nota', 'Sobre el canal'),
    ]),
]),

s('anexos', 'Anexos', 'Imágenes del canal sin título y matrices de anexo.', [
    e('anexos/imagenes', 'Galería', 'Imágenes y matrices de anexo'),
]),
]
