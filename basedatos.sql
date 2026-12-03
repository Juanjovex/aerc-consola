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

CREATE TABLE centros(
    id          int(25) auto_increment not null,
    nombre      varchar(200) not null,
    regional    varchar(100) not null,
    CONSTRAINT pk_centros PRIMARY KEY(id)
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
    centro_id   int(25) not null,
    CONSTRAINT pk_usuarios PRIMARY KEY(id),
    CONSTRAINT uq_email UNIQUE(email),
    CONSTRAINT fk_usuario_rol FOREIGN KEY(rol_id) REFERENCES roles(id),
    CONSTRAINT fk_usuario_cargo FOREIGN KEY(cargo_id) REFERENCES cargos(id),
    CONSTRAINT fk_usuario_centro FOREIGN KEY(centro_id) REFERENCES centros(id)
)ENGINE=InnoDb;

CREATE TABLE programas(
    id          int(25) auto_increment not null,
    nombre      varchar(200) not null,
    CONSTRAINT pk_programas PRIMARY KEY(id)
)ENGINE=InnoDb;

CREATE TABLE programas_centros(
    id          int(25) auto_increment not null,
    programa_id int(25) not null,
    centro_id   int(25) not null,
    CONSTRAINT pk_programas_centros PRIMARY KEY(id),
    CONSTRAINT uq_programa_centro UNIQUE(programa_id, centro_id),
    CONSTRAINT fk_programa_centro_programa FOREIGN KEY(programa_id) REFERENCES programas(id),
    CONSTRAINT fk_programa_centro_centro FOREIGN KEY(centro_id) REFERENCES centros(id)
)ENGINE=InnoDb;

CREATE TABLE registros_calificados(
    id                  int(25) auto_increment not null,
    programa_centro_id  int(25) not null,
    numero              varchar(50) not null,
    fecha_inicio        datetime not null,
    fecha_fin           datetime not null,
    CONSTRAINT pk_registros_calificados PRIMARY KEY(id),
    CONSTRAINT uq_numero UNIQUE(numero),
    CONSTRAINT fk_registro_programa_centro FOREIGN KEY(programa_centro_id) REFERENCES programas_centros(id)
)ENGINE=InnoDb;

CREATE TABLE condiciones(
    id          int(25) auto_increment not null,
    nombre      varchar(200) not null,
    CONSTRAINT pk_condiciones PRIMARY KEY(id)
)ENGINE=InnoDb;

CREATE TABLE items(
    id              int(25) auto_increment not null,
    condicion_id    int(25) not null,
    codigo          varchar(20) not null,
    nombre          varchar(255) not null,
    CONSTRAINT pk_items PRIMARY KEY(id),
    CONSTRAINT uq_codigo UNIQUE(codigo),
    CONSTRAINT fk_item_condicion FOREIGN KEY(condicion_id) REFERENCES condiciones(id)
)ENGINE=InnoDb;

CREATE TABLE autoevaluaciones(
    id              int(25) auto_increment not null,
    registro_id     int(25) not null,
    usuario_id      int(25) not null,
    fecha           datetime not null,
    numero          int(25) not null,
    CONSTRAINT pk_autoevaluaciones PRIMARY KEY(id),
    CONSTRAINT uq_autoevaluacion UNIQUE(registro_id, numero),
    CONSTRAINT fk_autoevaluacion_registro FOREIGN KEY(registro_id) REFERENCES registros_calificados(id),
    CONSTRAINT fk_autoevaluacion_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
)ENGINE=InnoDb;

CREATE TABLE evidencias(
    id                  int(25) auto_increment not null,
    autoevaluacion_id   int(25) not null,
    item_id             int(25) not null,
    nombre              varchar(200) not null,
    archivo             varchar(255) not null,
    fecha               date not null,
    CONSTRAINT pk_evidencias PRIMARY KEY(id),
    CONSTRAINT fk_evidencia_autoevaluacion FOREIGN KEY(autoevaluacion_id) REFERENCES autoevaluaciones(id),
    CONSTRAINT fk_evidencia_item FOREIGN KEY(item_id) REFERENCES items(id)
)ENGINE=InnoDb;

CREATE TABLE evaluaciones(
    id              int(25) auto_increment not null,
    evidencia_id    int(25) not null,
    usuario_id      int(25) not null,
    estado          varchar(20) not null,
    nota            float(5,2),
    observacion     MEDIUMTEXT,
    fecha           date,
    CONSTRAINT pk_evaluaciones PRIMARY KEY(id),
    CONSTRAINT uq_evaluador UNIQUE(evidencia_id, usuario_id),
    CONSTRAINT fk_evaluacion_evidencia FOREIGN KEY(evidencia_id) REFERENCES evidencias(id),
    CONSTRAINT fk_evaluacion_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
)ENGINE=InnoDb;

INSERT INTO roles VALUES(null, 'Aseguramiento de la Calidad');
INSERT INTO roles VALUES(null, 'Evaluador');

INSERT INTO cargos VALUES(null, 'Aprendiz');
INSERT INTO cargos VALUES(null, 'Instructor');
INSERT INTO cargos VALUES(null, 'Egresado');
INSERT INTO cargos VALUES(null, 'Coordinador Académico');
INSERT INTO cargos VALUES(null, 'Subdirector de Centro');

