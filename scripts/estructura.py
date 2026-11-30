"""Fuente única de la estructura del wiki (secciones, subgrupos, orden,
títulos mostrados, tipo y serie). La usa scripts/aplicar_estructura.py.
No contiene texto de las publicaciones: solo metadatos."""

# Cada entrada: (slug, tipo, titulo_nuevo, serie, numero, total)
# serie/numero/total pueden ser None.

S = []

def sec(slug, label, descripcion, grupos):
    S.append({'slug': slug, 'label': label, 'descripcion': descripcion, 'grupos': grupos})

def g(slug, label, descripcion, entradas):
    return {'slug': slug, 'label': label, 'descripcion': descripcion, 'entradas': entradas}

sec('inicio', 'Inicio', 'Presentación del canal y su simbología.', [
    g('presentacion', 'Presentación', 'Mensaje de bienvenida del canal.', [
        ('inicio/bienvenida', 'Nota', 'Bienvenida al canal', None, None, None),
    ]),
])

sec('kantor', 'I. Kantor', 'Publicaciones sobre la obra de J. R. Kantor: el manifiesto interconductista, los antecedentes históricos y los conceptos del campo interconductual.', [
    g('libro', 'Libro', 'El manifiesto con el que inicia el canal.', [
        ('kantor/manifiesto-interconductista', 'Libro', 'Manifiesto interconductista', None, None, None),
    ]),
    g('historia', 'Historia', 'Antecedentes históricos del modelo de Kantor.', [
        ('kantor/dato-historico', 'Historia', 'Dato histórico: Kantor y Aristóteles', None, None, None),
    ]),
    g('conceptos', 'Conceptos del campo interconductual', 'Los elementos del campo interconductual, en el orden en que se publicaron.', [
        ('kantor/campo-interconductual-parte-i', 'Concepto', 'Campo interconductual (parte I)', 'Campo interconductual', 1, 2),
        ('kantor/funcion-de-estimulo-y-funcion-de-respuesta', 'Concepto', 'Función de estímulo y función de respuesta', None, None, None),
        ('kantor/medio-de-contacto', 'Concepto', 'Medio de contacto', None, None, None),
        ('kantor/campo-interconductual-parte-ii', 'Concepto', 'Campo interconductual (parte II)', 'Campo interconductual', 2, 2),
        ('kantor/factores-ambientales-contextuales', 'Concepto', 'Factores ambientales (contextuales)', None, None, None),
        ('kantor/limite-de-campo', 'Concepto', 'Límite de campo', None, None, None),
        ('kantor/historia-interconductual-segmento-posterior-evolucion-de-estimulo', 'Concepto', 'Historia interconductual, segmento posterior y evolución de estímulo', None, None, None),
        ('kantor/evento-psicologico', 'Concepto', 'Evento psicológico', None, None, None),
        ('kantor/segmento-de-conductal', 'Concepto', 'Segmento conductual', None, None, None),
        ('kantor/diferencias-entre-segmento-conductual-historia-interconductual-y-evento-psicolog', 'Comentario', 'Diferencias entre segmento conductual, historia interconductual y evento psicológico', None, None, None),
        ('kantor/segmento-siguiente', 'Concepto', 'Segmento siguiente', None, None, None),
    ]),
    g('referencias', 'Referencias y cierre', 'Bibliografía citada y la representación gráfica final de la sección.', [
        ('kantor/referencias', 'Cita', 'Referencias', None, None, None),
        ('kantor/hola', 'Nota', '¡Hola! Representación del segmento conductual', None, None, None),
    ]),
])

