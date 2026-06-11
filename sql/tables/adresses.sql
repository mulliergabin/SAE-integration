CREATE TABLE adresses(
   id_adresse varchar(100) primary key,
   numero VARCHAR(100),
   nom_voie VARCHAR(100),
   code_voie VARCHAR(100),
   suffixe VARCHAR(100),
   latitude float,
   longitude float,
   id_commune varchar(5) references villes(id_commune)
);