INSERT INTO centros VALUES(null, 'Centro Agropecuario', 'Cauca');
INSERT INTO centros VALUES(null, 'Centro de Teleinformática y Producción Industrial', 'Cauca');
INSERT INTO centros VALUES(null, 'Centro de Comercio y Servicios', 'Cauca');
INSERT INTO centros VALUES(null, 'Centro de Electricidad y Automatización Industrial', 'Valle del Cauca');
INSERT INTO centros VALUES(null, 'Centro Minero', 'Boyacá');

INSERT INTO programas VALUES(null, 'Análisis y Desarrollo de Software');
INSERT INTO programas VALUES(null, 'Gestión Contable y de Información Financiera');
INSERT INTO programas VALUES(null, 'Gestión de Empresas Pecuarias');
INSERT INTO programas VALUES(null, 'Producción Agropecuaria Ecológica');
INSERT INTO programas VALUES(null, 'Gestión Documental');
INSERT INTO programas VALUES(null, 'Automatización Industrial');
INSERT INTO programas VALUES(null, 'Mantenimiento de Equipo Biomédico');
INSERT INTO programas VALUES(null, 'Procesamiento y Conservación de Alimentos');

INSERT INTO programas_centros VALUES(null, 1, 1);
INSERT INTO programas_centros VALUES(null, 1, 2);
INSERT INTO programas_centros VALUES(null, 1, 3);
INSERT INTO programas_centros VALUES(null, 2, 1);
INSERT INTO programas_centros VALUES(null, 2, 3);
INSERT INTO programas_centros VALUES(null, 3, 1);
INSERT INTO programas_centros VALUES(null, 4, 1);
INSERT INTO programas_centros VALUES(null, 5, 3);
INSERT INTO programas_centros VALUES(null, 6, 4);
INSERT INTO programas_centros VALUES(null, 7, 4);
INSERT INTO programas_centros VALUES(null, 8, 1);
INSERT INTO programas_centros VALUES(null, 8, 5);

INSERT INTO registros_calificados VALUES(null, 1, 'Res. 005371', '2021-05-10', '2028-05-10');
INSERT INTO registros_calificados VALUES(null, 2, 'Res. 012845', '2022-03-15', '2029-03-15');
INSERT INTO registros_calificados VALUES(null, 4, 'Res. 004410', '2019-08-20', '2026-08-20');
INSERT INTO registros_calificados VALUES(null, 4, 'Res. 016620', '2026-06-12', '2033-06-12');
INSERT INTO registros_calificados VALUES(null, 6, 'Res. 000874', '2020-01-20', '2027-01-20');
INSERT INTO registros_calificados VALUES(null, 7, 'Res. 002233', '2019-02-01', '2026-02-01');

INSERT INTO condiciones VALUES(null, 'Denominación');
INSERT INTO condiciones VALUES(null, 'Justificación');
INSERT INTO condiciones VALUES(null, 'Aspectos curriculares');
INSERT INTO condiciones VALUES(null, 'Organización de actividades académicas y proceso formativo');
INSERT INTO condiciones VALUES(null, 'Investigación, innovación y/o creación artística y cultural');
INSERT INTO condiciones VALUES(null, 'Relación con el sector externo');
INSERT INTO condiciones VALUES(null, 'Instructores');
INSERT INTO condiciones VALUES(null, 'Medios educativos');
INSERT INTO condiciones VALUES(null, 'Infraestructura física y tecnológica');

INSERT INTO items VALUES(null, 1, '1.1.1.1', 'Análisis de la denominación frente a los contenidos curriculares');
INSERT INTO items VALUES(null, 2, '2.1.1.2', 'Análisis de la empleabilidad de los egresados del programa');
INSERT INTO items VALUES(null, 2, '2.1.1.3', 'Análisis de la matriz de pertinencia del programa');
INSERT INTO items VALUES(null, 3, '3.4.1.3', 'Reporte de juicios evaluativos del programa');
INSERT INTO items VALUES(null, 3, '3.4.1.4', 'Actas de equipo ejecutor del programa');
INSERT INTO items VALUES(null, 4, '4.1.1.2', 'Planeación pedagógica del programa');
INSERT INTO items VALUES(null, 4, '4.1.1.3', 'Organización de actividades en LMS');
INSERT INTO items VALUES(null, 5, '5.1.1.1', 'Soporte de la competencia de investigación e innovación');
INSERT INTO items VALUES(null, 5, '5.2.1.2', 'Reporte de horas de instructores para investigación');
INSERT INTO items VALUES(null, 6, '6.1.2.2', 'Proyectos articulados con el sector externo');
INSERT INTO items VALUES(null, 6, '6.1.2.3', 'Soportes del vínculo con el sector productivo');
INSERT INTO items VALUES(null, 7, '7.1.1.1', 'Plantilla de instructores del programa');
INSERT INTO items VALUES(null, 7, '7.2.1.2', 'Informe de capacitaciones de los instructores');
INSERT INTO items VALUES(null, 8, '8.1.2.1', 'Plan de mantenimiento de los medios educativos');
INSERT INTO items VALUES(null, 8, '8.2.1.1', 'Informe de biblioteca');
INSERT INTO items VALUES(null, 9, '9.1.1.2', 'Plantilla de infraestructura del programa');
INSERT INTO items VALUES(null, 9, '9.1.1.3', 'Descripción de la infraestructura tecnológica');