sec('temas', 'II. Temas', 'Publicaciones sobre temas específicos desde la perspectiva interconductual, agrupadas por afinidad.', [
    g('conceptos-basicos', 'Conceptos en la vida diaria', 'Reforzador, evento privado, pensamiento, lenguaje, eventos y constructos.', [
        ('temas/y-donde-esta-mi-queso-reforzador', 'Comentario', '¿Y dónde está mi queso (reforzador)?', None, None, None),
        ('temas/el-evento-privado', 'Comentario', 'El evento privado', None, None, None),
        ('temas/que-es-elpensamiento', 'Comentario', '¿Qué es el pensamiento?', None, None, None),
        ('temas/eventos-vs-constructos', 'Comentario', 'Eventos vs. constructos', None, None, None),
        ('temas/el-lenguaje-como-estimulo-sustituto-de-la-realidad', 'Comentario', 'El lenguaje como estímulo sustituto de la realidad', None, None, None),
    ]),
    g('filosofia-y-ciencia', 'Filosofía y ciencia', 'Dualismo, mentalismo, la génesis de la ciencia y el uso de fórmulas.', [
        ('temas/la-ineficiencia-del-dualismo-y-la-inexistencia-del-mentalismo', 'Comentario', 'La ineficiencia del dualismo y la inexistencia del mentalismo', None, None, None),
        ('temas/el-mentalismo-el-infinito-y-mitologizacion', 'Historia', 'El mentalismo: el infinito y la mitologización', None, None, None),
        ('temas/explicacion-de-la-genesis-de-la-ciencia', 'Comentario', 'Génesis de la ciencia (nivel 1: fundamentos)', 'Génesis de la ciencia', 1, 3),
        ('temas/2-nivel-2-marco', 'Comentario', 'Génesis de la ciencia (nivel 2: marco)', 'Génesis de la ciencia', 2, 3),
        ('temas/3-nivel-3-practica', 'Comentario', 'Génesis de la ciencia (nivel 3: práctica)', 'Génesis de la ciencia', 3, 3),
        ('temas/al-no-tener-formulas-el-interconductismo-es-sencillo', 'Por definir', '¿Al no tener fórmulas, el interconductismo es sencillo?', None, None, None),
    ]),
    g('aplicaciones', 'Aplicaciones', 'Cómo se aplica el interconductismo: liderazgo, un relato, el duelo y el amor.', [
        ('temas/como-se-aplica-el-interconductismo', 'Comentario', '¿Cómo se aplica el interconductismo?', None, None, None),
        ('temas/el-liderazgo-desde-el-interconductismo', 'Artículo', 'El liderazgo desde el interconductismo', None, None, None),
        ('temas/link-directo-a', 'Enlace', 'Artículo sobre liderazgo (enlace)', None, None, None),
        ('temas/un-video-de-uno-de-nuestros-colaboradores-jose-pachacama', 'Enlace', 'Video de José Pachacama', None, None, None),
        ('temas/noches-de-sangre', 'Comentario', 'Noches de sangre (relato)', None, None, None),
        ('temas/que-es-el-duelo-para-el-interconductismo', 'Comentario', '¿Qué es el duelo para el interconductismo?', None, None, None),
        ('temas/la-insustancialidad-del-amor-un-esbozo-de-la-perspectiva-interconductual-del-amo', 'Por definir', 'La insustancialidad del amor', None, None, None),
    ]),
])

