# Annex III
Norma tècnica de les xarxes de distribució interior de fibra òptica
1. Objecte
L’objecte de la present norma tècnica es definir els criteris que s’han de complir per a la realització i l’execució de projectes d’instal·lació vertical de fibra òptica (FTTH).
Un dels criteris principals a respectar és l’ús dels materials, normes de realització de projecte, acreditació de l’empresa instal·ladora (acreditació lliurada per STA).
Aquets criteris seran preceptius per assolir l‘acceptació de la xarxa interior resultant de l’execució dels projectes d’instal·lació vertical per part d‘STA.
2. Glossari de terminologia FTTH
* As Built: Document on es reflexa el detall de l’obra realitzada amb totes les modificacions que s’han introduït respecte al projecte
* Connector SC/APC: tipus de connectors utilitzat per STA
CP Terminologia especifica d’STA per designar un tipus determinat de cofret
CPO Terminologia especifica d’STA per designar un tipus determinat de cofret
CPi Terminologia especifica d’STA per designar un tipus determinat de cofret
CP1 Terminologia especifica d’STA per designar un tipus determinat de cofret
CP2 Terminologia especifica d’STA per designar un tipus determinat de cofret
* FTTH ( Fiber To The Home ): acrònim angles per Fibra fins a la llar
* Lovatge: bucles que es realitzen per recollir la fibra sobrant
* ONT (Optical Network Terminal): acrònim angles per terminal òptic de Xarxa
*ODO Terminologia especifica d’STA per designar un tipus determinat de cofret
* Pigtail: Cable monofibra preconectoritzat a fàbrica en un extrem connector (típicament s’empalma en el extrem d’un cable).
PR1 Terminologia especifica d’STA per designar un tipus determinat de cofret
* PS: Punt de Servei ( ex. Vivenda,local,.)
* Roseta: Punt de terminació dels cables en la llar, vivenda. del client.
3. Arquitectura de vertical
Com a norma general, cada unitat immobiliària ha d’estar connectada amb una línea interior de fibra òptica a una posició del cofret de Telecomunicacions.
A l’interior de la vivenda, la xarxa de fibra òptica s’acabarà en un element anomenat roseta òptica.
La línia interior esta compresa per:
-Connectors
-Cable distribució vertical
-Distribució en planta
-Caixes de distribució/segregació interiors
-Empalmes
-Rosetes
-Petits material i accessoris.
Sinòptic amb els diferents element de la xarxa interior
4. Criteris de disseny
Per la realització dels projectes verticals es pot utilitzar una de les dues topologies possibles o un barreja de les mateixes.
Les dues topologies possibles per una línia interior sòn:
* Topologia amb cable monofibra: En aquest cas un únic cable de fibra òtica està utilitzat entre el cofret de telecomunicacions i la roseta òptica i no es podran fer empalmes.
* Topologia amb cable multifibra: En aquest cas un cable amb vàries fibres està utilitzat en la galeria de serveis i es van segregant fibres que s’empalmen als cables monofibra que van a casa del client, aquest cables estaran preconnectoritzats a fabrica.
En tots els cassos es tindrà en compte la capacitat màxima de gestió de fibres dels cofret utilitzats per STA segons indicat en Taula annex III.1
En els edificis en els que per les seves dimensions i nombre de clients no sigui necessari la instal·lació de caixes de distribució/segregació interiors, la instal·lació es realitzarà directament amb un cable individual des del cofret fins a la roseta.
Únicament es podran realitzar empalmes en la roseta i en les distribució/segregació interior.
Per terminar els cables amb connectors SC/APC en la roseta es podrà instal·lar connectors mecànics o Pig-Tails.
4.1. Criteris generals per la realització del projecte vertical
En el moment de fer el disseny del projecte es respectaran els següents criteris:
· Es tindrà en compte la capacitat màxima d’entrada i gestió de cables per el cofret l’edifici, segons taula de l’annex III.1
· Es preveurà com a mínim una connexió de FO per vivenda i si existeixen locals comercials es recomanen dos o tres connexions per cada local.
· Tot el camí del cablejat vertical estarà realitzat per zones publiques sense requerir per el seu manteniment la utilització d’escales de mes de 4 m, cistelles o l’accés a cap zona privativa
· la instal·lació en l’interior del edifici es farà pels camins de cables.
· En els cables multifibra es preveurà una reserva de Fibra Òptica per futures necessitats de 25% a 30% (aquestes reserves es portaran fins al final dels respectius cables)
· Per completar la connexió de fibra òptica amb un client es podrà realitzar un únic empalmament en una de les caixes de distribució/segregació.
· Les FO empalmades en la caixa de distribució/segregació disposaran duna reserva de FO superior a 1 metre per futures manipulacions
· Les caixes de distribució/segregació estaran situades:
o En zones de fàcil accés
o A una alçada de 1,5 metres (centre de la caixa)
o Disposaran d’un mínim de 25% de posicions lliures per futures ampliacions
Aquests criteris es respectaran sempre, tret que per motius constructius específics de l’edifici sigui recomanable canviar el tipus de vertical per un altre de diferent o fer una instal·lació mixta.
4.2. Codificació de cables d’escomesa interior
Els cables d’escomesa interior es codificaran, seguint el següent format:
* Cable per distribució directa d’una FO: El cable s’etiquetarà amb una D per indicar que no passa per caixes de distribució/segregació seguida de dos dígits. A títol d’exemple: D-01. Aquests dos dígits, seran únics a nivell de cofret i permetran identificar l’element a partir de la seva correspondència amb les eines d’inventari d’STA, lloc on es podrà extreure tota la informació necessària (assignació recorregut, etc.) a partir de les dades lliurades en el projecte d’instal·lació vertical.
* Cable multifibra: El cable es codificarà amb una M per indicar que és un cable multifibra seguit de dos dígits. A títol d’exemple: M-02. Aquests dos dígits, seran únics a nivell de cofret i permetran identificar l’element a partir de la seva correspondència amb les eines d’inventari d’STA, lloc on es podrà extreure tota la informació necessària (assignació recorregut, etc.).
Cadascuna de les fibres del cable estan numerades o identificades amb un codi de colors que prement identificar el Nº de la fibra en el cable. En el moment de fer segregacions es respectarà aquesta codificació.
Codificació cables | | | |
Cable | Directe | Si és cable d’una fibra | D-nn* | D-nn*
Multifibra | Si és un cable de 12 fibres | M12-nn* | M12-nn*
Si és un cable de 24 fibres | M24-nn* | M24-nn*
Nota: nn: numero únic correlatiu a nivell de cofret i edifici
4.3. Codificació de Fibres òptiques
Les FO es codificaran, amb el codi del cable i el numero de la fibra dins del cable:
codificació cables
cable | Directe | Si és un cable d'una fibra | D-nn
Multifibra | Si és un cable de 12 fibres | M12-nn-xx*
Si és un cable de 24 fibres | M24-nn-xx*
Nota: xx: numero únic correlatiu a nivell de cable
4.4. Codificació de Caixes de distribució/segregació interior
Cada caixa de distribució/segregació interior tindrà assignada per projecte una etiqueta amb un número de dos dígits. Aquest serà únic a nivell de cable i permetrà identificar l’element a partir de la seva correspondència amb les eines d’inventari d’STA, lloc on es podrà extreure tota la informació necessària (assignació, ubicació…)
codificació caixes de distribució/segregació | |
Caixa segregació | Número de 2 dígits únic a nivell de cable | xx
4.5. Distribució en planta
Cada unitat immobiliària ha d’estar connectada amb una fibra a una posició del cofret de Telecomunicacions.
A l’interior de la vivenda, la xarxa de fibra òptica s’acabarà en un element anomenat roseta òptica.
En l’esquema adjunt es pot veure una representació dels diferents elements de la distribució de planta
5. Procés d’acceptació del projecte vertical realitzat.
En el moment de la sol·licitud d’un projecte de canalitzacions i/o serveis, la propietat o propietat mitjançant Tècnic Competent ha de lliurar el seu projecte d’infraestructura vertical de FTTH.
STA verificarà que el projecte s’ajusta a les necessitats de l’edifici i compleix amb el contingut en la present norma tècnica.
En el quadre adjunt es pot veure el flux per la validació d’un projecte.
6. Documentació del projecte
6.1. Documentació a lliurar
Tots els documents a lliurar s’identificaran amb l’adreça de l’edifici i versió
Per identificar la versió es fa servir la data amb el següent format any/mes/dia
Ex.: Av Carlemany Nº 10 V 100415
La documentació a lliurar pel projecte comprendrà:
* La sol·licitud del projecte de canalitzacions tal com especificat en la norma tècnica de construcció de rases i cambres.
* El projecte vertical (veure exemple en annex III.2)
7. Criteris de realització del projecte (construcció)
7.1. Criteris específics per la realització del projecte vertical (construcció)
Durant la realització del projecte es seguiran els següents criteris:
* El cofret d’FTTH estarà situat d’acord amb el que s’especifica en el Reglament d’infraestructures de telecomunicacions del Principat d’Andorra.
* La instal·lació en l’interior del edifici es farà pels camins de cables.
A continuació s’adjunta un sinòptic d’una instal·lació per camí de cable.
7.2. Materials
Per a la realització dels projectes s’utilitzaran els materials llistats en la versió del document “Materials seleccionats per projectes verticals” que estigui vigent en el moment de la realització de cada projecte i que serà lliurat pel departament tècnic d’STA a petició de la propietat o de l’empresa instal·ladora.
El procés d’homologació de materials s’obrirà de manera periòdica per tal d’avaluar la incorporació de nous materials a proposta de subministradors, enginyeries o altres actors involucrats a fi i efecte d’incorporar les actualitzacions tecnològiques del mercat a la xarxa de fibra òptica.
7.3. Etiquetatge
Per fer l’etiquetatge dels diferents elements del projecte s’utilitzarà un dels diferents models d’etiquetes seleccionats per STA.
* Els cables i caixes de segregació:
S’etiquetaran seguint la nomenclatura utilitzada en el projecte.
* Cable entrada a la llar:
En el cas que no es tracti d’un cable de distribució directa, el cable que uneix la caixa de distribució amb la roseta s’etiquetarà dins la roseta i la caixa de distribució amb el codi de la fibra,definit segons nomenclatura.
* Roseta:
En l’interior de la roseta es col·locarà una etiqueta amb data de mesura, atenuació i empresa i es precintarà per evitar manipulacions.
7.4. Empresa instal·ladora
La instal·lació estarà realitzada per una empresa degudament acreditada per STA
7.4.1. Validació d’empresa instal·ladora
Per obtenir l’acreditació d’instal·lador d’FTTH serà necessari:
- Assistir a les formacions periòdiques dels subministradors de materials. (2 vegades a l’any o quan existeixi un nou material homologat)
- Justificar que es disposa de màquina per mesurar potencies òptiques, de les eines necessàries per fer empalmes òptics, kit de neteja de connectors i restant material necessari escaient per a la realització de la tasca d’instal.lador. STA podrà posar a disposició de les empreses un llistat de material actualitzat.
- Certificat de calibració dels equips de mesura.
- Absència d’expedient obert a STA per mala praxi o activitat inadequada i/o il.lícita vinculada amb les telecomunicacions.
7.4.2. Retirada de l’acreditació a una empresa instal·ladora
Serà motiu de retirada de l’acreditació d’instal·lador d’FTTH:
- L’incompliment o la concurrència de qualsevol dels requisits exigibles per a l’obtenció de l’acreditació continguts en l’anterior apartat 7.4.1.
- La detecció d’un percentatge d’incidències, superior al 5% de les instal·lacions fetes.
- Que l’empresa deixi de disposar de personal amb la formació indicada en l’anterior apartat 7.4.1. En aquest cas l’empresa ha d’avisar a STA d’aquesta circumstància immediatament. Pel cas que la persona amb la formació idònia indicada canviés d’empresa, aquesta nova empresa no serà considerada com a empresa instal.ladora, sinó que serà necessari que la nova empresa –si ho desitja- iniciï el procés d’acreditació.
8. Acceptació de projecte constructiu
8.1. Procés d’acceptació de projecte vertical (construcció)
Durant el procés d’acceptació del projecte vertical es comprovarà que es compleixen els següents punts:
* Els connectors de la vertical han d’estar connectats en la seva respectiva posició de cofret.
* Que s’ha lliurat l’As Built degudament complimentat amb tota la informació corresponent a l’obra realitzada i les dades corresponents a les posicions de cofret, caixes de distribució/segregació, cables, fibra òptica utilitzada, mesures de potencia,.
* Que el projecte i/o As Built sigui adequat amb les necessitats de l’edifici
* Que els materials utilitzats siguin conformes amb el llistat de materials “Materials seleccionats per projectes verticals” vigent en el moment de la construcció.
En el quadre adjunt es pot veure el flux a seguir durant l’acceptació del projecte constructiu d’un edifici.
8.2. Documentació As Built
El constructor enviarà a STA el document AS-BUILT amb el detall de l’obra i el mesures realitzades
En annex III.3 es pot veure un exemple del AS-BUILT demanat.
8.3. Mesures a realitzar
Un cop realitzada la construcció del projecte vertical es realitzaran les pertinents mesures d’atenuació.
Metodologia de realització de la mesura:
- Instal·lació de roseta,
- Connector de cofret instal·lat
- Mesura desprès del adaptador
- Equip de mesura calibrat
Les mesures es realitzaran amb dues longitud d’ona (1310 i 1490 nm.). El resultat d’aquestes mesures han de ser inferiors a:
1,6 db d’atenuació, entre el connector cofret i el de roseta òptica.
0,25 db en el empalme en la caixa de distribució/segregació interior
Es completarà el document As Built amb el resultat de les mateixes adjuntant al document còpia dels resultat de les mesures i còpia del certificat de calibració de l’equip utilitzat.
