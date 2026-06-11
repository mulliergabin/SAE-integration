create table villes (
    id_commune varchar(5) primary key,
    nom_ville varchar(100),
    code_postal varchar(5),
    ancien_code_commune varchar(5),
    ancien_nom varchar(100),
    code_departement varchar(2)
)