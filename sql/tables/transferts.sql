create table transferts(
    id_mutation varchar(100) references mutations(id_mutation),
    id_parcelle varchar(100) references parcelles(id_parcelle),
    primary key (id_mutation, id_parcelle)
);