sec('analisis-contingencial', 'III. Análisis Contingencial', 'Serie sobre el Análisis Contingencial: introducción, bibliografía, los cinco pasos con su ejemplo y notas de cierre.', [
    g('introduccion', 'Introducción', 'Qué es el Análisis Contingencial y en qué bibliografía se sustenta.', [
        ('analisis-contingencial/analisis-contingencial-ac-la-clave-para-una-practica-psicologica-verdaderamente', 'Concepto', 'Análisis Contingencial (AC): ¿la clave para una práctica psicológica científica?', None, None, None),
        ('analisis-contingencial/bibliografia-que-sustenta-el-analisis-contingencial', 'Libro', 'Bibliografía que sustenta el Análisis Contingencial', None, None, None),
    ]),
    g('pasos', 'Pasos 1 a 5', 'Los cinco pasos del análisis, cada uno con su ejemplo.', [
        ('analisis-contingencial/1-analisis-microcontingencial', 'Paso', 'Paso 1. Análisis microcontingencial', 'Análisis Contingencial', 1, 5),
        ('analisis-contingencial/1-5-ejemplo-de-los-elementos-microcontingencial', 'Ejemplo', 'Paso 1.5. Ejemplo de los elementos microcontingenciales', 'Análisis Contingencial', 1, 5),
        ('analisis-contingencial/2-analisis-macro-contingencial', 'Paso', 'Paso 2. Análisis macrocontingencial', 'Análisis Contingencial', 2, 5),
        ('analisis-contingencial/2-5-1-ejemplo-de-los-elementos-macrocontingencial', 'Ejemplo', 'Paso 2.5.1. Ejemplo de los elementos macrocontingenciales', 'Análisis Contingencial', 2, 5),
        ('analisis-contingencial/2-5-2-ejemplo-de-la-valoracion-usando-la-matriz-macro-contingencial', 'Ejemplo', 'Paso 2.5.2. Ejemplo de la valoración con la matriz macrocontingencial', 'Análisis Contingencial', 2, 5),
        ('analisis-contingencial/interludio-respiren-ahorita-seguimos-con-el-ac', 'Nota', 'Interludio', None, None, None),
        ('analisis-contingencial/3-analisis-de-la-genesis-del-comportamiento-problema', 'Paso', 'Paso 3. Análisis de la génesis del comportamiento (problema)', 'Análisis Contingencial', 3, 5),
        ('analisis-contingencial/3-3-comentario-sobre-la-genesis-antes-de-continuar', 'Comentario', 'Paso 3.3. Comentario sobre la génesis', 'Análisis Contingencial', 3, 5),
        ('analisis-contingencial/entonces-cual-es-el-genesis-del-comportamiento-mi-aris', 'Comentario', '¿Entonces cuál es la génesis del comportamiento?', 'Análisis Contingencial', 3, 5),
        ('analisis-contingencial/4-analisis-de-soluciones', 'Paso', 'Paso 4. Análisis de soluciones', 'Análisis Contingencial', 4, 5),
        ('analisis-contingencial/4-2-ejemplo-de-la-valoracion-usando-la-matriz-macro-contingencial', 'Ejemplo', 'Paso 4.2. Ejemplo de la valoración con la matriz macrocontingencial', 'Análisis Contingencial', 4, 5),
        ('analisis-contingencial/5-seleccion-diseno-aplicacion-y-evaluacion-de-las-estrategias-de-intervencion', 'Paso', 'Paso 5. Selección, diseño, aplicación y evaluación de las estrategias de intervención', 'Análisis Contingencial', 5, 5),
    ]),
    g('notas', 'Notas y cierre', 'Aclaraciones posteriores y mensaje de cierre de la serie.', [
        ('analisis-contingencial/parentesis', 'Nota', 'Paréntesis: el libro en mejor calidad', None, None, None),
        ('analisis-contingencial/estimada-comunidad', 'Nota', 'Estimada comunidad (cierre de la serie)', None, None, None),
    ]),
])

