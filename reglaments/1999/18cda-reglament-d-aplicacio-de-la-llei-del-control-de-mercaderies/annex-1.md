# Annex 1
Presentació en suport magnètic de la declaració del Llibre de Registre
Es crearà el suport mitjançant una generació automàtica per part d'un programa tancat que no permeti manipulació de les dades. Aquest punt serà revisat per personal qualificat.
El suport tindrà el format estàndard següent:
A. Llibre de registre de factures emeses
1. El suport haurà de complir les característiques següents:
Disquet de 3 " de doble cara, alta densitat (1,44 MB) Contindrà un fitxer amb el nom LLFACEME amb codi ASCII.
2. Presentació del suport magnètic:
El suport magnètic durà una etiqueta exterior on s'especificaran les dades següents en aquest mateix ordre:
a) Tipus de declaració (factures emeses)
b) Data inici període declaració
c) Data fi període declaració
d) Cognoms i nom o raó social
e) Nombre total de registres de l'arxiu
f) Data de lliurament del suport
Només caldrà que hi consti la dada corresponent precedida de la lletra (ex. b) 30/10/1999).
En el cas que l'arxiu consti de més d'un suport magnètic, totes les etiquetes estaran numerades seqüencialment (1/N, 2/N, ...), en què N és el nombre total de suports de què consta l'arxiu.
3. Descripció dels registres:
El fitxer contindrà un primer registre de capçalera (Disseny I), que identificarà el declarant, i els registres de detall, que contindran cada una de les factures emeses amb el format definit amb el Disseny II. Tots els camps numèrics es presentaran alineats a la dreta i omplerts amb zeros per l'esquerra, sense signe i sense empaquetar. Tots els camps tindran contingut si no s'especifica el contrari a la descripció.
Disseny I | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 1 = Capçalera
Tipus mercaderia | N | 1 | S | 1 = Tabac; 2=Substàncies estupefaents; 3=Substàncies explosives; 4=màquines escurabutxaques
Núm. Llicència | A | 10 | S | Número de llicència del declarant
Nom o raó social | A | 50 | S | Cognoms i nom o raó social
Data inici període | N | 8 | S | DDMMAAAA
Data fi període | N | 8 | S | DDMMAAAA
Total registres | N | 3 | S | Nombre de registres detall
Disseny II | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 2 = Detall factures emeses
Núm. Declaració | N | 5 | S | Número identificador de la declaració
Data | N | 8 | S | Data factura, format DDMMAAAA
Núm. Factura | N | 15 | S | Número de la factura
Nom o raó social | A | 50 | S | Cognoms i Nom o raó social del client
Núm. Llicència | N | 10 | S | Número de llicència o identificador DNI)
Mercaderia | A | 30 | S | Descripció de la mercaderia
Comunitari | A | 1 | S | S/N
Quantitat | N | 10 | S | Quantitat articles de la factura
Import | N | 17 | S | Import total de la factura, format:14+2 decimals i la coma
B. Llibre de Registre de factures rebudes
1. El suport haurà de complir les característiques següents:
Disquet de 3 " de doble cara, alta densitat (1,44 MB) Contindrà un fitxer amb el nom LLFACREB amb codi ASCII
2. Presentació del suport magnètic:
El suport magnètic durà una etiqueta exterior on s'especificaran les dades següents en aquest ordre:
a) Tipus de declaració (factures rebudes)
b) Data inici període declaració
c) Data fi període declaració
d) Cognoms i nom o raó social
e) Nombre total de registres de l'arxiu
f) Data de lliurament del suport
Només caldrà que hi consti la dada corresponent precedida de la lletra (ex. b) 30/10/1999).
En el cas que l'arxiu consti de més d'un suport magnètic, totes les etiquetes estaran numerades seqüencialment (1/N, 2/N, ...), en que N és el nombre total de suports de què consta l'arxiu.
3. Descripció dels registres:
El fitxer contindrà un primer registre de capçalera (Disseny I) que identificarà el declarant, i els registres de detall, que contindran cada una de les factures rebudes amb el format definit amb el Disseny II. Tots els camps numèrics es presentaran alineats a la dreta i omplerts amb zeros per l'esquerra, sense signe i sense empaquetar. Tots els camps tindran contingut si no s'especifica el contrari a la descripció.
Disseny I | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 1 = Capçalera
Tipus mercaderia | N | 1 | S | 1 = Tabac; 2=Substàncies estupefaents; 3=Substàncies explosives; 4=màquines escurabutxaques
Núm. Llicència | A | 10 | S | Número de llicència del declarant
Nom o raó social | A | 50 | S | Cognoms i nom o raó social
Data inici període | N | 8 | S | DDMMAAAA
Data fi període | N | 8 | S | DDMMAAAA
Total registres | N | 3 | S | Nombre de registres detall
Disseny II | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 3 = Detall factures rebudes
Núm. Declaració | N | 5 | S | Número identificador de la declaració
Data | N | 8 | S | Data factura, format DDMMAAAA
Núm. Factura | N | 15 | S | Número de la factura
Nom o raó social | A | 50 | S | Cognoms i Nom o raó social del proveïdor
Núm. Llicència | N | 10 | S | Número de llicència del proveïdor
Mercaderia | A | 30 | S | Descripció de la mercaderia
Comunitari | A | 1 | S | S/N
Quantitat | N | 10 | S | Quantitat articles de la factura
Import | N | 17 | S | Import total de la factura, format:14+2 decimals i la coma
C. Llibre de registre d'existències
1. El suport haurà de complir les característiques següents:
Disquet de 3 " de doble cara, alta densitat (1,44 MB) Contindrà un fitxer amb el nom LLESTOC amb codi ASCII.
2. Presentació del suport magnètic:
El suport magnètic durà una etiqueta exterior on s'especificaran les dades següents en aquest mateix ordre:
a) Tipus de declaració (existències)
b) Data inici període declaració
c) Data fi període declaració
d) Cognoms i nom o raó social
e) Nombre total de registres de l'arxiu
f) Data de lliurament del suport
Només caldrà que hi consti la dada corresponent precedida de la lletra (ex. b) 30/10/1999).
En el cas que l'arxiu consti de més d'un suport magnètic, totes les etiquetes estaran numerades seqüencialment (1/N, 2/N, ...), en què N és el nombre total de suports de què consta l'arxiu.
3. Descripció dels registres:
El fitxer contindrà un primer registre de capçalera (Disseny I), que identificarà el declarant, i els registres de detall, que contindran cada una de les entrades/sortides amb el format definit amb el Disseny II aniran precedits d'un registre Disseny III, que contindrà el tipus de mercaderia i l'estoc inicial d'aquest tipus de mercaderia. Finalment, per cada tipus de mercaderia existirà un registre de subtotal entrades/sortides (Disseny IV), que vindrà després de cada grup de registres de la mateixa mercaderia.
Tots els camps numèrics es presentaran alineats a la dreta i omplerts amb zeros per l'esquerra, sense signe i sense empaquetar. Tots els camps tindran contingut si no s'especifica el contrari a la descripció.
Disseny I | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 1 = Capçalera
Tipus mercaderia | N | 1 | S | 1 = Tabac; 2=Substàncies estupefaents; 3=Substàncies explosives; 4=màquines escurabutxaques
Núm. Llicència | A | 10 | S | Número de llicència del declarant
Nom o raó social | A | 50 | S | Cognoms i nom o raó social
Data inici període | N | 8 | S | DDMMAAAA
Data fi període | N | 8 | S | DDMMAAAA
Total registres | N | 3 | S | Nombre de registres detall
Disseny II | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 4 = Detall existències
Núm. Declaració | N | 5 | S | Número identificador del moviment
Data | N | 8 | S | Data factura, format DDMMAAAA
Comunitari | A | 1 | S | S/N
Entrada/sortida | A | 1 | S | E = entrada; S = sortida
Quantitat | N | 10 | S | Quantitat articles de la factura
Estoc | N | 15 | S | Quantitat d’estoc
Disseny III | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 5 = Capçalera de cada tipus mercaderia
Mercaderia | A | 30 | S | Descripció de la mercaderia
Estoc | N | 15 | S | Quantitat inicial d’estoc
Disseny IV | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 6 = Detall factures rebudes
Total registres | N | 5 | S | Nombre total de registres de la mercaderia
Entrades | N | 10 | S | Quantitat articles entrats
Sortides | N | 10 | S | Quantitat articles venuts
D. Llibre de registre d'emmagatzematge per compte de tercers
1. El suport haurà de complir les característiques següents:
Disquet de 3 " de doble cara, alta densitat (1,44 MB) Contindrà un fitxer amb el nom LLEMMTER amb codi ASCII 2. Presentació del suport magnètic:
El suport magnètic durà una etiqueta exterior on s'especificaran les dades següents en aquest mateix ordre:
a) Tipus de declaració (emmagatzematge)
b) Data inici període declaració
c) Data fi període declaració
d) Cognoms i nom o raó social
e) Nombre total de registres de l'arxiu
f) Data de lliurament del suport
Només caldrà que hi consti la dada corresponent precedida de la lletra (ex. b) 30/10/1999).
En el cas que l'arxiu consti de més d'un suport magnètic, totes les etiquetes estaran numerades seqüencialment (1/N, 2/N, ...), en què N és el nombre total de suports de què consta l'arxiu.
3. Descripció dels registres:
El fitxer contindrà un primer registre de capçalera (Disseny I), que identificarà el declarant, i els registres de detall, que contindran cada una de les entrades/sortides amb el format definit amb el Disseny II.
Tots els camps numèrics es presentaran alineats a la dreta i omplerts amb zeros per l'esquerra, sense signe i sense empaquetar. Tots els camps tindran contingut si no s'especifica el contrari a la descripció.
Disseny I | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 1 = Capçalera
Tipus mercaderia | N | 1 | S | 1 = Tabac; 2=Substàncies estupefaents; 3=Substàncies explosives; 4=màquines escurabutxaques
Núm. Llicència | A | 10 | S | Número de llicència del declarant
Nom o raó social | A | 50 | S | Cognoms i nom o raó social
Data inici període | N | 8 | S | DDMMAAAA
Data fi període | N | 8 | S | DDMMAAAA
Total registres | N | 3 | S | Nombre de registres detall
Disseny II | Tipus | Mida | Obligat. | Descripció
Tipus de registre | N | 1 | S | 7 = Detall factures rebudes
Núm. Declaració | N | 5 | S | Número identificador de la declaració
Data | N | 8 | S | Data entrada/sortida de la mercaderia, format DDMMAAAA
Nom o raó social | A | 50 | S | Cognoms i nom o raó social del propietari
Núm. Llicència | N | 10 | S | Número de llicència o DNI del propietari
Mercaderia | A | 30 | S | Descripció de la mercaderia
Entrada | N | 10 | S | Quantitat d'article que entra
Sortida | N | 10 | S | Quantitat d'article que surt
Estoc | N | 10 | S | Quantitat total de l'article d'aquest propietari
