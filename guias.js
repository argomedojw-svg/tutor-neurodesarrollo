// Guías de lectura por parte del capítulo (escritas por el tutor, NO son texto del DSM).
// Se muestran al inicio de cada página del lector, antes del texto íntegro, que no se modifica.
// "f" es la familia (colores de lector-intro.js); "busca" son las ideas que conviene localizar al leer.
// Revisa cada guía contra el texto: si algo no coincide, manda el DSM.
const GUIA = {
 di: {f:'di', busca:[
  'Los <b>tres criterios</b> (A, B y C): qué se mide en cada uno y con qué tipo de evaluación.',
  'Los <b>tres dominios</b> del funcionamiento adaptativo (conceptual, social y práctico).',
  'Por qué la <b>gravedad</b> se define por el funcionamiento adaptativo y no por la cifra de CI.',
  'Cuándo se usa <b>retraso global del desarrollo</b> en vez de trastorno del desarrollo intelectual.']},
 com: {f:'com', busca:[
  'La diferencia entre <b>lenguaje</b>, <b>habla</b> y <b>comunicación</b>: es la llave para distinguir los cuatro trastornos que siguen.',
  'Qué trastornos forman esta familia y cuál queda para el caso <b>no especificado</b>.',
  'Por qué la evaluación debe tener en cuenta el <b>contexto cultural y lingüístico</b>.']},
 tl: {f:'com', busca:[
  'Las tres áreas del Criterio A: <b>vocabulario</b>, <b>estructura gramatical</b> y <b>discurso</b>.',
  'Que afecta tanto la <b>comprensión</b> como la <b>producción</b>, y qué implica eso para el pronóstico.',
  'Con qué se confunde (<b>diagnóstico diferencial</b>): variaciones normales (incluidos los dialectos), deficiencias auditivas o sensoriales, discapacidad intelectual, TEA, trastornos neurológicos y regresión del lenguaje.']},
 tsh: {f:'com', busca:[
  'Qué es un problema de <b>producción fonológica</b> y cómo se relaciona con la <b>inteligibilidad</b>.',
  'Qué causas deben <b>excluirse</b> (afecciones congénitas o adquiridas, como sordera o paladar hendido).',
  'Cómo se distingue de la <b>disartria</b>, del <b>mutismo selectivo</b> y de las variaciones normales del habla.']},
 tf: {f:'com', busca:[
  'La lista de <b>alteraciones de la fluidez</b> del Criterio A (repeticiones, prolongaciones, bloqueos, circunloquios…).',
  'El papel de la <b>ansiedad al hablar</b> y de las situaciones que empeoran o mejoran la fluidez.',
  'Qué ocurre con los casos de <b>inicio tardío</b> y con qué se hace el diagnóstico diferencial.']},
 tcs: {f:'com', busca:[
  'Las <b>cuatro deficiencias</b> del uso social de la comunicación (Criterio A).',
  'La regla clave frente al <b>TEA</b>: qué criterio, si está presente, cambia el diagnóstico.',
  'Por qué suele ser difícil diagnosticarlo en <b>niños muy pequeños</b>.']},
 tea: {f:'tea', busca:[
  'Cuántos síntomas exige cada criterio: los déficits de <b>comunicación social (A)</b> frente a los <b>patrones restrictivos y repetitivos (B)</b>.',
  'Por qué los síntomas pueden <b>no manifestarse del todo</b> hasta que las demandas sociales superan las capacidades (Criterio C).',
  'Cómo se registra la <b>gravedad</b> (por separado para A y B, según el apoyo) y qué <b>especificadores</b> hay.',
  'Cómo influyen el <b>sexo</b> y el <b>camuflaje</b> en la detección, y con qué se hace el diagnóstico diferencial.']},
 tdah: {f:'tdah', busca:[
  'Cuántos síntomas se piden en <b>inatención</b> y en <b>hiperactividad-impulsividad</b>, y qué cambia desde los 17 años.',
  'Los requisitos de <b>edad de inicio</b>, <b>duración</b> y <b>dos o más contextos</b>.',
  'Las tres <b>presentaciones</b> y cómo se especifica la <b>gravedad</b>.',
  'Qué otros cuadros pueden imitarlo (<b>diagnóstico diferencial</b>) y con cuáles concurre a menudo.']},
 tap: {f:'tap', busca:[
  'Por qué el Criterio A exige que las dificultades <b>persistan pese a intervenciones</b> dirigidas.',
  'Cómo se confirma que las aptitudes están <b>por debajo de lo esperado</b> (pruebas estandarizadas y evaluación clínica).',
  'Los tres <b>dominios</b> (lectura, expresión escrita, matemática) con sus subaptitudes, y la <b>gravedad</b>.',
  'Qué debe <b>excluirse</b>: discapacidad intelectual, problemas sensoriales, falta de oportunidades educativas, entre otros.']},
 tdc: {f:'mot', busca:[
  'Qué significa que la coordinación esté <b>muy por debajo</b> de lo esperado y cómo afecta la vida diaria.',
  'Qué causas deben <b>excluirse</b> (discapacidad intelectual, deficiencia visual, afecciones neurológicas del movimiento).',
  'Su <b>concurrencia</b> frecuente con otros trastornos del neurodesarrollo.']},
 tme: {f:'mot', busca:[
  'La definición: comportamiento motor <b>repetitivo</b>, aparentemente <b>guiado</b> y <b>sin objetivo</b>.',
  'Los <b>especificadores</b>: con o sin comportamiento autolesivo, y asociado a una afección o factor conocido.',
  'Cómo se distingue de los <b>tics</b>, del <b>TEA</b> y de los comportamientos repetitivos de otros trastornos.']},
 tic: {f:'mot', busca:[
  'La <b>jerarquía</b> de los tres trastornos: Tourette, tics motores o vocales persistente y tics provisional.',
  'Qué combina cada uno (tics <b>motores</b> y/o <b>vocales</b>) y cuánto <b>tiempo</b> exige.',
  'La <b>edad de inicio</b> requerida y qué causas deben excluirse.',
  'El <b>curso</b>: a qué edad suele aparecer el primer tic, cuándo alcanzan su mayor gravedad y qué ocurre en la adultez.']},
 otros: {f:'gen', busca:[
  'La diferencia entre <b>especificado</b> y <b>no especificado</b>: en el primero el clínico comunica el motivo.',
  'El <b>ejemplo</b> que da el texto para el caso especificado.']}
};