N3 = 'Nivel 3. Contactos funcionales'
sec('ribes', 'IV. Ribes', 'Publicaciones sobre Emilio Ribes y su Teoría de la Psicología (TP): biografía, actualizaciones conceptuales, los cuatro niveles de la obra, corolarios y reflexiones.', [
    g('biografia', 'Biografía', 'La vida y obra de Emilio Ribes.', [
        ('ribes/mini-biografia-de-emilio-ribes', 'Historia', 'Mini biografía de Emilio Ribes', None, None, None),
        ('ribes/dato-random-sobre-emilio-ribes', 'Por definir', 'Dato curioso sobre Emilio Ribes', None, None, None),
    ]),
    g('actualizaciones', 'Actualizaciones conceptuales', 'Los conceptos de Kantor que Ribes actualiza, con los diagramas RB-1 y RB-2.', [
        ('ribes/teoria-de-la-psicologia-tp', 'Concepto', 'Actualizaciones conceptuales (parte I)', 'Actualizaciones conceptuales', 1, 3),
        ('ribes/teoria-de-la-psicologia-tp-2', 'Concepto', 'Actualizaciones conceptuales (parte II)', 'Actualizaciones conceptuales', 2, 3),
        ('ribes/teoria-de-la-psicologia-tp-3', 'Concepto', 'Actualizaciones conceptuales (parte III)', 'Actualizaciones conceptuales', 3, 3),
        ('diagramas/diagrama-rb-1', 'Comentario', 'Diagrama RB-1', 'Diagramas', 1, 2),
        ('diagramas/diagrama-rb-2', 'Comentario', 'Diagrama RB-2', 'Diagramas', 2, 2),
    ]),
    g('la-obra', 'La obra: plan y primer capítulo', 'El plan de revisión de Teoría de la Psicología, su primer capítulo y un artículo recomendado.', [
        ('ribes/teoria-de-la-psicologia', 'Concepto', 'Teoría de la Psicología: plan de revisión', None, None, None),
        ('ribes/primer-capitulo-de-teoria-de-la-psicologia-tp', 'Concepto', 'Primer capítulo de Teoría de la Psicología', None, None, None),
        ('ribes/la-funcion-logica-del-medio-de-contacto', 'Artículo', 'La función lógica del medio de contacto', None, None, None),
    ]),
    g('nivel-1', 'Nivel 1. Marco fundacional', 'Modelo interconductual, interconducta, contingencias y desligamiento funcional.', [
        ('ribes/nivel-1-marco-fundacional', 'Concepto', 'Nivel 1 · Parte 1. Modelo interconductual (1 de 3)', 'Nivel 1. Marco fundacional', 1, 6),
        ('ribes/nivel-1-marco-fundacional-2', 'Concepto', 'Nivel 1 · Parte 2. Modelo interconductual (2 de 3)', 'Nivel 1. Marco fundacional', 2, 6),
        ('ribes/nivel-1-marco-fundacional-3', 'Concepto', 'Nivel 1 · Parte 3. Modelo interconductual (3 de 3)', 'Nivel 1. Marco fundacional', 3, 6),
        ('ribes/nivel-1-marco-fundacional-4', 'Concepto', 'Nivel 1 · Parte 4. Interconducta: lo psicológico', 'Nivel 1. Marco fundacional', 4, 6),
        ('ribes/nivel-1-marco-fundacional-5', 'Concepto', 'Nivel 1 · Parte 5. Contingencia de ocurrencia y de función', 'Nivel 1. Marco fundacional', 5, 6),
        ('ribes/nivel-1-marco-fundacional-6', 'Concepto', 'Nivel 1 · Parte 6. Desligamiento funcional', 'Nivel 1. Marco fundacional', 6, 6),
        ('ribes/ejemplo-del-diagrama', 'Ejemplo', 'Ejemplo del diagrama (la ducha con toallitas húmedas)', None, None, None),
    ]),
    g('nivel-2', 'Nivel 2. Categorías explicativas', 'Las causas aristotélicas y su actualización en la teoría.', [
        ('ribes/nivel-2-categorias-explicativas', 'Concepto', 'Nivel 2 · Parte 1. Las causas aristotélicas', 'Nivel 2. Categorías explicativas', 1, 2),
        ('ribes/nivel-2-categorias-explicativas-2', 'Concepto', 'Nivel 2 · Parte 2. Actualización conceptual', 'Nivel 2. Categorías explicativas', 2, 2),
        ('ribes/ahora-vamos-paso-a-paso-para-explicar', 'Comentario', 'Nivel 2, paso a paso: la mediación', None, None, None),
    ]),
    g('nivel-3', N3, 'Los cinco contactos funcionales, su contraste con otros paradigmas y sus ejemplos.', [
        ('ribes/nivel-3-contactos-funcionales', 'Concepto', 'Nivel 3 · Parte 1. Preámbulo', N3, 1, 11),
        ('ribes/nivel-3-contactos-funcionales-2', 'Concepto', 'Nivel 3 · Parte 2. Comportamiento biológico, ecológico y psicológico', N3, 2, 11),
        ('ribes/nivel-3-contactos-funcionales-3', 'Concepto', 'Nivel 3 · Parte 3. Contingencias de acoplamiento', N3, 3, 11),
        ('ribes/ejemplo-laxo-con-animales', 'Ejemplo', 'Acoplamiento: ejemplo laxo con animales', N3, 3, 11),
        ('ribes/ejemplo-simple-del-acoplamiento-con-comportamiento-humano', 'Ejemplo', 'Acoplamiento: ejemplo simple con comportamiento humano', N3, 3, 11),
        ('ribes/ejemplo-complejo-del-acoplamiento-con-interacciones-linguisticas', 'Ejemplo', 'Acoplamiento: ejemplo complejo con interacciones lingüísticas', N3, 3, 11),
        ('ribes/nivel-3-contactos-funcionales-4', 'Concepto', 'Nivel 3 · Parte 4. Contraste: condicionamiento clásico', N3, 4, 11),
        ('ribes/nivel-3-contactos-funcionales-5', 'Concepto', 'Nivel 3 · Parte 5. Contingencias de alteración', N3, 5, 11),
        ('ribes/ejemplo-laxo-con-animales-2', 'Ejemplo', 'Alteración: ejemplo laxo con animales', N3, 5, 11),
        ('ribes/ejemplo-simple-de-alteracion-con-comportamiento-humano', 'Ejemplo', 'Alteración: ejemplo simple con comportamiento humano', N3, 5, 11),
        ('ribes/ejemplo-complejo-de-alteracion-con-interacciones-linguisticas', 'Ejemplo', 'Alteración: ejemplo complejo con interacciones lingüísticas', N3, 5, 11),
        ('ribes/nivel-3-contactos-funcionales-6', 'Concepto', 'Nivel 3 · Parte 6. Contraste: condicionamiento operante', N3, 6, 11),
        ('ribes/nivel-3-contactos-funcionales-7', 'Concepto', 'Nivel 3 · Parte 7. Contacto de comparación', N3, 7, 11),
        ('ribes/ejemplo-laxo-con-animales-3', 'Ejemplo', 'Comparación: ejemplo laxo con animales', N3, 7, 11),
        ('ribes/ejemplo-humano-sin-interaccion-linguistica', 'Ejemplo', 'Comparación: ejemplo humano sin interacción lingüística', N3, 7, 11),
        ('ribes/nivel-3-contactos-funcionales-8', 'Concepto', 'Nivel 3 · Parte 8. Contraste: Gestalt, TMR y equivalencia de estímulos', N3, 8, 11),
        ('ribes/nivel-3-contactos-funcionales-9', 'Concepto', 'Nivel 3 · Parte 9. Contacto de extensión', N3, 9, 11),
        ('ribes/ejemplo-del-contacto-de-extension', 'Ejemplo', 'Extensión: ejemplo', N3, 9, 11),
        ('ribes/nivel-3-contactos-funcionales-10', 'Concepto', 'Nivel 3 · Parte 10. Contacto de transformación', N3, 10, 11),
        ('ribes/ejemplo-del-contacto-de-transformacion', 'Ejemplo', 'Transformación: ejemplo', N3, 10, 11),
        ('ribes/una-ultima-cosa-que-aclarar-sobre-el-contacto-de-extension-y-de-transformacion', 'Comentario', 'Aclaración sobre los contactos de extensión y transformación', N3, 10, 11),
        ('ribes/ejemplo-final-final-ahora-este-si-es-el-ejemplo-maximo-final-definitivo-asdasdas', 'Ejemplo', 'Ejemplo final integrador', N3, 10, 11),
        ('ribes/nivel-3-contactos-funcionales-11', 'Concepto', 'Nivel 3 · Parte 11. Contraste con extensión y transformación', N3, 11, 11),
    ]),
    g('nivel-4', 'Nivel 4. Factores adicionales y medidas molares', 'Factores que configuran el campo, dimensiones molares y un capítulo extra sobre sentimientos morales.', [
        ('ribes/nivel-4-factores-adicionales-y-medidas-molares', 'Concepto', 'Nivel 4 · Parte 1. Factores adicionales que configuran el campo', 'Nivel 4. Factores adicionales', 1, 4),
        ('ribes/nivel-4-factores-adicionales-y-medidas-molares-2', 'Concepto', 'Nivel 4 · Parte 2. Dimensiones del campo', 'Nivel 4. Factores adicionales', 2, 4),
        ('ribes/nivel-4-factores-adicionales-y-medidas-molares-3', 'Concepto', 'Nivel 4 · Parte 3. Relación con los contactos funcionales', 'Nivel 4. Factores adicionales', 3, 4),
        ('ribes/nivel-4-factores-adicionales-y-medidas-molares-4', 'Concepto', 'Nivel 4 · Parte 4. Capítulo extra: sentimientos morales y micro y macrocontingencias', 'Nivel 4. Factores adicionales', 4, 4),
    ]),
    g('corolarios', 'Corolarios y reflexiones', 'Los libros complementarios TP2 y TP3 y la colección de textos de Ribes.', [
        ('ribes/libro-tp-colorarios-tp2', 'Comentario', 'Libro: TP Corolarios (TP2)', None, None, None),
        ('ribes/libro-tp-reflexiones-ultimas-tp3', 'Comentario', 'Libro: TP Reflexiones últimas (TP3)', None, None, None),
        ('ribes/coleccion-de-papers-y-libros-de-emilio-ribes', 'Enlace', 'Colección de papers y libros de Emilio Ribes', None, None, None),
    ]),
    g('avisos', 'Avisos del canal', 'Mensajes del administrador publicados durante la serie.', [
        ('ribes/una-disculpota-semana-dificil-pero-ya-volvemos-a-subir-contenido', 'Aviso', 'Una disculpa: semana difícil', None, None, None),
        ('ribes/buenos-dias-a-todos', 'Aviso', 'Buenos días a todos (año nuevo)', None, None, None),
        ('ribes/disculpen-todas-las-notificaciones', 'Aviso', 'Disculpen todas las notificaciones', None, None, None),
        ('ribes/una-disculpa-ya-cambie-los-permisos', 'Aviso', 'Una disculpa: permisos corregidos', None, None, None),
    ]),
])

