image bg_jmg_green = "images/ui/journal_minigame/background.jpg"

image bg_jmg_red = "images/ui/journal_minigame/background_finaljm.jpg"


image bg_jmg_green_end = "images/ui/journal_minigame/end_green.jpg"
image bg_jmg_red_end = "images/ui/journal_minigame/end_red.jpg"

init python:


    from random import randint
    import time


    journal_day = 0
    timer_length = 75
    total_questions = 5


    days = {}

    if (persistent.current_lang == "Spanish"):
        
        days["0"] = [
                    ["Mi mejor amigo, con quien me encontré en la entrada del campamento se llama...", "HIRO", "Keitaro"],
                    ["Fue el líder de tropa que me dio la bienvenida al campamento.", "YOSHINORI", "Keitaro"],
                    ["Uso este dispositivo para capturar y guardar mis recuerdos.", "CAMARA", "Keitaro"],
                    ["¿Quién nos dio el tour de bienvenida el primer día del campamento?", "NATSUMI", "Keitaro"],
                    ["¿Quién estaba haciendo un escándalo en el comedor el primer día del campamento?", "YOICHI", "Keitaro"],
                    ["¿Como se llaman las reglas especiales de Camp Buddy?", "LEY BUDDY", "Keitaro"],
                    ["Ella es la asistente de los líderes de tropa.", "YURI", "Keitaro"],
                    ["La Srta. Yuri nos llamó a Hiro y a mí su…", "OTP", "Keitaro"],
                    ["Él es el chef del campamento y ayudante general.", "AIDEN", "Keitaro"],
                    ["Es el tipo pelirrojo a quien en verdad le desagrado.", "TAIGA", "Keitaro"],
                    ["El tipo atrevido con cabello rizado se llama...", "EDUARD", "Keitaro"],
                    ["Nuestra primera tarea fue empacar nuestras...", "MOCHILAS", "Keitaro"],
                    ["El apodo que Yoichi le puso a ____ es Cabeza de Antorcha.", "HIRO", "Keitaro"]]
        
        
        days["1"] = [
                    ["Para nuestra primera actividad al aire libre, fuimos a…", "ACAMPAR", "Keitaro"],
                    ["Empezamos nuestra caminata y cruzamos a través del…", "BOSQUE", "Keitaro"],
                    ["Vimos la puesta de sol al final de nuestra...", "CAMINATA", "Keitaro"],
                    ["¿De qué animal es la cola que el Cabeza de Antorcha usa como llavero?", "MAPACHE", "Yoichi"],
                    ["Si combinas malvaviscos, chocolate y galletas, obtienes…", "SMORES", "Hiro"],
                    ["Usé esto para encender la fogata.", "PEDERNAL", "Natsumi"],
                    ["En nuestra primera noche acampando, aprendí a armar una…", "TIENDA", "Hunter"],
                    ["¡Conocí al fundador de Camp Buddy! Su nombre es…", "GORO", "Keitaro"],
                    ["¿Qué me dio la Srta. Yuri para escribir en el mis recuerdos?", "DIARIO", "Keitaro"],
                    ["¿Quién es el chico que usa audífonos todo el tiempo?", "SETO", "Keitaro"],
                    ["¿Quién es el chico de pelo blanco que estaba con Seto?", "FELIX", "Keitaro"],
                    ["El apodo de Chico Lobo se lo puse a…", "YOICHI", "Hiro"],
                    ["Obtuve la insignia de ratón de biblioteca por leer...", "LIBROS", "Hunter"],
                    ["¡Robé esto de la ropa de Don Perfecto!", "CALZONES", "Yoichi"],
                    ["Uso esto todo el tiempo para mostrar mis insignias.", "BANDA", "Natsumi"]]
        
        
        days["2"] = [
                    ["Ayudamos al medio ________ en el Día de la naturaleza", "AMBIENTE", "Keitaro"],
                    ["¿Quién se encargó de las actividades cuando el líder de tropa Yoshi no estaba?", "YURI", "Keitaro"],
                    ["En el baño, fui molestado por Eduard, Lee, y…", "TAIGA", "Keitaro"],
                    ["Le dije al Sr. Goro que vine a Camp Buddy para crear los mejores ________.", "RECUERDOS", "Keitaro"],
                    ["El líder de tropa Yoshi trabajó muy duro para crear la _____ de obstáculos", "PISTA", "Keitaro"],
                    ["La actividad al aire libre fue cancelada a causa de la…", "LLUVIA", "Keitaro"],
                    ["después de empaparme, tomé una _______ con todos.", "DUCHA", "Keitaro"],
                    ["El campamento sufrió de un ________ a causa de la tormenta eléctrica.", "APAGON", "Keitaro"],
                    ["¿Qué tipo de historias contamos cuando no había luz?", "TERROR", "Keitaro"],
                    ["¿Quién vino a nuestra cabaña después de escuchar fuertes gritos?", "GORO", "Keitaro"]]
        
        
        days["3"] = [
                    ["La noche anterior al festival deportivo, tuve una seria charla con el líder de tropa…", "YOSHINORI", "Keitaro"],
                    ["¿Quién estuvo en una pelea en el incidente del año pasado?", "TAIGA", "Keitaro"],
                    ["Taiga y yo hicimos una _______ de quién ganaría la competencia.", "APUESTA", "Keitaro"],
                    ["Tuvimos el festival deportivo en la _____ de obstáculos", "PISTA", "Keitaro"],
                    ["¿Quién fue el anfitrión del festival deportivo?", "AIDEN", "Keitaro"],
                    ["Nuestro participante en la carrera de obstáculos fue…", "HIRO", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de natación?", "NATSUMI", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de escalada?", "HUNTER", "Keitaro"],
                    ["Tuve que escalar esto en mi carrera!", "CUERDA", "Keitaro"],
                    ["¿Contra quién compitió Hiro?", "LEE", "Keitaro"],
                    ["Hunter compitió contra…", "FELIX", "Keitaro"],
                    ["¡Él fue el oponente de Natsumi!", "SETO", "Keitaro"],
                    ["Mi oponente en la carrera fue…", "TAIGA", "Keitaro"],
                    ["Después del festival deportivo, los líderes de tropa nos ordenaron…", "LIMPIAR", "Keitaro"],
                    ["Yoichi compitió contra…", "EDUARD", "Keitaro"]]
        
        
        days["4"] = [
                    ["¿Quién nos pidió qué empacaramos nuestros trajes de baño para el viaje a la playa?", "YOSHINORI", "Keitaro"],
                    ["Fuimos de vacaciones a la…", "PLAYA", "Keitaro"],
                    ["Tomamos un descanso de nuestra caminata en los...", "CAMPOS", "Keitaro"],
                    ["¡La mamá de Hiro solía hacer sándwiches…!", "CLUBHOUSE", "Keitaro"],
                    ["Mientras tomábamos un descanso, Natsumi me dio una botella de…", "AGUA", "Keitaro"],
                    ["¿Qué tipo de traje de baño usaba Hiro?", "SHORTS", "Keitaro"],
                    ["Natsumi usaba estos en su cabeza mientras nadaba.", "GOGGLES", "Keitaro"],
                    ["¡El apodo que Yoichi le puso a ____ es Nalguitas!", "AIDEN", "Keitaro"],
                    ["¿Quién jugaba con una pistola de agua hoy?", "HIRO", "Keitaro"],
                    ["¿Qué dijo Hiro que íbamos a recoger en el bosque?", "MORAS", "Keitaro"]]
        
        
        days["5"] = [
                    ["¿Quién hizo todas nuestras insignias?", "YOSHINORI", "Keitaro"],
                    ["¡Hiro ganó esta insignia!", "COCINA", "Keitaro"],
                    ["¿Cuál es el título del juego de Seto?", "BACCHIKOI", "Keitaro"],
                    ["¿Qué tipo de pescado cociné con Hiro?", "CABALLA", "Keitaro"],
                    ["Esto se perdió de entre mis cosas.", "CAMARA", "Keitaro"],
                    ["¿A quién vimos salir de nuestra tienda?", "TAIGA", "Keitaro"],
                    ["¿Quién estaba en la foto vergonzosa?", "GORO", "Keitaro"],
                    ["Cuando nos perdimos en el bosque, Hiro y yo nos caímos en una…", "FOSA", "Keitaro"],
                    ["¡Hiro usa esto en el cabello todo el tiempo!", "BROCHE", "Keitaro"],
                    ["¡Él nos sacó de la fosa!", "AIDEN", "Keitaro"]]
        
        
        days["6"] = [
                    ["¿Qué agarramos de la oficina?", "FOTO", "Hiro"],
                    ["¿En dónde discutimos sobre las pistas de nuestra investigación? ", "MUELLE", "Natsumi"],
                    ["Keitaro convenció a ____ de darle otra oportunidad a Taiga.", "GORO", "Hunter"],
                    ["El tarado que en verdad tomó la foto fue…", "TAIGA", "Yoichi"],
                    ["Para el ejercicio físico, Hiro hizo pareja con…", "YOICHI", "Natsumi"],
                    ["¿Quién se volvió un líder de tropa oficial durante la actividad física?", "AIDEN", "Hunter"],
                    ["Cuidé a Keitaro cuando le dio una…", "FIEBRE", "Hiro"],
                    ["¡Estamos haciendo una campaña para recolectar ______ para el campamento!", "FONDOS", "Taiga"],
                    ["Cabeza de Antorcha y Chico Rana están horneando…", "GALLETAS", "Yoichi"],
                    ["Estamos arreglando este diario para…", "KEITARO", "Taiga"]]
        
        
        days["7"] = [
                    ["La noche anterior al festival deportivo, tuve una seria charla con el líder de tropa…", "YOSHINORI", "Keitaro"],
                    ["¿Quién estuvo en una pelea en el incidente del año pasado?", "TAIGA", "Keitaro"],
                    ["Taiga y yo hicimos una _______ de quién ganaría la competencia.", "APUESTA", "Keitaro"],
                    ["Tuvimos el festival deportivo en la _____ de obstáculos", "PISTA", "Keitaro"],
                    ["¿Quién fue el anfitrión del festival deportivo?", "AIDEN", "Keitaro"],
                    ["Nuestro participante en la carrera de obstáculos fue…", "HIRO", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de natación?", "NATSUMI", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de escalada?", "HUNTER", "Keitaro"],
                    ["Tuve que escalar esto en mi carrera!", "CUERDA", "Keitaro"],
                    ["¿Contra quién compitió Hiro?", "LEE", "Keitaro"],
                    ["Hunter compitió contra…", "FELIX", "Keitaro"],
                    ["¡Él fue el oponente de Natsumi!", "SETO", "Keitaro"],
                    ["Mi oponente en la carrera fue…", "TAIGA", "Keitaro"],
                    ["Después del festival deportivo, los líderes de tropa nos ordenaron…", "LIMPIAR", "Keitaro"],
                    ["Yoichi compitió contra…", "EDUARD", "Keitaro"]]
        
        
        days["8"] = [
                    ["¿Quién nos pidió qué empacaramos nuestros trajes de baño para el viaje a la playa?", "YOSHINORI", "Keitaro"],
                    ["Fuimos de vacaciones a la…", "PLAYA", "Keitaro"],
                    ["Tomamos un descanso de nuestra caminata en los…", "CAMPOS", "Keitaro"],
                    ["Las únicas personas que sabemos de Yuki somos Yoichi, _________ y yo.", "YOSHINORI", "Keitaro"],
                    ["De camino a la playa, ¿quién nos siguió en el bosque?", "YUKI", "Keitaro"],
                    ["La Srta. Yuri dijo que el traje de baño de Yoichi lo hacía verse…", "GRUESO", "Keitaro"],
                    ["Yoichi le puso el apodo de Bola de Nieve a...", "FELIX", "Keitaro"],
                    ["¡El apodo que Yoichi le puso a ____ es Nalguitas!", "AIDEN", "Keitaro"],
                    ["Yoichi tuvo una _________ por no ponerse bloqueador solar.", "QUEMADURA", "Keitaro"],
                    ["Yoichi obligó a _____ a nadar con nosotros cuando empezó a quejarse.", "FELIX", "Keitaro"]]
        
        
        days["9"] = [
                    ["¿Quién hizo todas nuestras insignias?", "YOSHINORI", "Keitaro"],
                    ["¿Qué tipo de insignia consiguió Yoichi al cargarme?", "MUSCULOS", "Keitaro"],
                    ["¿A Quién estaba Yoichi buscando cuando nos despertamos en la playa?", "YUKI", "Keitaro"],
                    ["¿A quién vimos salir de nuestra tienda?", "TAIGA", "Keitaro"],
                    ["Tomé una ____ de Yoichi junto a las rocas para mi actividad para obtener insignias.", "FOTO", "Keitaro"],
                    ["El líder de tropa Yoshi nos invitó a nadar de…", "NOCHE", "Keitaro"],
                    ["La persona que nos dijo que teníamos que irnos de la playa fue…", "GORO", "Keitaro"],
                    ["Fuimos capaces de encontrar a Yuki gracias a que su _____ estaba colgado en un arbusto.", "COLLAR", "Keitaro"],
                    ["Encontramos a Yuki escondida en una…", "CUEVA", "Keitaro"],
                    ["Cuando enfermé, mis amigos me llevaron a la cabaña a...", "DORMIR", "Keitaro"]]
        
        
        days["10"] = [
                    ["¿En dónde discutimos sobre las pistas de nuestra investigación?", "MUELLE", "Natsumi"],
                    ["¿Qué agarramos de la oficina?", "FOTO", "Hiro"],
                    ["Descubrí que _________ le da bocadillos a Yuki de vez en cuando.", "YOSHINORI", "Yoichi"],
                    ["Yoichi engañó a _______ para que nos despertara temprano a todos. ", "NATSUMI", "Hunter"],
                    ["¿Con quién luchó Yoichi en nuestro ejercicio físico?", "HIRO", "Natsumi"],
                    ["Chico Lobo acaparó todas las ________ que Bro-Aiden y yo horneamos.", "GALLETAS", "Hiro"],
                    ["¡Estamos haciendo una campaña para recolectar ______ para el campamento!", "FONDOS", "Taiga"],
                    ["¿Quién coqueteó con Yoichi mientras yo estaba dibujando?", "EDUARD", "Hunter"],
                    ["¡Vaquero a Pelo actuó como una _______ para ayudarnos a practicar!", "VIEJITA", "Yoichi"],
                    ["Estamos arreglando este diario para…", "KEITARO", "Taiga"]]
        
        
        days["11"] = [
                    ["La noche anterior al festival deportivo, tuve una seria charla con el líder de tropa…", "YOSHINORI", "Keitaro"],
                    ["¿Quién estuvo en una pelea en el incidente del año pasado?", "TAIGA", "Keitaro"],
                    ["Taiga y yo hicimos una _______ de quién ganaría la competencia.", "APUESTA", "Keitaro"],
                    ["Tuvimos el festival deportivo en la _____ de obstáculos", "PISTA", "Keitaro"],
                    ["¿Quién fue el anfitrión del festival deportivo?", "AIDEN", "Keitaro"],
                    ["Nuestro participante en la carrera de obstáculos fue…", "HIRO", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de natación?", "NATSUMI", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de escalada?", "HUNTER", "Keitaro"],
                    ["Tuve que escalar esto en mi carrera!", "CUERDA", "Keitaro"],
                    ["¿Contra quién compitió Hiro?", "LEE", "Keitaro"],
                    ["Hunter compitió contra…", "FELIX", "Keitaro"],
                    ["¡Él fue el oponente de Natsumi!", "SETO", "Keitaro"],
                    ["Mi oponente en la carrera fue…", "TAIGA", "Keitaro"],
                    ["Después del festival deportivo, los líderes de tropa nos ordenaron…", "LIMPIAR", "Keitaro"],
                    ["Yoichi compitió contra…", "EDUARD", "Keitaro"]]
        
        
        days["12"] = [
                    ["Obtuve esta insignia gracias a mi boceto!", "ARTE", "Hunter"],
                    ["Hice un dibujo de _______ para la actividad para obtener insignias.", "KEITARO", "Hunter"],
                    ["¿Quién saltó al lago para salvar mi boceto?", "KEITARO", "Hunter"],
                    ["Cociné una ____ con Hiro cuando Keitaro estaba enfermo.", "SOPA", "Hunter"],
                    ["Natsumi me ayudó a lavar y limpiar esto.", "ROPA", "Hunter"],
                    ["¿Quién nos pidió qué empacaramos nuestros trajes de baño para el viaje a la playa?", "YOSHINORI", "Keitaro"],
                    ["Fuimos de vacaciones a la…", "PLAYA", "Keitaro"],
                    ["La Srta. Yuri dijo que Hunter parecía un ___ por su traje de baño.", "UKE", "Keitaro"],
                    ["Hunter y yo hicimos un castillo de…", "ARENA", "Keitaro"],
                    ["¿A qué quieren mis padres que me dedique en lugar de mi arte?", "NEGOCIOS", "Hunter"]]
        
        
        days["13"] = [
                    ["¿Quién estaba en la foto vergonzosa?", "GORO", "Hunter"],
                    ["¿Que vimos en el campo Hunter y yo?", "ESTRELLAS", "Keitaro"],
                    ["Pedí un _____ justo antes de la lluvia de meteoritos.", "DESEO", "Hunter"],
                    ["Fuimos a este lugar para hablar de nuestro plan para Keitaro.", "MUELLE", "Hunter"],
                    ["¿Qué fue lo que Hunter y los demás robaron de la oficina?", "FOTO", "Keitaro"],
                    ["La persona que tomó la vergonzosa foto fue", "TAIGA", "Keitaro"],
                    ["¿Cuáles son los tipos de artistas favoritos de Hunter?", "MANGA", "Keitaro"],
                    ["Mis padres los contratan para educarme.", "TUTORES", "Hunter"],
                    ["El Sr. Goro tiene estas colgadas en las paredes de su oficina.", "PINTURAS", "Keitaro"],
                    ["¡Hablamos con _____ para que se divirtiera más!", "FELIX", "Hunter"]]
        
        
        days["14"] = [
                    ["¡Estoy hacienda un ______ y un folleto para nuestra campaña de recolección de fondos!", "POSTER", "Hunter"],
                    ["¡El campamento está haciendo publicidad para conseguir más ________ el próximo año!", "RECLUTAS", "Natsumi"],
                    ["Hunter y Keitaro fueron a la ______ para buscar al Sr. Aiden.", "COCINA", "Hiro"],
                    ["¡Estamos haciendo una campaña para recolectar ______ para el campamento!", "FONDOS", "Taiga"],
                    ["Hunter probó las galletas que tenían forma de…", "CONEJITO", "Hiro"],
                    ["¿Qué maquina estaba descompuesta en la oficina?", "IMPRESORA", "Hunter"],
                    ["¿Quién dejó mi grupo para ir a arreglar la impresora?", "LEE", "Natsumi"],
                    ["Encontramos a Campanito y a Dinamita en el comedor en la noche trabajando en el…", "DIARIO", "Yoichi"],
                    ["Fue nuestro compañero en la actividad para hacer el folleto.", "EDUARD", "Hunter"],
                    ["Estamos arreglando este diario para…", "KEITARO", "Taiga"]]
        
        
        days["15"] = [
                    ["La noche anterior al festival deportivo, tuve una seria charla con el líder de tropa…", "YOSHINORI", "Keitaro"],
                    ["¿Quién estuvo en una pelea en el incidente del año pasado?", "TAIGA", "Keitaro"],
                    ["Taiga y yo hicimos una _______ de quién ganaría la competencia.", "APUESTA", "Keitaro"],
                    ["Tuvimos el festival deportivo en la _____ de obstáculos", "OBSTACULOS", "Keitaro"],
                    ["¿Quién fue el anfitrión del festival deportivo?", "AIDEN", "Keitaro"],
                    ["Nuestro participante en la carrera de obstáculos fue…", "HIRO", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de natación?", "NATSUMI", "Keitaro"],
                    ["¿Quién fue nuestro participante en la carrera de escalada?", "HUNTER", "Keitaro"],
                    ["Tuve que escalar esto en mi carrera!", "CUERDA", "Keitaro"],
                    ["¿Contra quién compitió Hiro?", "LEE", "Keitaro"],
                    ["Hunter compitió contra…", "FELIX", "Keitaro"],
                    ["¡Él fue el oponente de Natsumi!", "SETO", "Keitaro"],
                    ["Mi oponente en la carrera fue…", "TAIGA", "Keitaro"],
                    ["Después del festival deportivo, los líderes de tropa nos ordenaron…", "LIMPIAR", "Keitaro"],
                    ["Yoichi compitió contra…", "EDUARD", "Keitaro"]]
        
        
        days["16"] = [
                    ["¿Quién nos pidió qué empacaramos nuestros trajes de baño para el viaje a la playa?", "YOSHINORI", "Hiro"],
                    ["Ayudé al líder de tropa Yoshi a conseguir ______ para la fogata.", "MADERA", "Keitaro"],
                    ["Natsumi tiene un _______ mayor", "HERMANO", "Hunter"],
                    ["Fuimos de vacaciones a la…", "PLAYA", "Hiro"],
                    ["Tomamos un descanso de nuestra caminata en los...", "CAMPOS", "Hunter"],
                    ["La Srta. Yuri dijo que parecía un ____ por mi traje de baño.", "SEME", "Natsumi"],
                    ["¡Natsumi usa este tipo de traje de baño!", "JAMMERS", "Keitaro"],
                    ["Don Perfecto nos enseñó a…", "NADAR", "Yoichi"],
                    ["¿Cómo qué animal dijo Natsumi que yo nadaba?", "RANA", "Keitaro"],
                    ["Le enseñé a Keitaro el estilo de natación que se llama brazada de…", "PECHO", "Natsumi"]]
        
        
        days["17"] = [
                    ["¿Quién quería ser la anfitriona de una competencia de trajes de baño?", "YURI", "Natsumi"],
                    ["La idea del Sr. Goro era hacer una _______ de tesoro", "BUSQUEDA", "Keitaro"],
                    ["¿Quién hizo todas nuestras insignias?", "YOSHINORI", "Keitaro"],
                    ["Keitaro y yo fuimos al ______ para nuestra actividad para obtener insignias.", "BOSQUE", "Natsumi"],
                    ["¿Qué se perdió de entre las cosas de Keitaro?", "CAMARA", "Natsumi"],
                    ["El _____ volante mi tipo favorito de escarabajo", "CIERVO", "Natsumi"],
                    ["Keitaro y yo tomamos una ____ de un escarabajo", "FOTO", "Natsumi"],
                    ["El líder de tropa Yoshi nos invitó a nadar de…", "NOCHE", "Keitaro"],
                    ["Preparamos la ____ con el Sr. Aiden.", "CENA", "Keitaro"],
                    ["Mi hermano mayor se llama…", "NAOTO", "Natsumi"]]
        
        
        days["18"] = [
                    ["¿Quién estaba en la foto vergonzosa?", "GORO", "Hunter"],
                    ["¡Esta persona me hizo darme cuenta qué necesitaba salvar a Keitaro!", "YOSHINORI", "Natsumi"],
                    ["El líder de tropa Yoshi estaba borracho y buscaba su…", "SOMBRERO", "Hunter"],
                    ["¿Quién estaba acosando a Natsumi y Keitaro con respecto a estar jugueteando?", "YOICHI", "Hiro"],
                    ["¡Robamos esto de la oficina del viejo!", "FOTO", "Yoichi"],
                    ["¿Quién dejó afuera a Chico Espagueti y a Cuatro Ojos?", "TAIGA", "Yoichi"],
                    ["Llamé a mi hermano para que nos trajera la cámara para hacer un…", "VIDEO", "Natsumi"],
                    ["Natsumi dijo que podría presentar la ______ que el Sr. Aiden y yo preparamos", "COMIDA", "Hiro"],
                    ["¡Estamos haciendo una campaña para recolectar ______ para el campamento!", "FONDOS", "Taiga"],
                    ["Estamos arreglando este diario para…", "KEITARO", "Natsumi"]]
        
        
        
        response_text = ["Muy bien, ¡Hagamos la primera!", "¡Una menos, faltan cuatro!",
                        "Hmmm, la tercera está engañosa...", "La cuarta, ¡hagámosla!",
                        "Espero poder hacer esta última..."]
        
        
        confirmation_message = ["¿Estás listo para empezar?", "Si"]
    elif (persistent.current_lang == "Portuguese"):
        
        days["0"] = [
                    ["O meu melhor amigo com que eu me encontrei na entrada foi o...", "HIRO", "Keitaro"],
                    ["Ele foi o escoteiro-chefe que me deu as boas vindas ao acamapmento.", "YOSHINORI", "Keitaro"],
                    ["Eu uso esse aparelho para capturar e guardar minhas memórias.", "CAMERA", "Keitaro"],
                    ["Quem nos deu o tour de boas vindas no primeiro dia?", "NATSUMI", "Keitaro"],
                    ["Quem estava fazendo bagunça no refeitório no primeiro dia?", "YOICHI", "Keitaro"],
                    ["Qual é o nome da regra especial do Camp Buddy?", "LEI BUDDY", "Keitaro"],
                    ["Ela é assistente do escoteiro-chefe.", "YURI", "Keitaro"],
                    ["A Srta. Yuri chamou o Hiro e eu de seu...", "OTP", "Keitaro"],
                    ["Ele é o cozinheiro do acampamento e o faz-tudo.", "AIDEN", "Keitaro"],
                    ["O garoto com cabelo vermelho de fogo que não gosta de mim.", "TAIGA", "Keitaro"],
                    ["O garoto irreverente com cabelo enrolado chama...", "EDUARD", "Keitaro"],
                    ["Nossa primeira tarefa foi arrumar as nossas...", "MOCHILAS", "Keitaro"],
                    ["O apelido do Yoichi para o ____ é Tocha Humana.", "HIRO", "Keitaro"]]
        
        
        days["1"] = [
                    ["Para a minha primeira atividade ao ar livre no Camp Buddy, nós fomos...", "ACAMPAR", "Keitaro"],
                    ["Nós começamos a nossa caminhada e passamos pela...", "FLORESTA", "Keitaro"],
                    ["Todos nós vimos isso no fim da nossa caminhada!", "POR DO SOL", "Keitaro"],
                    ["Qual cauda de animal o Tocha Humana usa como chaveiro?", "GUAXINIM", "Yoichi"],
                    ["Se você misturar marshmallows, chocolate e biscoitos juntos, você faz...", "SMORES", "Hiro"],
                    ["Eu usei isso para acender a fogueira.", "PEDERNEIRA", "Natsumi"],
                    ["Na nossa primeira noite acampando, eu aprendi a armar uma...", "BARRACA", "Hunter"],
                    ["Eu conheci o fundador do Camp Buddy! O seu nome era...", "GORO", "Keitaro"],
                    ["O que a Srta. Yuri me deu para escrever as minhas memórias aqui no acampamento?", "DIARIO", "Keitaro"],
                    ["Quem era o cara que usava fones de ouvido o tempo todo?", "SETO", "Keitaro"],
                    ["Qual é o nome do garoto de cabelo branco com o Seto?", "FELIX", "Keitaro"],
                    ["O apelido que eu dei para o Yoichi foi...", "GAROTO LOBO", "Hiro"],
                    ["Eu ganhei a insígnia de Leitor Ávido por fazer essa atividade.", "LEITURA", "Hunter"],
                    ["Eu roubei isso das roupas do Sr. Certinho!", "CUECA", "Yoichi"],
                    ["Eu uso isso o tempo todo para mostrar as minhas insígnias.", "FAIXA", "Natsumi"]]
        
        
        days["2"] = [
                    ["Nós ajudamos o meio ambiente no Dia da ______", "NATUREZA", "Keitaro"],
                    ["Quem tomou conta das atividades quando o Escoteiro-chefe Yoshi estava fora?", "YURI", "Keitaro"],
                    ["No banheiro, eu sofri bullying do Eduard, Lee, e do....", "TAIGA", "Keitaro"],
                    ["Eu falei para o Sr. Goro que eu vim para o Camp Buddy para criar as melhores ________.", "MEMORIAS", "Keitaro"],
                    ["O Escoteiro-chefe Yoshi trabalhou duro para construir percurso de  ________.", "OBSTACULOS", "Keitaro"],
                    ["A atividade ao ar-livre foi cancelada por causa da...", "CHUVA", "Keitaro"],
                    ["Depois de ficar ensopado, eu tomei um  ______ com todo mundo.", "BANHO", "Keitaro"],
                    ["O acampamento teve um ________ por causa da tempestade.", "APAGAO", "Keitaro"],
                    ["Que tipo de histórias nós contamos uns para os outros quando estavamos no escuro?", "TERROR", "Keitaro"],
                    ["Quem entrou na nossa cabana depois de escutar um grito alto?", "GORO", "Keitaro"]]
        
        
        days["3"] = [
                    ["Na noite antes do festival esportivo, eu tive uma conversa séria com o Escoteiro-chefe...", "YOSHINORI", "Keitaro"],
                    ["Quem arrumou briga no incidente do ano passado?", "TAIGA", "Keitaro"],
                    ["Taiga e eu concordamos em ter uma ___ de quem ganharia a competição.", "APOSTA", "Keitaro"],
                    ["Nós tivemos o festival esportivo no percurso de ________.", "OBSTACULOS", "Keitaro"],
                    ["Quem organizou o festival esportivo?", "AIDEN", "Keitaro"],
                    ["Nossa corrida de obstáculos foi concluída pelo...", "HIRO", "Keitaro"],
                    ["Quem competiu na nossa corrida de natação?", "NATSUMI", "Keitaro"],
                    ["Quem competiu na parede de escalada?", "HUNTER", "Keitaro"],
                    ["Eu tive que escalar isso na minha corrida!", "CORDA", "Keitaro"],
                    ["Contra quem o Hiro competiu?", "LEE", "Keitaro"],
                    ["O Hunter competiu contra o...", "FELIX", "Keitaro"],
                    ["Esse foi o adversário do Natsumi!", "SETO", "Keitaro"],
                    ["O meu oponente na corrida foi o...", "TAIGA", "Keitaro"],
                    ["Depois do festival esportivo os escoteiros-chefe nos mandaram fazer uma...", "FAXINA", "Keitaro"],
                    ["Yoichi foi contra o...", "EDUARD", "Keitaro"]]
        
        
        days["4"] = [
                    ["Qual tipo de roupa o Escoteiro-chefe Yoshi pediu para levarmos para a praia?", "SUNGA", "Keitaro"],
                    ["Nós vamos tirar férias na...", "PRAIA", "Keitaro"],
                    ["Nós descansamos da caminhada nos...", "CAMPOS", "Keitaro"],
                    ["A mãe do Hiro costumava fazer sanduíches _________!", "LANCHE", "Keitaro"],
                    ["Quando estávamos descansando, o Natsumi me deu uma garrafa de...", "AGUA", "Keitaro"],
                    ["Que tipo de roupa de banho o Hiro usa?", "SHORTS", "Keitaro"],
                    ["O Natsumi usa isso na cabeça quando nada.", "OCULOS", "Keitaro"],
                    ["O apelido do Yoichi para o _____ é Cara de Bunda!", "AIDEN", "Keitaro"],
                    ["Que brinquedo o Hiro usou na água?", "ARMINHA", "Keitaro"],
                    ["O que o Hiro disse que ia pegar na floresta?", "FRUTAS", "Keitaro"]]
        
        
        days["5"] = [
                    ["Quem faz todas as nossas insígnias?", "YOSHINORI", "Keitaro"],
                    ["O Hiro ganhou essa insígnia!", "CULINARIA", "Keitaro"],
                    ["Qual era o nome do jogo do Seto?", "BACCHIKOI", "Keitaro"],
                    ["Que tipo de peixe eu cozinhei com o Hiro?", "CAVALA", "Keitaro"],
                    ["Isso sumiu das minhas coisas.", "CAMERA", "Keitaro"],
                    ["Quem nós vimos sair da nossa barraca?", "TAIGA", "Keitaro"],
                    ["Quem estava na foto constrangedora?", "GORO", "Keitaro"],
                    ["Quando nos perdemos na floresta, o Hiro e eu caímos em um...", "POCO", "Keitaro"],
                    ["O Hiro usa isso no cabelo dele o tempo todo!", "GRAMPO", "Keitaro"],
                    ["Ele nos carregou para fora do poço!", "AIDEN", "Keitaro"]]
        
        
        days["6"] = [
                    ["O que nós pegamos no escritório?", "FOTO", "Hiro"],
                    ["Onde nós discutimos as pistas da investigação? ", "PIER", "Natsumi"],
                    ["O Keitaro convenceu o ____ a deixar o Taiga ter outra chance.", "GORO", "Hunter"],
                    ["O moleque que tirou a foto na verdade foi o...", "TAIGA", "Yoichi"],
                    ["Para o exercício físico, o Hiro fez dupla com o...", "YOICHI", "Natsumi"],
                    ["Quem se tornou um escoteiro-chefe oficialmente durante a atividade física?", "AIDEN", "Hunter"],
                    ["Eu cuidei do Keitaro quando ele ficou com...", "FEBRE", "Hiro"],
                    ["Nós estamos tendo uma campanha para arrecadar _____ para o acampamento!", "DINHEIRO", "Taiga"],
                    ["O Tocha Humana e o Garoto Sapo estão assando...", "BISCOITOS", "Yoichi"],
                    ["Nós estamos arrumando esse diário para o...", "KEITARO", "Taiga"]]
        
        
        days["7"] = [
                    ["Na noite antes do festival esportivo, eu tive uma conversa séria com o Escoteiro-chefe...", "YOSHINORI", "Keitaro"],
                    ["Quem arrumou briga no incidente do ano passado?", "TAIGA", "Keitaro"],
                    ["Taiga e eu concordamos em ter uma ___ de quem ganharia a competição.", "APOSTA", "Keitaro"],
                    ["Nós tivemos o festival esportivo no percurso de ________.", "OBSTACULOS", "Keitaro"],
                    ["Quem organizou o festival esportivo?", "AIDEN", "Keitaro"],
                    ["Nossa corrida de obstáculos foi concluída pelo...", "HIRO", "Keitaro"],
                    ["Quem competiu na nossa corrida de natação?", "NATSUMI", "Keitaro"],
                    ["Quem competiu na parede de escalada?", "HUNTER", "Keitaro"],
                    ["Eu tive que escalar isso na minha corrida!", "CORDA", "Keitaro"],
                    ["Contra quem o Hiro competiu?", "LEE", "Keitaro"],
                    ["O Hunter competiu contra o...", "FELIX", "Keitaro"],
                    ["Esse foi o adversário do Natsumi!", "SETO", "Keitaro"],
                    ["O meu oponente na corrida foi o...", "TAIGA", "Keitaro"],
                    ["Depois do festival esportivo os escoteiros-chefe nos mandaram fazer uma...", "FAXINA", "Keitaro"],
                    ["Yoichi foi contra o...", "EDUARD", "Keitaro"]]
        
        
        days["8"] = [
                    ["Qual tipo de roupa o Escoteiro-chefe Yoshi pediu para levarmos para a praia?", "SUNGA", "Keitaro"],
                    ["Nós vamos tirar férias na...", "PRAIA", "Keitaro"],
                    ["Nós descansamos da caminhada nos...", "CAMPOS", "Keitaro"],
                    ["As únicas pessoas que sabem da Yuki sou eu, o Yoichi e o...", "YOSHINORI", "Keitaro"],
                    ["No caminho para a praia, quem nos seguiu na floresta?", "YUKI", "Keitaro"],
                    ["A Srta. Yuri disse que a roupa o Yoichi fez ele parecer _____", "GRANDE", "Keitaro"],
                    ["Esse é o apelido do Yoichi para o Hunter.", "FADINHA", "Keitaro"],
                    ["O apelido do Yoichi para o _____ é Cara de Bunda!", "AIDEN", "Keitaro"],
                    ["O Yoichi pegou uma _______ quando ele não passou protetor solar.", "QUEIMADURA", "Keitaro"],
                    ["O Yoichi forçou o _____ a nadar com a gente quando ele ficou reclamando.", "FELIX", "Keitaro"]]
        
        
        days["9"] = [
                    ["Quem faz todas as nossas insígnias?", "YOSHINORI", "Keitaro"],
                    ["Que tipo de insígnia o Yoichi ganhou por me carregar?", "MUSCULACAO", "Keitaro"],
                    ["Por quem o Yoichi estava procurando quando nós acordamos na praia?", "YUKI", "Keitaro"],
                    ["Quem nós vimos saíndo da nossa barraca?", "TAIGA", "Keitaro"],
                    ["Eu tirei uma  _____ do Yoichi nas pedras para ganhar a minha insígnia.", "FOTO", "Keitaro"],
                    ["O Escoteiro-chefe Yoshi nos convidou para ir nadar durante a...", "NOITE", "Keitaro"],
                    ["A pessoa que nos mandou ir embora da praia foi o...", "GORO", "Keitaro"],
                    ["Nós conseguimos achar a Yuki graças a sua ______ enroscada em um arbusto.", "COLEIRA", "Keitaro"],
                    ["Nós achamos a Yuki se escondendo em uma...", "CAVERNA", "Keitaro"],
                    ["Quando eu fiquei doente, os meus amigos me levaram de volta para a _____ para dormir.", "CABANA", "Keitaro"]]
        
        
        days["10"] = [
                    ["Onde nós discutimos a nossa investigação? ", "PIER", "Natsumi"],
                    ["O que pegamos de volta do escritório?", "FOTO", "Hiro"],
                    ["Eu descobri que o _________ as vezes dá guloseimas para a Yuki.", "YOSHINORI", "Yoichi"],
                    ["O Yoichi enganou o _______ para acordar todos nós bem cedo. ", "NATSUMI", "Hunter"],
                    ["Com quem o Yoichi lutou na nossa atividade física?", "HIRO", "Natsumi"],
                    ["O Garoto Lobo comeu todos os _______ que eu e o Mano Aiden assamos.", "BISCOITOS", "Hiro"],
                    ["Nós estamos tendo uma campanha para arrecadar _____ para o acampamento!", "DINHEIRO", "Taiga"],
                    ["Quem flertou com o Yoichi enquanto eu estava desenhando?", "EDUARD", "Hunter"],
                    ["O Xerife Brokeback agiu como uma ________ para nos ajudar a praticar!", "VELHA", "Yoichi"],
                    ["Nós estamos arrumando esse diário para o...", "KEITARO", "Taiga"]]
        
        
        days["11"] = [
                    ["Na noite antes do festival esportivo, eu tive uma conversa séria com o Escoteiro-chefe...", "YOSHINORI", "Keitaro"],
                    ["Quem arrumou briga no incidente do ano passado?", "TAIGA", "Keitaro"],
                    ["Taiga e eu concordamos em ter uma ___ de quem ganharia a competição.", "APOSTA", "Keitaro"],
                    ["Nós tivemos o festival esportivo no percurso de ________.", "OBSTACULOS", "Keitaro"],
                    ["Quem organizou o festival esportivo?", "AIDEN", "Keitaro"],
                    ["Nossa corrida de obstáculos foi concluída pelo...", "HIRO", "Keitaro"],
                    ["Quem competiu na nossa corrida de natação?", "NATSUMI", "Keitaro"],
                    ["Quem competiu na parede de escalada?", "HUNTER", "Keitaro"],
                    ["Eu tive que escalar isso na minha corrida!", "CORDA", "Keitaro"],
                    ["Contra quem o Hiro competiu?", "LEE", "Keitaro"],
                    ["O Hunter competiu contra o...", "FELIX", "Keitaro"],
                    ["Esse foi o adversário do Natsumi!", "SETO", "Keitaro"],
                    ["O meu oponente na corrida foi o...", "TAIGA", "Keitaro"],
                    ["Depois do festival esportivo os escoteiros-chefe nos mandaram fazer uma...", "FAXINA", "Keitaro"],
                    ["Yoichi foi contra o...", "EDUARD", "Keitaro"]]
        
        
        days["12"] = [
                    ["Eu consegui essa insígnia com o meu desenho!", "ARTE", "Hunter"],
                    ["Eu desenhei uma foto do _______ para ganhar a minha insígnia na atividade.", "KEITARO", "Hunter"],
                    ["Quem pulou no lago para salvar meu desenho?", "KEITARO", "Hunter"],
                    ["Eu preparei um pouco de ____ com o Hiro quando o Keitaro estava doente.", "SOPA", "Hunter"],
                    ["O Natsumi me ajudou a lavar e limpar isso.", "ROUPAS", "Hunter"],
                    ["Qual tipo de roupa o Escoteiro-chefe Yoshi pediu para levarmos para a praia?", "SUNGA", "Keitaro"],
                    ["Nós vamos tirar férias na...", "PRAIA", "Keitaro"],
                    ["Srta. Yuri disse que o Hunter passava uma impressão ___ com a sua roupa.", "UKE", "Keitaro"],
                    ["O Hunter e eu fizemos um castelo de...", "AREIA", "Keitaro"],
                    ["O que meus pais querem que eu faça invés de arte?", "NEGOCIOS", "Hunter"]]
        
        
        days["13"] = [
                    ["Quem estava na foto constrangedora?", "GORO", "Hunter"],
                    ["O que o Hunter e eu vimos nos campos?", "ESTRELAS", "Keitaro"],
                    ["Eu fiz um ____ logo antes da chuva de meteoros.", "DESEJO", "Hunter"],
                    ["Nós fomos para esse lugar conversar sobre o nosso plano para o Keitaro.", "PIER", "Hunter"],
                    ["O que o Hunter e os outros roubaram do escritório?", "FOTO", "Keitaro"],
                    ["A pessoa que tirou a foto constrangedora foi o...", "TAIGA", "Keitaro"],
                    ["Qual o tipo de artista é o favorito do Hunter?", "MANGA", "Keitaro"],
                    ["Meus pais iriam contratar eles para me ensinar.", "TUTORES", "Hunter"],
                    ["O Sr. Goro tem isso pendurado nas paredes do escritório.", "PINTURAS", "Keitaro"],
                    ["Nós convencemos o _____ a se divertir mais!", "FELIX", "Hunter"]]
        
        
        days["14"] = [
                    ["Eu estou fazendo um ______ e um panfleto para a arrecadação de fundos!", "POSTER", "Hunter"],
                    ["O acampamento está fazendo anúncios para conseguir mais ________ ano que vem!", "RECRUTAS", "Natsumi"],
                    ["O Hunter e o Keitaro entraram na _______ para achar o Sr. Aiden.", "COZINHA", "Hiro"],
                    ["Nós estamos tendo uma campanha para arrecadar _____ para o acampamento!", "DINHEIRO", "Taiga"],
                    ["O Hunter experimentou os biscoitos com formato de...", "COELHO", "Hiro"],
                    ["Qual máquina estava quebrada no escritório?", "IMPRESSORA", "Hunter"],
                    ["Quem saiu do grupo para arrumar a impressora?", "LEE", "Natsumi"],
                    ["Nós encontramos a Fadinha e o Dinamite no refeitório a noite trabalhando no..", "DIARIO", "Yoichi"],
                    ["Ele foi nosso colega de grupo na atividade de fazer os panfletos.", "EDUARD", "Hunter"],
                    ["Nós estamos arrumando esse diário para o...", "KEITARO", "Taiga"]]
        
        
        days["15"] = [
                    ["Na noite antes do festival esportivo, eu tive uma conversa séria com o Escoteiro-chefe...", "YOSHINORI", "Keitaro"],
                    ["Quem arrumou briga no incidente do ano passado?", "TAIGA", "Keitaro"],
                    ["Taiga e eu concordamos em ter uma ___ de quem ganharia a competição.", "APOSTA", "Keitaro"],
                    ["Nós tivemos o festival esportivo no percurso de ________.", "OBSTACULOS", "Keitaro"],
                    ["Quem organizou o festival esportivo?", "AIDEN", "Keitaro"],
                    ["Nossa corrida de obstáculos foi concluída pelo...", "HIRO", "Keitaro"],
                    ["Quem competiu na nossa corrida de natação?", "NATSUMI", "Keitaro"],
                    ["Quem competiu na parede de escalada?", "HUNTER", "Keitaro"],
                    ["Eu tive que escalar isso na minha corrida!", "CORDA", "Keitaro"],
                    ["Contra quem o Hiro competiu?", "LEE", "Keitaro"],
                    ["O Hunter competiu contra o...", "FELIX", "Keitaro"],
                    ["Esse foi o adversário do Natsumi!", "SETO", "Keitaro"],
                    ["O meu oponente na corrida foi o...", "TAIGA", "Keitaro"],
                    ["Depois do festival esportivo os escoteiros-chefe nos mandaram fazer uma...", "FAXINA", "Keitaro"],
                    ["Yoichi foi contra o...", "EDUARD", "Keitaro"]]
        
        
        days["16"] = [
                    ["Qual tipo de roupa o Escoteiro-chefe Yoshi pediu para levarmos para a praia?", "SUNGA", "Hiro"],
                    ["Eu ajudei o Escoteiro-chefe Yoshi a pegar ____ para a fogueira do jantar.", "MADEIRA", "Keitaro"],
                    ["O Natsumi tem um mais velho...", "IRMAO", "Hunter"],
                    ["Nós vamos tirar férias na...", "PRAIA", "Hiro"],
                    ["Nós descansamos da caminhada nos...", "CAMPOS", "Hunter"],
                    ["A Srta. Yuri disse que eu passava uma impressão ____ com a minha roupa.", "SEME", "Natsumi"],
                    ["O Natsumi usa esse tipo de roupa de banho!", "JAMMERS", "Keitaro"],
                    ["O Sr. Certinho nos ensinou a...", "NADAR", "Yoichi"],
                    ["O Natsumi disse que eu nado igual qual animal?", "SAPO", "Keitaro"],
                    ["Eu ensinei o Keitaro um estilo de natação chamado ______.", "PEITO", "Natsumi"]]
        
        
        days["17"] = [
                    ["A Srta. Yuri queria realizar uma competição de ________.", "SUNGAS", "Natsumi"],
                    ["A idéia do Sr. Goro para a atividade foi fazer uma caça ao...", "TESOURO", "Keitaro"],
                    ["Quem fez todas as nossas insígnias?", "YOSHINORI", "Keitaro"],
                    ["O Keitaro e eu fomos para a ______ para a nossa atividade de insígnia.", "FLORESTA", "Natsumi"],
                    ["O que estava faltando nas coisas do Keitaro?", "CAMERA", "Natsumi"],
                    ["É o meu tipo favorito de besouro!", "LUCANO", "Natsumi"],
                    ["Keitaro and I took a picture of a...", "BESOURO", "Natsumi"],
                    ["O Escoteiro-chefe Yoshi nos convidou para ir nadar durante a...", "NOITE", "Keitaro"],
                    ["Nós preparamos o ______ com o Sr. Aiden.", "JANTAR", "Keitaro"],
                    ["O meu irmão mais velho se chama...", "NAOTO", "Natsumi"]]
        
        
        days["18"] = [
                    ["Quem estava na foto constrangedora?", "GORO", "Hunter"],
                    ["Essa pessoa me ajudou a perceber que eu precisava ajudar o Keitaro!", "YOSHINORI", "Natsumi"],
                    ["O Escoteiro-chefe Yoshi estava bêbado e procurando pelo seu...", "CHAPEU", "Hunter"],
                    ["Quem ficou provocando o Natsumi e o Keitaro sobre ficarem juntos?", "YOICHI", "Hiro"],
                    ["Nós roubamos isso do escritório do velhote!", "FOTO", "Yoichi"],
                    ["Quem trancou o Cabelo-de-espaguete e o Quatro-olhos para fora do quarto?", "TAIGA", "Yoichi"],
                    ["Eu liguei para o meu irmão nos trazer uma camera para fazer um...", "VIDEO", "Natsumi"],
                    ["O Natsumi disse que ele poderia destacar a __ que o Sr. Aiden e eu cozinhamos!", "COMIDA", "Hiro"],
                    ["Nós estamos tendo uma campanha para arrecadar _____ para o acampamento!", "DINHEIRO", "Taiga"],
                    ["Nós estamos arrumando esse diário para o...", "KEITARO", "Natsumi"]]
        
        
        
        response_text = ["Tudo bem, vamos fazer esse primeiro!", "Já foi um, faltam quatro!",
                        "Hmmm, esse terceiro é complicado...", "Número quatro, vamos lá!",
                        "Eu espero conseguir fazer esse último..."]
        
        
        confirmation_message = ["Pronto?", "Sim"]
    else:
        
        days["0"] = [
                    ["My bestfriend who I met up at the camp entrance is...", "HIRO", "Keitaro"],
                    ["He was the scoutmaster who welcomed me into camp.", "YOSHINORI", "Keitaro"],
                    ["I use this gadget to capture and save my memories.", "CAMERA", "Keitaro"],
                    ["Who gave us the welcome tour on the first day?", "NATSUMI", "Keitaro"],
                    ["Who was making a fuss at the mess hall on the first day?", "YOICHI", "Keitaro"],
                    ["What is the special rule in Camp Buddy called?", "BUDDY LAW", "Keitaro"],
                    ["She is the scoutmaster's assistant.", "YURI", "Keitaro"],
                    ["Ms. Yuri called me and Hiro her...", "OTP", "Keitaro"],
                    ["He is the camp chef and all-around helper.", "AIDEN", "Keitaro"],
                    ["The guy with fiery-red hair who really dislikes me.", "TAIGA", "Keitaro"],
                    ["The sassy guy with curly hair is named...", "EDUARD", "Keitaro"],
                    ["Our first assignment was to pack our...", "BAGS", "Keitaro"],
                    ["Yoichi’s nickname for ____ is Torch-head.", "HIRO", "Keitaro"]]
        
        
        days["1"] = [
                    ["For my first outdoor activity in Camp Buddy, we went...", "CAMPING", "Keitaro"],
                    ["We began our hike and passed through the...", "FOREST", "Keitaro"],
                    ["We all watched this at the end of the hike!", "SUNSET", "Keitaro"],
                    ["What animal tail does Torch-head wear as a keychain?", "RACCOON", "Yoichi"],
                    ["If you mix marshmallows, chocolate and crackers together, you make...", "SMORES", "Hiro"],
                    ["I used this to start a campfire.", "FLINT", "Natsumi"],
                    ["On the first camping night, I learned how to set up a...", "TENT", "Hunter"],
                    ["I met the founder of Camp Buddy! His name was...", "GORO", "Keitaro"],
                    ["What did Ms. Yuri give me to write my memories in here at camp?", "JOURNAL", "Keitaro"],
                    ["Who was the guy who wears headphones all the time?", "SETO", "Keitaro"],
                    ["Who was the white-haired guy with Seto?", "FELIX", "Keitaro"],
                    ["The nickname I gave Yoichi is...", "WOLFBOY", "Hiro"],
                    ["I earned this badge by reading books.", "BOOKWORM", "Hunter"],
                    ["I stole this from Mr. Perfect's laundry!", "UNDERWEAR", "Yoichi"],
                    ["I wear this all the time to show my badges.", "SASH", "Natsumi"]]
        
        
        days["2"] = [
                    ["We helped the environment on ______ Day", "NATURE", "Keitaro"],
                    ["Who took over the activities when Scoutmaster Yoshi was away?", "YURI", "Keitaro"],
                    ["In the bathroom, I got bullied by Eduard, Lee, and...", "TAIGA", "Keitaro"],
                    ["I told Sir Goro that I came to Camp Buddy to make the greatest ________.", "MEMORIES", "Keitaro"],
                    ["Scoutmaster Yoshi worked hard to build the ________ course.", "OBSTACLE", "Keitaro"],
                    ["The outdoor activity was cancelled because of the...", "RAIN", "Keitaro"],
                    ["After getting soaked, I took a ______ with everyone.", "SHOWER", "Keitaro"],
                    ["The camp had a ________ because of a thunderstorm.", "BLACKOUT", "Keitaro"],
                    ["What kind of stories did we tell to each other when the lights were out?", "SCARY", "Keitaro"],
                    ["Who came into our cabin after hearing a loud scream?", "GORO", "Keitaro"]]
        
        
        days["3"] = [
                    ["The night before the sportsfest, I had a serious talk with Scoutmaster...", "YOSHINORI", "Keitaro"],
                    ["Who got caught in a fight in last year's incident?", "TAIGA", "Keitaro"],
                    ["Taiga and I agreed to have a ___ on who won the competition.", "BET", "Keitaro"],
                    ["We had the sportsfest at the ________ course.", "OBSTACLE", "Keitaro"],
                    ["Who hosted the sportsfest?", "AIDEN", "Keitaro"],
                    ["Our hurdle race was run by...", "HIRO", "Keitaro"],
                    ["Who competed for our swimming race?", "NATSUMI", "Keitaro"],
                    ["Who competed for our wall-climbing race?", "HUNTER", "Keitaro"],
                    ["I had to climb this for my race!", "ROPE", "Keitaro"],
                    ["Who did Hiro go up against?", "LEE", "Keitaro"],
                    ["Hunter competed with...", "FELIX", "Keitaro"],
                    ["This was Natsumi's opponent!", "SETO", "Keitaro"],
                    ["My opponent for my race was...", "TAIGA", "Keitaro"],
                    ["After the sportsfest the scoutmasters ordered us to do a...", "CLEANUP", "Keitaro"],
                    ["Yoichi went up against...", "EDUARD", "Keitaro"]]
        
        
        days["4"] = [
                    ["What did Scoutmaster Yoshi say we should pack for the trip to the beach?", "SWIMWEAR", "Keitaro"],
                    ["We're having a vacation at the...", "BEACH", "Keitaro"],
                    ["We took a break from hiking at the...", "FIELDS", "Keitaro"],
                    ["Hiro's mom used to make _________ sandwiches!", "CLUBHOUSE", "Keitaro"],
                    ["While taking a break, Natsumi gave me a bottle of...", "WATER", "Keitaro"],
                    ["What kind of swimsuit did Hiro wear?", "SHORTS", "Keitaro"],
                    ["Natsumi wears these on his head while swimming.", "GOGGLES", "Keitaro"],
                    ["Yoichi's nickname for _____ is Buttcheeks!", "AIDEN", "Keitaro"],
                    ["What toy did Hiro have in the water?", "WATER GUN", "Keitaro"],
                    ["What did Hiro say we were gonna pick in the forest?", "BERRIES", "Keitaro"]]
        
        
        days["5"] = [
                    ["Who makes all our badges?", "YOSHINORI", "Keitaro"],
                    ["Hiro earned this kind of badge!", "COOKING", "Keitaro"],
                    ["What was the title of Seto's game?", "BACCHIKOI", "Keitaro"],
                    ["What kind of fish did I cook with Hiro?", "MACKEREL", "Keitaro"],
                    ["This went missing from my stuff.", "CAMERA", "Keitaro"],
                    ["Who did we see coming out of our tent?", "TAIGA", "Keitaro"],
                    ["Who was in the embarrassing photo?", "GORO", "Keitaro"],
                    ["When we got lost in the woods, Hiro and I fell into a...", "PIT", "Keitaro"],
                    ["Hiro wears this on his hair all the time!", "HAIRPIN", "Keitaro"],
                    ["He carried us out of the pit!", "AIDEN", "Keitaro"]]
        
        
        days["6"] = [
                    ["What did we take back from the office?", "PHOTO", "Hiro"],
                    ["Where did we discuss our investigation clues? ", "PIER", "Natsumi"],
                    ["Keitaro convinced ____ to let Taiga have another chance.", "GORO", "Hunter"],
                    ["The twerp who took the picture was actually...", "TAIGA", "Yoichi"],
                    ["For the physical exercise, Hiro was paired with...", "YOICHI", "Natsumi"],
                    ["Who became an official scoutmaster during the physical activity?", "AIDEN", "Hunter"],
                    ["I took care of Keitaro when he caught a...", "FEVER", "Hiro"],
                    ["We're having a campaign to raise _____ for the camp!", "FUNDS", "Taiga"],
                    ["Torch-head and Frogboy are baking...", "COOKIES", "Yoichi"],
                    ["We're fixing this journal for...", "KEITARO", "Taiga"]]
        
        
        days["7"] = [
                    ["The night before the sportsfest, I had a serious talk with Scoutmaster...", "YOSHINORI", "Keitaro"],
                    ["Who got caught in a fight in last year's incident?", "TAIGA", "Keitaro"],
                    ["Taiga and I agreed to have a ___ on who won the competition.", "BET", "Keitaro"],
                    ["We had the sportsfest at the ________ course.", "OBSTACLE", "Keitaro"],
                    ["Who hosted the sportsfest?", "AIDEN", "Keitaro"],
                    ["Our hurdle race was run by...", "HIRO", "Keitaro"],
                    ["Who competed for our swimming race?", "NATSUMI", "Keitaro"],
                    ["Who competed for our wall-climbing race?", "HUNTER", "Keitaro"],
                    ["I had to climb this for my race!", "ROPE", "Keitaro"],
                    ["Who did Hiro go up against?", "LEE", "Keitaro"],
                    ["Hunter competed with...", "FELIX", "Keitaro"],
                    ["This was Natsumi's opponent!", "SETO", "Keitaro"],
                    ["My opponent for my race was...", "TAIGA", "Keitaro"],
                    ["After the sportsfest the scoutmasters ordered us to do a...", "CLEANUP", "Keitaro"],
                    ["Yoichi went up against...", "EDUARD", "Keitaro"]]
        
        
        days["8"] = [
                    ["What did Scoutmaster Yoshi say we should pack for the trip to the beach?", "SWIMWEAR", "Keitaro"],
                    ["We're having a vacation at the...", "BEACH", "Keitaro"],
                    ["We took a break from hiking at the...", "FIELDS", "Keitaro"],
                    ["The only people who know about Yuki are me, Yoichi, and...", "YOSHINORI", "Keitaro"],
                    ["On the way to the beach, who followed us in the forest?", "YUKI", "Keitaro"],
                    ["Ms. Yuri said that Yoichi's suit made him look _____", "THICC", "Keitaro"],
                    ["This is Yoichi's nickname for Felix.", "SNOWBALL", "Keitaro"],
                    ["Yoichi's nickname for _____ is Buttcheeks!", "AIDEN", "Keitaro"],
                    ["Yoichi got a _______ when he didn't put on sunscreen.", "SUNBURN", "Keitaro"],
                    ["Yoichi forced _____ to swim with us when he kept whining", "FELIX", "Keitaro"]]
        
        
        days["9"] = [
                    ["Who makes all our badges?", "YOSHINORI", "Keitaro"],
                    ["What kind of badge did Yoichi earn for carrying me?", "MUSCLE", "Keitaro"],
                    ["Who was Yoichi looking for when we woke up at the beach?", "YUKI", "Keitaro"],
                    ["Who did we catch coming out of our tent?", "TAIGA", "Keitaro"],
                    ["I took a _____ of Yoichi by the rocks for my badge earning activity.", "PHOTO", "Keitaro"],
                    ["Scoutmaster Yoshi invited us to go swimming at...", "NIGHT", "Keitaro"],
                    ["We were told to leave the beach by...", "GORO", "Keitaro"],
                    ["We were able to find Yuki thanks to her ______ hanging on a bush.", "COLLAR", "Keitaro"],
                    ["We found Yuki hiding in a...", "CAVE", "Keitaro"],
                    ["When I got sick, my friends took me back to the _____ to sleep.", "CABIN", "Keitaro"]]
        
        
        days["10"] = [
                    ["Where did we discuss our investigation clues? ", "PIER", "Natsumi"],
                    ["What did we take back from the office?", "PHOTO", "Hiro"],
                    ["I found out that _________ feeds Yuki treats sometimes.", "YOSHINORI", "Yoichi"],
                    ["Yoichi tricked _______ into waking us all up early. ", "NATSUMI", "Hunter"],
                    ["Who did Yoichi wrestle with on our physical exercise?", "HIRO", "Natsumi"],
                    ["Wolfboy hogged all the _______ Bro-Aiden and I baked.", "COOKIES", "Hiro"],
                    ["We're having a campaign to raise _____ for the camp!", "FUNDS", "Taiga"],
                    ["Who flirted with Yoichi while I was drawing?", "EDUARD", "Hunter"],
                    ["Sherriff Brokeback acted like an ________ to help us practice!", "OLD LADY", "Yoichi"],
                    ["We're fixing this journal for...", "KEITARO", "Taiga"]]
        
        
        days["11"] = [
                    ["The night before the sportsfest, I had a serious talk with Scoutmaster...", "YOSHINORI", "Keitaro"],
                    ["Who got caught in a fight in last year's incident?", "TAIGA", "Keitaro"],
                    ["Taiga and I agreed to have a ___ on who won the competition.", "BET", "Keitaro"],
                    ["We had the sportsfest at the ________ course.", "OBSTACLE", "Keitaro"],
                    ["Who hosted the sportsfest?", "AIDEN", "Keitaro"],
                    ["Our hurdle race was run by...", "HIRO", "Keitaro"],
                    ["Who competed for our swimming race?", "NATSUMI", "Keitaro"],
                    ["Who competed for our wall-climbing race?", "HUNTER", "Keitaro"],
                    ["I had to climb this for my race!", "ROPE", "Keitaro"],
                    ["Who did Hiro go up against?", "LEE", "Keitaro"],
                    ["Hunter competed with...", "FELIX", "Keitaro"],
                    ["This was Natsumi's opponent!", "SETO", "Keitaro"],
                    ["My opponent for my race was...", "TAIGA", "Keitaro"],
                    ["After the sportsfest the scoutmasters ordered us to do a...", "CLEANUP", "Keitaro"],
                    ["Yoichi went up against...", "EDUARD", "Keitaro"]]
        
        
        days["12"] = [
                    ["I earned this badge with my sketch!", "ART", "Hunter"],
                    ["I drew a picture of _______ for the badge earning activity.", "KEITARO", "Hunter"],
                    ["Who jumped into the lake to save my sketch?", "KEITARO", "Hunter"],
                    ["I cooked some ____ with Hiro when Keitaro was sick.", "SOUP", "Hunter"],
                    ["Natsumi helped me wash and clean this.", "LAUNDRY", "Hunter"],
                    ["What did Scoutmaster Yoshi say we should pack for the trip to the beach?", "SWIMWEAR", "Keitaro"],
                    ["We're having a vacation at the...", "BEACH", "Keitaro"],
                    ["Ms. Yuri said that Hunter had an ___ vibe in his suit.", "UKE", "Keitaro"],
                    ["Hunter and I made a castle out of...", "SAND", "Keitaro"],
                    ["What do my parents want me to do instead of art?", "BUSINESS", "Hunter"]]
        
        
        days["13"] = [
                    ["Who was in the embarrassing photo?", "GORO", "Hunter"],
                    ["What did Hunter and I watch in the fields?", "STARS", "Keitaro"],
                    ["I made a ____ right before the meteor shower.", "WISH", "Hunter"],
                    ["We went to this place talk about our plan for Keitaro.", "PIER", "Hunter"],
                    ["What did Hunter and the others steal from the office?", "PHOTO", "Keitaro"],
                    ["The person who took embarrassing photo was...", "TAIGA", "Keitaro"],
                    ["What are Hunter's favorite kind of artists?", "MANGA", "Keitaro"],
                    ["My parents would hire them to teach me.", "TUTORS", "Hunter"],
                    ["Sir Goro has these hanging on the office walls.", "PAINTINGS", "Keitaro"],
                    ["We talked _____ into having more fun!", "FELIX", "Hunter"]]
        
        
        days["14"] = [
                    ["I'm making a ______ and a brochure for the fundraiser!", "POSTER", "Hunter"],
                    ["The camp is making advertisements to get more ________ next year!", "RECRUITS", "Natsumi"],
                    ["Hunter and Keitaro went into the _______ to find Sir Aiden.", "KITCHEN", "Hiro"],
                    ["We're having a campaign to raise _____ for the camp!", "FUNDS", "Taiga"],
                    ["Hunter tasted the cookies shaped like a...", "BUNNY", "Hiro"],
                    ["What machine was broken in the office?", "PRINTER", "Hunter"],
                    ["Who left my group to go and fix the printer?", "LEE", "Natsumi"],
                    ["We found Twinkerbell and Dynamite in the mess hall at night working on...", "JOURNAL", "Yoichi"],
                    ["He was our groupmate in our brochure-making activity.", "EDUARD", "Hunter"],
                    ["We're fixing this journal for...", "KEITARO", "Taiga"]]
        
        
        days["15"] = [
                    ["The night before the sportsfest, I had a serious talk with Scoutmaster...", "YOSHINORI", "Keitaro"],
                    ["Who got caught in a fight in last year's incident?", "TAIGA", "Keitaro"],
                    ["Taiga and I agreed to have a ___ on who won the competition.", "BET", "Keitaro"],
                    ["We had the sportsfest at the ________ course.", "OBSTACLE", "Keitaro"],
                    ["Who hosted the sportsfest?", "AIDEN", "Keitaro"],
                    ["Our hurdle race was run by...", "HIRO", "Keitaro"],
                    ["Who competed for our swimming race?", "NATSUMI", "Keitaro"],
                    ["Who competed for our wall-climbing race?", "HUNTER", "Keitaro"],
                    ["I had to climb this for my race!", "ROPE", "Keitaro"],
                    ["Who did Hiro go up against?", "LEE", "Keitaro"],
                    ["Hunter competed with...", "FELIX", "Keitaro"],
                    ["This was Natsumi's opponent!", "SETO", "Keitaro"],
                    ["My opponent for my race was...", "TAIGA", "Keitaro"],
                    ["After the sportsfest the scoutmasters ordered us to do a...", "CLEANUP", "Keitaro"],
                    ["Yoichi went up against...", "EDUARD", "Keitaro"]]
        
        
        days["16"] = [
                    ["What did Scoutmaster Yoshi say we should pack for the trip to the beach?", "SWIMWEAR", "Hiro"],
                    ["I helped Scoutmaster Yoshi gather ____ for the dinner campfire.", "WOOD", "Keitaro"],
                    ["Natsumi has an older...", "BROTHER", "Hunter"],
                    ["We're having a vacation at the...", "BEACH", "Hiro"],
                    ["We took a break from the hike at the...", "FIELDS", "Hunter"],
                    ["Ms. Yuri said that I had a ____ vibe in my suit.", "SEME", "Natsumi"],
                    ["Natsumi wears this kind of swimwear!", "JAMMERS", "Keitaro"],
                    ["Mr. Perfect taught us how to...", "SWIM", "Yoichi"],
                    ["What kind of animal did Natsumi say I swim like?", "FROG", "Keitaro"],
                    ["I taught Keitaro the swimming style called the  ______ stroke.", "BREAST", "Natsumi"]]
        
        
        days["17"] = [
                    ["Ms. Yuri wanted to host a ________ competition.", "SWIMSUIT", "Natsumi"],
                    ["Sir Goro's idea for the activity was to do a scavenger...", "HUNT", "Keitaro"],
                    ["Who made all our badges?", "YOSHINORI", "Keitaro"],
                    ["Keitaro and I went into the ______ for our badge earning activity.", "FOREST", "Natsumi"],
                    ["What was missing from Keitaro's things?", "CAMERA", "Natsumi"],
                    ["It's my favorite kind of beetle!", "STAG", "Natsumi"],
                    ["Keitaro and I took a picture of a...", "BEETLE", "Natsumi"],
                    ["Scoutmaster Yoshi invited us to go _____ swimming.", "NIGHT", "Keitaro"],
                    ["We prepared ______ with Sir Aiden.", "DINNER", "Keitaro"],
                    ["My older brother is named...", "NAOTO", "Natsumi"]]
        
        
        days["18"] = [
                    ["Who was in the embarrassing photo?", "GORO", "Hunter"],
                    ["This person helped me to realize I need to save Keitaro!", "YOSHINORI", "Natsumi"],
                    ["Scoutmaster Yoshi was drunk and looking for his...", "HAT", "Hunter"],
                    ["Who kept harassing Natsumi and Keitaro about fooling around?", "YOICHI", "Hiro"],
                    ["We stole this from the old man's office!", "PHOTO", "Yoichi"],
                    ["Who locked Spaghetti-boy and Four-eyes out of their room?", "TAIGA", "Yoichi"],
                    ["I called my brother to bring us a camera to make a...", "VIDEO", "Natsumi"],
                    ["Natsumi said he might feature the __ Sir Aiden and I cooked!", "FOOD", "Hiro"],
                    ["We're having a campaign to raise _____ for the camp!", "FUNDS", "Taiga"],
                    ["We're fixing this journal for...", "KEITARO", "Natsumi"]]
        
        
        
        response_text = ["Alright, let's get this first one!", "One down, four to go!",
                        "Hmmm, this third one is tricky...", "Number four, let's get it!",
                        "I hope I can get this last one..."]
        
        
        confirmation_message = ["Ready to go?", "Yes"]


    used_questions = []
    words_correct = 0
    top_sand = timer_length
    first_time = True
    confirmed = False
    page_index = 0
    paused = False
    characters_day = []
    game_over = False


    word = ""
    question = ""
    journal_character = ""
    current = 0
    top_area = ""
    letter_init_x = []
    letter_init_y = []


    icon_size = 111
    box_size = 136
    box_spacing = 20
    start_slot = 0
    slot_ypos = 375
    slot_padding = (box_size - icon_size) / 2


    show_result = True

    def stop_time() :
        global game_over
        if game_over == False and timer_display in config.overlay_functions:
            game_over = True
            config.overlay_functions.remove(timer_display)


    def get_unique_characters() :
        for i in range(0, len(days[str(journal_day)])) :
            if days[str(journal_day)][i][2].lower() not in characters_day :
                characters_day.append(days[str(journal_day)][i][2].lower())

    def get_unused_rand() :
        if len(used_questions) != len(days[str(journal_day)]) :
            random = randint(0, len(days[str(journal_day)]) - 1)
            if random in used_questions :
                return get_unused_rand()
            
            elif len(characters_day) > 0 and days[str(journal_day)][random][2].lower() not in characters_day :
                return get_unused_rand()
            else :
                
                if days[str(journal_day)][random][2].lower() in characters_day :
                    del characters_day[characters_day.index(days[str(journal_day)][random][2].lower())]
                used_questions.append(random)
                return random
        else :
            return False


    def new_word() :
        global current, word, question, start_slot, letter_init_x, letter_init_y, top_area, confirmed, journal_character
        current = 0
        letter_init_x = []
        letter_init_y = []
        
        if confirmed == False :
            if (persistent.current_lang == "Spanish"):
                top_area = "¡Bienvenido al Minijuego del Diario!"
            elif (persistent.current_lang == "Portuguese"):
                top_area = "Bem vindo ao Minigame do Diário!"
            else:
                top_area = "Welcome to the Journal Minigame!"
        else :
            unused_rand = get_unused_rand()
        
        if confirmed == False :
            journal_character = "Keitaro"
            word = confirmation_message[1]
            question = confirmation_message[0]
            confirmed = True
        else :
            
            top_area = response_text[words_correct]
            journal_character = days[str(journal_day)][unused_rand][2]
            word = list(days[str(journal_day)][unused_rand][1].lower())
            question = days[str(journal_day)][unused_rand][0]
        start_slot = (1920 - (len(word) * (box_size + box_spacing))) / 2
        
        for i in range(0, len(word)) :
            letter_init_x.append(randint(247, 1550))
            if randint(0,1) == 0 :
                letter_init_y.append(randint(91, 290))
            else:
                letter_init_y.append(randint(495, 715))

    def letter_dragged(drags, drop):
        if not drop :
            return
        
        if drop :
            drop_letter = drop.drag_name.split("_")[0]
            drop_index = drop.drag_name.split("_")[1]
            if drags[0].drag_name == drop_letter :
                global current
                
                drop_xpos = start_slot + (int(drop_index) * (box_size + box_spacing))
                drags[0].draggable = False
                drags[0].snap(drop_xpos, slot_ypos, .3)
                
                drop.droppable = False
                
                current += 1
            else :
                return
        
        
        if current == (len(word) - word.count(" ")):
            globals()['words_correct'] += 1
            if words_correct >= total_questions :
                renpy.jump('score_screen')
            return True


    def update_time() :
        global top_sand
        top_sand -= 1
        if top_sand <= 0 :
            stop_time()
            renpy.jump('score_screen')
        renpy.restart_interaction()
        return


    def timer_display() :
        
        if top_sand > 0 and paused == False:
            ui.timer(1.0, update_time, repeat=False)

transform alpha_dissolve:
    alpha 0.0
    linear 0.5 alpha 1.0
    on hide:
        linear 0.5 alpha 0


screen word_screen():
    $ global paused, journal_character

    add "images/ui/journal_minigame/" + journal_character + ".png"


    imagebutton auto "images/ui/journal_minigame/journal_btn_help_%s.png" action [Show('tutorial'), SetVariable("paused", True)] xpos 65 ypos 20

    bar value top_sand range timer_length bar_vertical True bottom_bar "images/ui/journal_minigame/hourglass_top.png" top_bar None xpos 47 ypos 710 xmaximum 180 ymaximum 125
    bar value timer_length - top_sand range timer_length bar_vertical True bottom_bar "images/ui/journal_minigame/hourglass_bottom.png" top_bar None xpos 53 ypos 875 xmaximum 180 ymaximum 125
    bar value words_correct range 5 bar_vertical True bottom_bar "images/ui/journal_minigame/score_bar.png" top_bar None ypos 32 ymaximum 710
    if top_sand != timer_length:
        add "images/ui/journal_minigame/hourglass_pour.png"

    text question xpos 425 ypos 870 xmaximum 1221 ymaximum 173 color "#000" font "Fonts/Halogen.ttf" size 45
    text top_area xalign 0.5 ypos 40 xmaximum 802 ymaximum 40 text_align 0.5 font "Fonts/Halogen.ttf"
    for i in range(0, len(word)):
        if word[i] != " ":
            add "images/ui/journal_minigame/placeholder.png" xpos start_slot + (i * (box_size + box_spacing)) ypos slot_ypos

    draggroup:
        for i in range(0, len(word)):
            $ letter = word[i]
            if letter != " ":
                drag:
                    drag_name letter + "_" + str(i)
                    draggable False
                    child "images/ui/journal_minigame/Blank.png"

                    xpos start_slot + (i * (box_size + box_spacing)) ypos slot_ypos

                drag:
                    drag_name letter
                    child "images/ui/journal_minigame/Letters/" + word[i].upper() + ".png"
                    droppable False
                    dragged letter_dragged
                    xpos letter_init_x[i] ypos letter_init_y[i]


style text_button_style:
    font "Fonts/Halogen.ttf"
    size 45
    hover_color "#000"
    color "#f00"


style tutorial_button_style:
    font "Fonts/appleberry.ttf"
    size 45
    hover_color "#000"
    color "#fff"

screen end:
    $ global show_result

    $ stop_time()

    if journal_day in (6, 10, 14, 18):
        add "bg_jmg_red_end"
    else:
        add "bg_jmg_green_end"

    imagebutton auto "images/ui/journal_minigame/journal_btn_help_%s.png" action Show('tutorial') xpos 65 ypos 20

    bar value timer_length - top_sand range timer_length bar_vertical True bottom_bar "images/ui/journal_minigame/hourglass_bottom.png" top_bar None xpos 53 ypos 875 xmaximum 180 ymaximum 125

    bar value words_correct range 5 bar_vertical True bottom_bar "images/ui/journal_minigame/score_bar.png" top_bar None ypos 32 ymaximum 710


    add "images/ui/journal_minigame/" + journal_character + ".png"
    if (persistent.current_lang == "Spanish"):

        add "images/ui/journal_minigame/ending/spanish/" + str(journal_day) + "_sp.png"
    elif (persistent.current_lang == "Portuguese"):

        add "images/ui/journal_minigame/ending/portuguese/" + str(journal_day) + "_p.png"
    else:

        add "images/ui/journal_minigame/ending/" + str(journal_day) + ".png"



    add "images/ui/journal_minigame/continue_plank.png"
    add "images/ui/journal_minigame/view_plank.png"

    if (persistent.current_lang == "Spanish"):
        if show_result == True:

            if words_correct > 0:
                add "images/ui/journal_minigame/spanish/end_complete_sp.png"
            else:
                add "images/ui/journal_minigame/spanish/end_failed_sp.png"

            imagebutton idle "images/ui/journal_minigame/spanish/view_sp_idle.png" hover "images/ui/journal_minigame/spanish/view_sp_hover.png" xpos 583 ypos 891:
                action SetVariable("show_result", False)
        else:

            add "images/ui/journal_minigame/spanish/view_sp_idle.png" xpos 583 ypos 891


        imagebutton idle "images/ui/journal_minigame/spanish/continue_sp_idle.png" hover "images/ui/journal_minigame/spanish/continue_sp_hover.png" xpos 1097 ypos 886:
            action [SetVariable("show_result", True), Jump("exit_game")]
    elif (persistent.current_lang == "Portuguese"):
        if show_result == True:

            if words_correct > 0:
                add "images/ui/journal_minigame/portuguese/end_complete_p.png"
            else:
                add "images/ui/journal_minigame/portuguese/end_failed_p.png"

            imagebutton idle "images/ui/journal_minigame/portuguese/view_idle_p.png" hover "images/ui/journal_minigame/portuguese/view_hover_p.png" xpos 583 ypos 891:
                action SetVariable("show_result", False)
        else:

            add "images/ui/journal_minigame/portuguese/view_idle_p.png" xpos 583 ypos 891


        imagebutton idle "images/ui/journal_minigame/portuguese/continue_idle_p.png" hover "images/ui/journal_minigame/portuguese/continue_hover_p.png" xpos 1097 ypos 886:
            action [SetVariable("show_result", True), Jump("exit_game")]
    else:
        if show_result == True:

            if words_correct > 0:
                add "images/ui/journal_minigame/end_complete.png"
            else:
                add "images/ui/journal_minigame/end_failed.png"

            imagebutton idle "images/ui/journal_minigame/view_idle.png" hover "images/ui/journal_minigame/view_hover.png" xpos 583 ypos 891:
                action SetVariable("show_result", False)
        else:

            add "images/ui/journal_minigame/view_idle.png" xpos 583 ypos 891


        imagebutton idle "images/ui/journal_minigame/continue_idle.png" hover "images/ui/journal_minigame/continue_hover.png" xpos 1097 ypos 886:
            action [SetVariable("show_result", True), Jump("exit_game")]

screen tutorial:
    $ global page_index, first_time, paused
    if (persistent.current_lang == "Spanish"):
        $ tutorial_screen = "images/ui/journal_minigame/spanish/tutorial_p" + str(page_index + 1) + "_sp.png"
    elif (persistent.current_lang == "Portuguese"):
        $ tutorial_screen = "images/ui/journal_minigame/portuguese/tutorial_p" + str(page_index + 1) + "_p.png"
    else:
        $ tutorial_screen = "images/ui/journal_minigame/tutorial_p" + str(page_index + 1) + ".png"
    add tutorial_screen


    if first_time == True:
        if page_index == 0:
            if (persistent.current_lang == "Spanish"):
                $ jmg_quit = "¿Estás seguro de que deseas saltarte este minijuego? No tendrás la oportunidad de obtener insignias."
                textbutton ">> SALTARSE EL MINIJUEGO" xalign .15 ypos 875 text_style "tutorial_button_style" action Show('confirm',
                message = jmg_quit,
                yes_action = [Hide('confirm'), Jump('exit_game')],
                no_action = Hide('confirm'))
            elif (persistent.current_lang == "Portuguese"):
                $ jmg_quit = "Você tem certeza que quer pular o minigame? Você não vai ter a chance de conseguir insígnias."
                textbutton ">> Pular Minijogo" xalign .15 ypos 875 text_style "tutorial_button_style" action Show('confirm',
                message = jmg_quit,
                yes_action = [Hide('confirm'), Jump('exit_game')],
                no_action = Hide('confirm'))
            else:
                $ jmg_quit = "Are you sure you would like to skip the minigame? You will not have the chance to earn badges."
                textbutton ">> Skip Minigame" xalign .15 ypos 875 text_style "tutorial_button_style" action Show('confirm',
                message = jmg_quit,
                yes_action = [Hide('confirm'), Jump('exit_game')],
                no_action = Hide('confirm'))


    if (persistent.current_lang == "Spanish"):
        if page_index == 3:
            if first_time:
                textbutton "A JUGAR >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("page_index", 0), SetVariable("first_time", False), Hide("tutorial"), Jump('game_start')]
            else:
                textbutton "A JUGAR >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("page_index", 0), Hide("tutorial"), SetVariable("paused", False)]
        if page_index < 3:
            textbutton "A JUGAR >" xalign .85 ypos 875 text_style "tutorial_button_style" action SetVariable("page_index", page_index + 1)
        if page_index > 0:
            textbutton "< VOLVER" xalign .15 ypos 875 text_style "tutorial_button_style" action SetVariable("page_index", page_index - 1)
    elif (persistent.current_lang == "Portuguese"):
        if page_index == 3:
            if first_time:
                textbutton "PRÓXIMO >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("page_index", 0), SetVariable("first_time", False), Hide("tutorial"), Jump('game_start')]
            else:
                textbutton "PRÓXIMO >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("page_index", 0), Hide("tutorial"), SetVariable("paused", False)]
        if page_index < 3:
            textbutton "PRÓXIMO >" xalign .85 ypos 875 text_style "tutorial_button_style" action SetVariable("page_index", page_index + 1)
        if page_index > 0:
            textbutton "< VOLTAR" xalign .15 ypos 875 text_style "tutorial_button_style" action SetVariable("page_index", page_index - 1)
    else:
        if page_index == 3:
            if first_time:
                textbutton "Next >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("page_index", 0), SetVariable("first_time", False), Hide("tutorial"), Jump('game_start')]
            else:
                textbutton "Next >" xalign .85 ypos 875 text_style "tutorial_button_style" action [SetVariable("page_index", 0), Hide("tutorial"), SetVariable("paused", False)]
        if page_index < 3:
            textbutton "Next >" xalign .85 ypos 875 text_style "tutorial_button_style" action SetVariable("page_index", page_index + 1)
        if page_index > 0:
            textbutton "< Prev" xalign .15 ypos 875 text_style "tutorial_button_style" action SetVariable("page_index", page_index - 1)


label exit_game:
    $ persistent.currency += words_correct
    $ renpy.save_persistent()
    $ _game_menu_screen = 'save'
    hide screen tutorial
    hide screen end
    hide screen word_screen
    $ renpy.jump(label_afterjournal)


label score_screen:
    hide countdown
    call screen end

label game_start:

    $ get_unique_characters()
    $ new_word()
    call screen word_screen
    $ globals()['words_correct'] = 0
    $ globals()['first_time'] = False

    $ config.overlay_functions.append(timer_display)
    while True:
        $ new_word()
        $ globals()['top_area'] = response_text[words_correct]
        call screen word_screen


label journal_start:
    $ _game_menu_screen = None

    if journal_day in (6, 10, 14, 18):
        scene bg_jmg_red
    else:
        scene bg_jmg_green


    $ renpy.choice_for_skipping()

    python:
        used_questions = []
        words_correct = 0
        top_sand = timer_length
        first_time = True
        confirmed = False
        page_index = 0
        paused = False
        word = ""
        question = ""
        current = 0
        top_area = ""
        letter_init_x = []
        letter_init_y = []
        journal_character = ""
        started = False
        characters_day = []
        game_over = False

    if first_time:
        call screen tutorial
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
