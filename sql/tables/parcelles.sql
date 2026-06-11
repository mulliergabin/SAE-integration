create table parcelles(
    id_parcelle varchar(100) primary key,
    ancien_id_parcelle varchar(100),
    id_adresse varchar(100) references adresses(id_adresse)
);