sec('roca', 'V. Roca', 'Publicaciones sobre Josep Roca i Balasch: biografía, Ciencia General y los niveles de «Psicología: una introducción teórica».', [
    g('biografia', 'Biografía', 'La vida y obra de Josep Roca i Balasch.', [
        ('roca/mini-biografia-de-joseph-roca-i-balasch', 'Historia', 'Mini biografía de Josep Roca i Balasch', None, None, None),
    ]),
    g('ciencia-general', 'Ciencia general', 'El ensayo sobre la Ciencia General.', [
        ('roca/pero-antes', 'Nota', '¡Pero antes! El ensayo de la Ciencia General', None, None, None),
    ]),
    g('la-obra', 'La obra', 'Términos clásicos actualizados y plan de revisión de «Psicología: una introducción teórica».', [
        ('roca/libro-psicologia-una-introduccion-teorica', 'Concepto', 'Libro: Psicología, una introducción teórica', None, None, None),
        ('roca/psicologia-una-introduccion-teorica', 'Concepto', 'Psicología, una introducción teórica: plan de revisión', None, None, None),
    ]),
    g('nivel-1', 'Nivel 1. Clasificación de las ciencias', 'Los tipos de conocimiento y de ciencias.', [
        ('roca/nivel-1-clasificacion-de-las-ciencias', 'Concepto', 'Nivel 1 · Parte 1. Clasificación de las ciencias', 'Nivel 1. Clasificación de las ciencias', 1, 2),
        ('roca/nivel-1-clasificacion-de-las-ciencias-2', 'Concepto', 'Nivel 1 · Parte 2. Comentario para repasar', 'Nivel 1. Clasificación de las ciencias', 2, 2),
    ]),
    g('nivel-2', 'Nivel 2. Conocimiento ordinario y diferencial', 'Conocimiento psicológico ordinario y psicología diferencial.', [
        ('roca/nivel-2-conocimiento-psicologico-ordinario-y-psicologia-diferencial', 'Concepto', 'Nivel 2. Conocimiento psicológico ordinario y psicología diferencial', None, None, None),
    ]),
    g('nivel-3', 'Nivel 3. Modelo de campo y taxonomía', 'El modelo de campo, sus postulados, el cuadro explicado y la taxonomía funcional.', [
        ('roca/nivel-3-el-modelo-de-campo', 'Concepto', 'Nivel 3 · Parte 1. El modelo de campo', 'Nivel 3. Modelo de campo', 1, 3),
        ('roca/nivel-3-postulados-explicativos-del-modelo-de-campo', 'Concepto', 'Nivel 3 · Parte 2. Postulados explicativos del modelo de campo', 'Nivel 3. Modelo de campo', 2, 3),
        ('roca/ahora-vamos-a-explicar-de-forma-sencilla-el-cuadro', 'Comentario', 'El cuadro, explicado de forma sencilla', None, None, None),
        ('roca/nivel-3-taxonomia-funcional-psicologica', 'Concepto', 'Nivel 3 · Parte 3. Taxonomía funcional psicológica', 'Nivel 3. Modelo de campo', 3, 3),
    ]),
    g('ejemplos', 'Ejemplos', 'Ejemplos didácticos de la sección.', [
        ('roca/ejemplos-didacticos', 'Ejemplo', 'Ejemplos didácticos', None, None, None),
    ]),
])

sec('cierre', 'Cierre', 'Publicaciones finales del canal: enlaces, aportes y despedida.', [
    g('cierre', 'Cierre del canal', 'Enlaces, el aporte de un colaborador y la despedida.', [
        ('cierre/enlaces', 'Enlace', 'Enlaces del canal', None, None, None),
        ('cierre/aporte-de-uno-de-los-colaboradores-jose-pachacama', 'Nota', 'Aporte de José Pachacama', None, None, None),
        ('cierre/felicidades', 'Nota', '¡Felicidades!', None, None, None),
        ('cierre/sobre-el-canal', 'Nota', 'Sobre el canal', None, None, None),
    ]),
])

sec('anexos', 'Anexos', 'Imágenes del canal sin título y matrices de anexo.', [
    g('imagenes', 'Imágenes', 'Galería de imágenes sin asignar a una entrada.', [
        ('anexos/imagenes', 'Galería', 'Imágenes y matrices de anexo', None, None, None),
    ]),
])

SECCIONES = S
