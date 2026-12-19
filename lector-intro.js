// Capa didáctica de la introducción del capítulo (no modifica el texto del DSM, que vive en chapter.json).
// Cada entrada se aplica al párrafo con ese data-l. "key" son frases literales del párrafo que se resaltan en negrita;
// "tut" es la nota del tutor (escrita por mí, no es del DSM); "chk" son índices de tarjetas de la unidad "gen" de data.js
// que se muestran como autoevaluación después del párrafo.
const FAM = {
 gen:  {n:'Visión general',              c:'#2340c9'},
 di:   {n:'Desarrollo intelectual',      c:'#8b5cf6'},
 com:  {n:'Comunicación',                c:'#0d9488'},
 tea:  {n:'Espectro autista',            c:'#d97706'},
 tdah: {n:'TDAH',                        c:'#db2777'},
 tap:  {n:'Aprendizaje',                 c:'#0284c7'},
 mot:  {n:'Motores',                     c:'#ea580c'}
};
// Términos que enlazan con su unidad de estudio (solo la primera aparición por párrafo).
const KW = [
 ['trastorno del desarrollo intelectual','di'],['retraso general del desarrollo','di'],
 ['trastornos? del espectro autista','tea'],
 ['trastorno por déficit de atención/hiperactividad','tdah'],['TDAH','tdah'],
 ['trastorno específico del aprendizaje','tap'],
 ['trastorno del lenguaje','tl'],['trastorno del sonido del habla','tsh'],
 ['trastorno de la comunicación social','tcs'],['trastorno de la fluidez de inicio en la infancia','tf'],
 ['trastorno del desarrollo de la coordinación','tdc'],['trastorno de movimientos estereotipados','tme'],
 ['trastornos de tics','tic'],['trastorno de la Tourette','tic']
];
const INTRO_ENH = [
 {l:9, f:'gen', t:'Qué son: inicio temprano, síntomas y deterioro',
  key:['inicio en el período del desarrollo','la presencia tanto de síntomas como de deterioro funcional'],
  tut:'<b>En una frase:</b> aparecen mientras el cerebro se desarrolla, y tener síntomas no basta: tienen que afectar la vida diaria. <b>Metáfora:</b> la estatura es un continuo; ser bajo no es un diagnóstico, salvo que impida funcionar. Como los síntomas son dimensionales y no hay un corte natural con el desarrollo típico, el DSM pone el límite en el deterioro.',
  chk:[0]},
 {l:11, f:'gen', t:'Comorbilidad: rara vez vienen solos',
  key:['concurren frecuentemente entre sí','conductas más frecuentes o intensas'],
  tut:'<b>En una frase:</b> lo esperable es encontrar más de un trastorno a la vez, dentro y fuera del capítulo. <b>Metáfora:</b> son como las cerezas: al sacar una, suelen venir otras enganchadas. <b>Inferencia práctica (mía):</b> ante un TEA, evalúa también el desarrollo intelectual; ante un TDAH, el aprendizaje. El párrafo además avisa que algunos trastornos se definen por exceso de conductas, no solo por déficit.',
  chk:[4]},
 {l:13, f:'di', t:'Desarrollo intelectual y retraso general del desarrollo',
  key:['deficiencias del funcionamiento adaptativo','menores de 5 años'],
  tut:'<b>En una frase:</b> el déficit intelectual tiene que traducirse en dificultades para desenvolverse en la vida diaria. <b>Metáfora:</b> el retraso general del desarrollo es un diagnóstico escrito a lápiz: se usa en menores de 5 años mientras no se los puede evaluar con fiabilidad, y se revisa después. Si la causa es una lesión cerebral adquirida en el desarrollo, puede diagnosticarse además un trastorno neurocognitivo.'},
 {l:15, f:'com', t:'Trastornos de la comunicación: cuatro capas',
  key:['lenguaje, el habla y la comunicación social, respectivamente','no se explican mejor por'],
  tut:'<b>En una frase:</b> cuatro trastornos, cada uno en una capa distinta de la comunicación. <b>Metáfora:</b> en una canción, el lenguaje es la letra (vocabulario y gramática), el habla es la pronunciación de cada sonido, la fluidez es el ritmo y la comunicación social es saber cuándo, a quién y cómo cantarla. <b>Clave de examen:</b> la comunicación social solo se diagnostica si no la explica mejor un TEA, un trastorno del desarrollo intelectual o un déficit del lenguaje estructural.'},
 {l:19, f:'tea', t:'Espectro autista: dos dominios obligatorios',
  key:['patrones de comportamiento, intereses o actividades de tipo restrictivo o repetitivo','basándose en la información histórica'],
  tut:'<b>En una frase:</b> hacen falta los dos dominios, el sociocomunicativo y el de conductas restrictivas o repetitivas. <b>Metáfora:</b> una llave de dos dientes: si falta uno, la cerradura no abre (sin el segundo, piensa en trastorno de la comunicación social). <b>Detalle fino:</b> los criterios pueden cumplirse con la historia, porque el enmascaramiento oculta síntomas, pero el deterioro tiene que ser actual.'},
 {l:21, f:'tea', t:'Espectro autista: especificadores y el fin del Asperger',
  key:['individualizar el diagnóstico','trastorno de Asperger'],
  tut:'<b>En una frase:</b> el TEA es una sola categoría y los especificadores describen a cada persona. <b>Metáfora:</b> en lugar de cajones separados (como los trastornos separados del DSM-IV), hay un solo cajón con casillas que marcar: intelecto, lenguaje, causa conocida, condiciones asociadas y gravedad. Por eso el Asperger desaparece como diagnóstico.',
  chk:[7]},
 {l:23, f:'tdah', t:'TDAH: inatención e hiperactividad-impulsividad',
  key:['incompatibles con la edad o el nivel del desarrollo','persiste hasta la edad adulta'],
  tut:'<b>En una frase:</b> el problema no es distraerse o moverse, sino hacerlo mucho más de lo esperable para la edad. <b>Metáfora:</b> la regla de medir es la edad: un niño de 4 años que no se queda quieto 40 minutos es lo normal; uno de 12, quizá no. No es solo infantil: a menudo persiste en la adultez.'},
 {l:25, f:'tap', t:'Trastorno específico del aprendizaje',
  key:['muy por debajo de la media para su edad','esfuerzos extraordinarios'],
  tut:'<b>En una frase:</b> dificultad persistente en lectura, escritura o matemáticas que no se explica por la capacidad intelectual general. <b>Metáfora:</b> un auto con buen motor y una rueda pinchada: avanza, pero con un esfuerzo desproporcionado. En personas muy capaces puede pasar inadvertido hasta que las exigencias, como un examen cronometrado, superan sus estrategias.'},
 {l:27, f:'mot', t:'Trastornos motores: coordinación, estereotipias y tics',
  key:['súbitos, rápidos, recurrentes, no rítmicos y estereotipados','al menos 1 año'],
  tut:'<b>En una frase:</b> tres problemas motores distintos: torpeza, movimientos repetitivos sin objetivo aparente y tics. <b>Metáfora para no confundirlos:</b> la coordinación es tocar mal un instrumento; la estereotipia es tamborilear el mismo ritmo una y otra vez; el tic es un estornudo de movimiento, súbito y sin ritmo.'},
 {l:31, f:'gen', t:'Especificadores del capítulo',
  key:['especificadores de gravedad','sintomatología actual'],
  tut:'<b>En una frase:</b> los especificadores afinan el diagnóstico en tres ejes: gravedad, síntomas actuales y causa conocida. <b>Truco (mío):</b> el TDAH y el aprendizaje están en las dos primeras listas; el TEA y las estereotipias, en la primera y la tercera. Si recuerdas esas dos parejas, solo te faltan el desarrollo intelectual (gravedad) y los tics persistentes (síntomas actuales).',
  chk:[1,2,3]}
];
// Relaciones del diagrama (párrafos 2 y 7 de la introducción).
const INTRO_LINKS = {
 inner:[['tea','di'],['tdah','tap']],
 outer:[['com','Ansiedad'],['tea','Ansiedad'],['tdah','T. negativista desafiante'],['tdah','T. de conducta'],['mot','TOC (tics)']]
};
