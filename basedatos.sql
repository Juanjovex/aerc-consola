CREATE DATABASE IF NOT EXISTS rc_consola;
use rc_consola;

CREATE TABLE roles(
    id          int(25) auto_increment not null,
    nombre      varchar(100) not null,
    CONSTRAINT pk_roles PRIMARY KEY(id),
    CONSTRAINT uq_rol UNIQUE(nombre)
)ENGINE=InnoDb;

CREATE TABLE cargos(
    id          int(25) auto_increment not null,
    nombre      varchar(150) not null,
    CONSTRAINT pk_cargos PRIMARY KEY(id),
    CONSTRAINT uq_cargo UNIQUE(nombre)
)ENGINE=InnoDb;

CREATE TABLE usuarios(
    id          int(25) auto_increment not null,
    nombre      varchar(100) not null,
    apellidos   varchar(255) not null,
    email       varchar(255) not null,
    password    varchar(255) not null,
    fecha       date not null,
    rol_id      int(25) not null,
    cargo_id    int(25),
    CONSTRAINT pk_usuarios PRIMARY KEY(id),
    CONSTRAINT uq_email UNIQUE(email),
    CONSTRAINT fk_usuario_rol FOREIGN KEY(rol_id) REFERENCES roles(id),
    CONSTRAINT fk_usuario_cargo FOREIGN KEY(cargo_id) REFERENCES cargos(id)
)ENGINE=InnoDb;

INSERT INTO roles VALUES(null, 'Aseguramiento de la calidad');
INSERT INTO roles VALUES(null, 'Evaluador');
