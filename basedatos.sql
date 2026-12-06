CREATE DATABASE IF NOT EXISTS rc_consola;
use rc_consola;

CREATE TABLE cargos(
    id          int(25) auto_increment not null,
    nombre      varchar(150) not null,
    tipo        varchar(20) not null,
    CONSTRAINT pk_cargos PRIMARY KEY(id),
    CONSTRAINT uq_cargo UNIQUE(nombre),
    CONSTRAINT ck_cargo_tipo CHECK(tipo IN ('programa', 'centro'))
)ENGINE=InnoDb;

CREATE TABLE centros(
    id          int(25) auto_increment not null,
    nombre      varchar(200) not null,
    regional    varchar(100) not null,
    CONSTRAINT pk_centros PRIMARY KEY(id)
)ENGINE=InnoDb;

CREATE TABLE programas(
    id          int(25) auto_increment not null,
    nombre      varchar(200) not null,
    CONSTRAINT pk_programas PRIMARY KEY(id)
)ENGINE=InnoDb;

CREATE TABLE usuarios(
    id          int(25) auto_increment not null,
    nombre      varchar(100) not null,
    apellidos   varchar(255) not null,
    email       varchar(255) not null,
    password    varchar(255) not null,
    fecha       date not null,
    cargo_id    int(25) not null,
    centro_id   int(25) not null,
    CONSTRAINT pk_usuarios PRIMARY KEY(id),
    CONSTRAINT uq_email UNIQUE(email),
    CONSTRAINT fk_usuario_cargo FOREIGN KEY(cargo_id) REFERENCES cargos(id),
    CONSTRAINT fk_usuario_centro FOREIGN KEY(centro_id) REFERENCES centros(id)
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

CREATE TABLE usuarios_programas(
    id                  int(25) auto_increment not null,
    usuario_id          int(25) not null,
    programa_centro_id  int(25) not null,
    CONSTRAINT pk_usuarios_programas PRIMARY KEY(id),
    CONSTRAINT uq_usuario_programa UNIQUE(usuario_id, programa_centro_id),
    CONSTRAINT fk_usuario_programa_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id),
    CONSTRAINT fk_usuario_programa_programa_centro FOREIGN KEY(programa_centro_id) REFERENCES programas_centros(id)
)ENGINE=InnoDb;

CREATE TABLE registros_calificados(
    id                      int(25) auto_increment not null,
    programa_centro_id      int(25) not null,
    numero                  varchar(50) not null,
    documento               varchar(255) not null,
    fecha_inicio            datetime not null,
    fecha_fin               datetime not null,
    fecha_autoevaluacion1   datetime not null,
    fecha_autoevaluacion2   datetime not null,
    fecha_renovacion        datetime not null,
    usuario_id              int(25),
    CONSTRAINT pk_registros_calificados PRIMARY KEY(id),
    CONSTRAINT uq_numero UNIQUE(numero),
    CONSTRAINT fk_registro_programa_centro FOREIGN KEY(programa_centro_id) REFERENCES programas_centros(id),
    CONSTRAINT fk_registro_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
)ENGINE=InnoDb;

CREATE TABLE condiciones(
    id          int(25) auto_increment not null,
    nombre      varchar(200) not null,
    peso        int(25) not null,
    CONSTRAINT pk_condiciones PRIMARY KEY(id)
)ENGINE=InnoDb;

CREATE TABLE items(
    id              int(25) auto_increment not null,
    condicion_id    int(25) not null,
    codigo          varchar(20) not null,
    descripcion     MEDIUMTEXT not null,
    CONSTRAINT pk_items PRIMARY KEY(id),
    CONSTRAINT uq_codigo UNIQUE(codigo),
    CONSTRAINT fk_item_condicion FOREIGN KEY(condicion_id) REFERENCES condiciones(id)
)ENGINE=InnoDb;

CREATE TABLE items_cargos(
    id          int(25) auto_increment not null,
    item_id     int(25) not null,
    cargo_id    int(25) not null,
    orden       int(25) not null,
    CONSTRAINT pk_items_cargos PRIMARY KEY(id),
    CONSTRAINT uq_item_cargo UNIQUE(item_id, cargo_id),
    CONSTRAINT uq_item_orden UNIQUE(item_id, orden),
    CONSTRAINT ck_item_orden CHECK(orden BETWEEN 1 AND 4),
    CONSTRAINT fk_item_cargo_item FOREIGN KEY(item_id) REFERENCES items(id),
    CONSTRAINT fk_item_cargo_cargo FOREIGN KEY(cargo_id) REFERENCES cargos(id)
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
    fecha               datetime not null,
    usuario_id          int(25) not null,
    estado              varchar(20) not null,
    CONSTRAINT pk_evidencias PRIMARY KEY(id),
    CONSTRAINT uq_evidencia_item UNIQUE(autoevaluacion_id, item_id),
    CONSTRAINT ck_evidencia_estado CHECK(estado IN ('Incompleta', 'Completa')),
    CONSTRAINT fk_evidencia_autoevaluacion FOREIGN KEY(autoevaluacion_id) REFERENCES autoevaluaciones(id),
    CONSTRAINT fk_evidencia_item FOREIGN KEY(item_id) REFERENCES items(id),
    CONSTRAINT fk_evidencia_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
)ENGINE=InnoDb;

CREATE TABLE asignaciones(
    id              int(25) auto_increment not null,
    evidencia_id    int(25) not null,
    item_cargo_id   int(25) not null,
    usuario_id      int(25) not null,
    fecha           datetime not null,
    CONSTRAINT pk_asignaciones PRIMARY KEY(id),
    CONSTRAINT uq_asignacion UNIQUE(evidencia_id, usuario_id),
    CONSTRAINT fk_asignacion_evidencia FOREIGN KEY(evidencia_id) REFERENCES evidencias(id),
    CONSTRAINT fk_asignacion_item_cargo FOREIGN KEY(item_cargo_id) REFERENCES items_cargos(id),
    CONSTRAINT fk_asignacion_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
)ENGINE=InnoDb;

CREATE TABLE evaluaciones(
    id              int(25) auto_increment not null,
    asignacion_id   int(25) not null,
    nota            float(5,2) not null,
    observacion     MEDIUMTEXT,
    fecha           datetime not null,
    CONSTRAINT pk_evaluaciones PRIMARY KEY(id),
    CONSTRAINT uq_evaluacion UNIQUE(asignacion_id),
    CONSTRAINT ck_nota CHECK(nota BETWEEN 1 AND 5),
    CONSTRAINT fk_evaluacion_asignacion FOREIGN KEY(asignacion_id) REFERENCES asignaciones(id)
)ENGINE=InnoDb;

INSERT INTO cargos VALUES(null, 'Aprendiz', 'programa');
INSERT INTO cargos VALUES(null, 'Instructor', 'programa');
INSERT INTO cargos VALUES(null, 'Egresado', 'programa');
INSERT INTO cargos VALUES(null, 'Coordinador Académico', 'programa');
INSERT INTO cargos VALUES(null, 'Subdirector de Centro', 'centro');
INSERT INTO cargos VALUES(null, 'Dinamizador Planeación', 'centro');
INSERT INTO cargos VALUES(null, 'Instructor SENNOVA', 'centro');
INSERT INTO cargos VALUES(null, 'Aseguramiento de la Calidad', 'centro');
INSERT INTO cargos VALUES(null, 'Equipo Pedagógico de Centro (EPC)', 'centro');
INSERT INTO cargos VALUES(null, 'Profesional ENI', 'centro');
INSERT INTO cargos VALUES(null, 'Líder Contrato de Aprendizaje', 'centro');
INSERT INTO cargos VALUES(null, 'Profesional Bienestar al Aprendiz', 'centro');
INSERT INTO cargos VALUES(null, 'Coordinador de Formación', 'centro');
INSERT INTO cargos VALUES(null, 'Profesional Diseño Curricular', 'centro');
INSERT INTO cargos VALUES(null, 'Líder Etapa Productiva', 'centro');
INSERT INTO cargos VALUES(null, 'Dinamizador SENNOVA', 'centro');
INSERT INTO cargos VALUES(null, 'Profesional de Emprendimiento', 'centro');
INSERT INTO cargos VALUES(null, 'Coordinador de Administración Educativa', 'centro');
INSERT INTO cargos VALUES(null, 'Dinamizador SIGA', 'centro');
INSERT INTO cargos VALUES(null, 'Líder Egresados', 'centro');
INSERT INTO cargos VALUES(null, 'Servicios Tecnológicos', 'centro');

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

INSERT INTO registros_calificados VALUES(null, 1, 'Res. 005371', 'Res. 005371.pdf', '2021-05-10', '2028-05-10', '2023-11-10', '2026-05-10', '2027-05-09', null);
INSERT INTO registros_calificados VALUES(null, 2, 'Res. 012845', 'Res. 012845.pdf', '2022-03-15', '2029-03-15', '2024-09-15', '2027-03-15', '2028-03-14', null);
INSERT INTO registros_calificados VALUES(null, 4, 'Res. 004410', 'Res. 004410.pdf', '2019-08-20', '2026-08-20', '2022-02-20', '2024-08-20', '2025-08-19', null);
INSERT INTO registros_calificados VALUES(null, 4, 'Res. 016620', 'Res. 016620.pdf', '2026-06-12', '2033-06-12', '2028-12-12', '2031-06-12', '2032-06-11', null);
INSERT INTO registros_calificados VALUES(null, 6, 'Res. 000874', 'Res. 000874.pdf', '2020-01-20', '2027-01-20', '2022-07-20', '2025-01-20', '2026-01-19', null);
INSERT INTO registros_calificados VALUES(null, 7, 'Res. 002233', 'Res. 002233.pdf', '2019-02-01', '2026-02-01', '2021-08-01', '2024-02-01', '2025-01-31', null);

INSERT INTO condiciones VALUES(null, 'Denominación', 5);
INSERT INTO condiciones VALUES(null, 'Justificación', 10);
INSERT INTO condiciones VALUES(null, 'Aspectos curriculares', 15);
INSERT INTO condiciones VALUES(null, 'Organización de actividades académicas y proceso formativo', 15);
INSERT INTO condiciones VALUES(null, 'Investigación, innovación y/o creación artística y cultural', 10);
INSERT INTO condiciones VALUES(null, 'Relación con el sector externo', 10);
INSERT INTO condiciones VALUES(null, 'Instructores', 15);
INSERT INTO condiciones VALUES(null, 'Medios educativos', 10);
INSERT INTO condiciones VALUES(null, 'Infraestructura física y tecnológica', 10);

INSERT INTO items VALUES(null, 1, '1.1.1.1', 'Documento de Análisis de la vigencia de la correlación y correspondencia de la denominación con los contenidos curriculares teniendo en cuenta los siguientes elementos: Diseño curricular, Acta de validación técnica y metodológica, NSCL/ Normas de competencia laboral que se encuentran en el diseño curricular del programa de formación, Soporte del Análisis de variables relacionadas a las Tendencias Sectoriales.');
INSERT INTO items VALUES(null, 2, '2.1.1.1', 'Documento de Análisis que contenga los siguientes elementos: a) Periodicidad de la oferta (Oferta regular y oferta especial empresarial): Detalle de la oferta del programa, indicando si se aperturó o canceló por falta de demanda. b) Número de personas inscritas y matriculadas c) Número de matriculados vs número de certificados d) Permanencia - Retención');
INSERT INTO items VALUES(null, 2, '2.1.1.2', 'Documento de Análisis que contega la Empleabilidad de los egresados del programa.');
INSERT INTO items VALUES(null, 2, '2.1.1.3', 'Documento que contenga el análisis de la Matriz de pertinencia asociada al programa de formación.');
INSERT INTO items VALUES(null, 3, '3.1.1.1', 'Evidencia que soporte la participación de aprendices e instructores en eventos internacionales, Nacionales (Locales y regionales) relacionados con el programa de formación, tales como: WorldSkills, proyectos para el fortalecimiento tecnológico de los programas de formación del SENA, Simposios, congresos, ponencias, proyectos de investigación, transferencias, entre otros. Esta evidencia se puede fortalecer con: * Acuerdos internacionales aplicables al programa de formación. * Convenios con instituciones (IES y otras) * Actividades que favorecen la internacionalización de instructores y aprendices (movilidad, transferencias de conocimiento, investigación con grupos internacionales, intercambio, bilingüismo, etc.) * Giras técnicas.');
INSERT INTO items VALUES(null, 3, '3.1.1.3', 'Soportes del vínculo con el sector productivo teniendo en cuenta la etapa Lectiva y productiva del programa de formación. Esta evidencia se puede fortalecer con: Soportes de la vinculación de aprendices para el desarrollo de la etapa productiva (Relación de Contratos de Aprendizaje), entre otras modalidades.');
INSERT INTO items VALUES(null, 3, '3.2.2.1', 'Soportes de capacitaciones o formación en pedagogía que hayan recibido los instructores del programa. Esta evidencia se puede fortalecer con: Acompañamientos de equipo pedagógico, Acompañamientos técnicos pedagógicos.');
INSERT INTO items VALUES(null, 3, '3.2.2.2', 'Soporte de Productos de innovación pedagógica y didáctica del equipo ejecutor del programa (Productos de investigación pedagógica, productos técnicos pedagógicos, entre otros)');
INSERT INTO items VALUES(null, 3, '3.2.2.3', 'Acto administrativo de conformación del equipo pedagógico del centro de formación y las respectivas actas de reunión periódicas.');
INSERT INTO items VALUES(null, 3, '3.3.1.1', 'Evidencia actualizada de conceptualización teórica y epistemológica del programa.');
INSERT INTO items VALUES(null, 3, '3.4.1.1', 'Seguimiento y evaluación etapa productiva (GFPI-F-023) de aprendices del programa.');
INSERT INTO items VALUES(null, 3, '3.4.1.2', 'Lista de verificación aplicación de la ejecución de la Formación (GFPI-F- 025) y/o documentos complementarios utilizados para la verificación de las formaciones presenciales y virtuales.');
INSERT INTO items VALUES(null, 3, '3.4.1.3', 'Reporte Juicios Evaluativos (Sofia Plus) del programa de formación.');
INSERT INTO items VALUES(null, 3, '3.4.1.4', 'Actas generadas de equipo Ejecutor del programa.');
INSERT INTO items VALUES(null, 3, '3.4.1.5', 'Acta de cierre de la formación (revisión y pertinencia, deserción, diseño de programa) de acuerdo al procedimiento de la ejecución de la Formación.');
INSERT INTO items VALUES(null, 3, '3.4.1.6', 'Actas de Comité de evaluación y seguimiento de aprendices del programa de formación.');
INSERT INTO items VALUES(null, 3, '3.4.1.7', 'Planes de mejoramiento de aprendices del programa.');
INSERT INTO items VALUES(null, 4, '4.1.1.1', 'Documento que de cuenta de la correlación de las horas del programa de formación (según diseño curricular y el Registro Calificado del programa) frente a las horas ficha del programa cargadas a la ejecución, teniendo como fuente el Panel de monitoreo y vigilancia.');
INSERT INTO items VALUES(null, 4, '4.1.1.2', 'Planeación Pedagógica del Programa');
INSERT INTO items VALUES(null, 4, '4.1.1.3', 'Evidencia de la Organización de actividades en LMS, en concordancia con la planeación pedagógica y modalidad del programa.');
INSERT INTO items VALUES(null, 5, '5.1.1.1', 'Soporte que el programa imparte la competencia relacionada con Investigación e innovación.');
INSERT INTO items VALUES(null, 5, '5.1.1.2', 'Soporte de capacitación y/o trasferencia de conocimiento en investigación a instructores del programa de formación');
INSERT INTO items VALUES(null, 5, '5.2.1.1', 'Evidencia que contenga: 1). Soporte del grupo de investigación y las líneas de investigacion asociadas al programa Formación 2). Registro de Semilleros de investigación Asociados al programa de Formación');
INSERT INTO items VALUES(null, 5, '5.2.1.2', 'Reporte de la asignación de horas a instructores para investigación en el programa de Formación.');
INSERT INTO items VALUES(null, 5, '5.3.1.1', 'Evidencia que contenga: 1). Reporte de los proyectos de investigación del Centro de Formación asociados al programa. 2). Productos de investigación asociados al Programa (Libros, Capítulos, artículos, patentes, revistas, publicaciones, entre otros)');
INSERT INTO items VALUES(null, 6, '6.1.1.1', 'Adjunte las evidencias que apliquen al programa de formación: * Acuerdos y /o Alianzas para el desarrollo del programa de formación * Convenios Docencia Servicio (si aplica) * Actas de intención y proyectos, para el fortalecimiento tecnológico y de los programas de formación del SENA * Convenios derivados para la cadena de formación con las IES. *Entre otros documentos que pueda demostrar la articulación del programa de formación con el sector externo.');
INSERT INTO items VALUES(null, 6, '6.1.2.1', 'Adjunte las evidencias que apliquen al programa de formación: *Reporte de proyectos presentados por aprendices y/o egresados del programa de formacion a Fondo emprender u Otras fuentes de financiación. * Reporte o acciones del área de emprendimiento asociados al programa. * Soportes de Producción de centros. (si Aplica) * Servicios tecnológicos prestados desde el programa de formación. (Si aplica) *Entre otros documentos que pueda demostrar la interacción con el sector externo que logre evidenciar la vinculación de la comunidad y sector productivo, social, cultural, público y privado.');
INSERT INTO items VALUES(null, 6, '6.1.2.2', 'Proyectos desarrollados articulados con el Sector externo (Investigación, Productivos, otros)');
INSERT INTO items VALUES(null, 6, '6.1.2.3', 'Soportes del vínculo con el sector productivo en las diferentes etapas (Lectiva- productiva) y modalidades de etapa productiva, del programa de formación.');
INSERT INTO items VALUES(null, 7, '7.1.1.1', 'Plantilla de Instructores - Incluyendo las horas de dedicación al programa, con el perfil del instructor asociado, a la competencia del programa');
INSERT INTO items VALUES(null, 7, '7.1.1.2', 'Anexo 2 Plan de contratación del periodo de Autoevaluación (inicial de cada vigencia) Actas de comité de selección de banco de instructores');
INSERT INTO items VALUES(null, 7, '7.1.1.3', 'Reporte de contratos del sistema de información de contratistas.');
INSERT INTO items VALUES(null, 7, '7.2.1.1', 'Evidencias de Talento Humano que contenga: 1) Reportes SEMMI (vinculación / actual) según periodo a evaluar. 2) Participación de instructores del programa en el Plan de Estímulos 3) Informe estadístico de la Participación de instructores en el plan de bienestar');
INSERT INTO items VALUES(null, 7, '7.2.1.2', 'Informe de capacitaciones o formación en pedagogía técnica y trasversal que hayan recibido los instructores del programa (ENI)');
INSERT INTO items VALUES(null, 7, '7.3.1.2', 'Evidencia que contenga: 1) Consolidado resultados evaluación del desempeño de instructores del programa. 2) Informes de Supervisión de Contratos. 3) Seguimiento Ejecución de la Formación del programa por medio del GFPI-F-025 y/o documentos complementarios utilizados para la verificación de las formaciones presenciales y virtuales. 4) Reporte de horas asignadas a los instructores del programa de formación registrados en SOFIA Plus en el P02-Gestión de Tiempos labores formativas, académicas, docentes, científicas, culturales y de extensión, Diagrama del instructor.');
INSERT INTO items VALUES(null, 8, '8.1.1.1', 'Plantilla validación medios Educativos del programa si aplica: Verificación a través la plantilla de los medios educativos en el caso que existan convenios, escenarios de prácticas o ambientes externos.');
INSERT INTO items VALUES(null, 8, '8.1.2.1', 'Plan de mantenimiento, actualización y reposición de los medios educativos.');
INSERT INTO items VALUES(null, 8, '8.2.1.1', 'Informe de biblioteca que contenga capacitación y estadísticas de los aprendices e instructores frente al uso de recursos bibliograficos (físicos y digitales) del programa de formación.');
INSERT INTO items VALUES(null, 9, '9.1.1.1', 'Evidencia que contenga: 1. Fichas técnicas de los ambientes de formación 2. Descripción general de la infraestructura que contribuye al desarrollo de la formación Y convenios o contratos vigentes de infraestructura. (si aplica)');
INSERT INTO items VALUES(null, 9, '9.1.1.2', 'Plantilla de infraestructura del programa de formación. Nota: (si aplica) En el caso de programas de formación del área de la salud, relacione Actas y/o Informes con análisis de las acciones que realizan conjuntamente el programa con los escenarios de práctica, en sus procesos de certificación, acreditación, reconocimiento como hospital universitario y acciones de mejora. Relacione: Actas y/o Informes que evidencie, en el caso de programas de formación del área de la salud.');
INSERT INTO items VALUES(null, 9, '9.1.1.3', 'Descripción de la infraestructura tecnológica por parte del operador de servicios tecnológicos.');

INSERT INTO items_cargos VALUES(null, 1, 14, 1);
INSERT INTO items_cargos VALUES(null, 1, 2, 2);
INSERT INTO items_cargos VALUES(null, 1, 4, 3);
INSERT INTO items_cargos VALUES(null, 1, 13, 4);
INSERT INTO items_cargos VALUES(null, 2, 5, 1);
INSERT INTO items_cargos VALUES(null, 2, 2, 2);
INSERT INTO items_cargos VALUES(null, 2, 14, 3);
INSERT INTO items_cargos VALUES(null, 2, 18, 4);
INSERT INTO items_cargos VALUES(null, 3, 3, 1);
INSERT INTO items_cargos VALUES(null, 3, 8, 2);
INSERT INTO items_cargos VALUES(null, 3, 20, 3);
INSERT INTO items_cargos VALUES(null, 3, 18, 4);
INSERT INTO items_cargos VALUES(null, 4, 2, 1);
INSERT INTO items_cargos VALUES(null, 4, 9, 2);
INSERT INTO items_cargos VALUES(null, 4, 5, 3);
INSERT INTO items_cargos VALUES(null, 4, 1, 4);
INSERT INTO items_cargos VALUES(null, 5, 1, 1);
INSERT INTO items_cargos VALUES(null, 5, 2, 2);
INSERT INTO items_cargos VALUES(null, 5, 12, 3);
INSERT INTO items_cargos VALUES(null, 5, 13, 4);
INSERT INTO items_cargos VALUES(null, 6, 3, 1);
INSERT INTO items_cargos VALUES(null, 6, 15, 2);
INSERT INTO items_cargos VALUES(null, 6, 8, 3);
INSERT INTO items_cargos VALUES(null, 6, 13, 4);
INSERT INTO items_cargos VALUES(null, 7, 2, 1);
INSERT INTO items_cargos VALUES(null, 7, 9, 2);
INSERT INTO items_cargos VALUES(null, 7, 4, 3);
INSERT INTO items_cargos VALUES(null, 7, 10, 4);
INSERT INTO items_cargos VALUES(null, 8, 2, 1);
INSERT INTO items_cargos VALUES(null, 8, 4, 2);
INSERT INTO items_cargos VALUES(null, 8, 7, 3);
INSERT INTO items_cargos VALUES(null, 8, 9, 4);
INSERT INTO items_cargos VALUES(null, 9, 13, 1);
INSERT INTO items_cargos VALUES(null, 9, 9, 2);
INSERT INTO items_cargos VALUES(null, 9, 14, 3);
INSERT INTO items_cargos VALUES(null, 9, 10, 4);
INSERT INTO items_cargos VALUES(null, 10, 2, 1);
INSERT INTO items_cargos VALUES(null, 10, 7, 2);
INSERT INTO items_cargos VALUES(null, 10, 4, 3);
INSERT INTO items_cargos VALUES(null, 10, 8, 4);
INSERT INTO items_cargos VALUES(null, 11, 3, 1);
INSERT INTO items_cargos VALUES(null, 11, 18, 2);
INSERT INTO items_cargos VALUES(null, 11, 19, 3);
INSERT INTO items_cargos VALUES(null, 11, 15, 4);
INSERT INTO items_cargos VALUES(null, 12, 2, 1);
INSERT INTO items_cargos VALUES(null, 12, 4, 2);
INSERT INTO items_cargos VALUES(null, 12, 18, 3);
INSERT INTO items_cargos VALUES(null, 12, 19, 4);
INSERT INTO items_cargos VALUES(null, 13, 1, 1);
INSERT INTO items_cargos VALUES(null, 13, 18, 2);
INSERT INTO items_cargos VALUES(null, 13, 4, 3);
INSERT INTO items_cargos VALUES(null, 13, 15, 4);
INSERT INTO items_cargos VALUES(null, 14, 4, 1);
INSERT INTO items_cargos VALUES(null, 14, 2, 2);
INSERT INTO items_cargos VALUES(null, 14, 14, 3);
INSERT INTO items_cargos VALUES(null, 14, 19, 4);
INSERT INTO items_cargos VALUES(null, 15, 2, 1);
INSERT INTO items_cargos VALUES(null, 15, 5, 2);
INSERT INTO items_cargos VALUES(null, 15, 9, 3);
INSERT INTO items_cargos VALUES(null, 15, 8, 4);
INSERT INTO items_cargos VALUES(null, 16, 2, 1);
INSERT INTO items_cargos VALUES(null, 16, 13, 2);
INSERT INTO items_cargos VALUES(null, 16, 18, 3);
INSERT INTO items_cargos VALUES(null, 16, 19, 4);
INSERT INTO items_cargos VALUES(null, 17, 12, 1);
INSERT INTO items_cargos VALUES(null, 17, 2, 2);
INSERT INTO items_cargos VALUES(null, 17, 13, 3);
INSERT INTO items_cargos VALUES(null, 17, 1, 4);
INSERT INTO items_cargos VALUES(null, 18, 2, 1);
INSERT INTO items_cargos VALUES(null, 18, 5, 2);
INSERT INTO items_cargos VALUES(null, 18, 9, 3);
INSERT INTO items_cargos VALUES(null, 18, 8, 4);
INSERT INTO items_cargos VALUES(null, 19, 2, 1);
INSERT INTO items_cargos VALUES(null, 19, 4, 2);
INSERT INTO items_cargos VALUES(null, 19, 5, 3);
INSERT INTO items_cargos VALUES(null, 19, 9, 4);
INSERT INTO items_cargos VALUES(null, 20, 4, 1);
INSERT INTO items_cargos VALUES(null, 20, 9, 2);
INSERT INTO items_cargos VALUES(null, 20, 2, 3);
INSERT INTO items_cargos VALUES(null, 20, 8, 4);
INSERT INTO items_cargos VALUES(null, 21, 9, 1);
INSERT INTO items_cargos VALUES(null, 21, 7, 2);
INSERT INTO items_cargos VALUES(null, 21, 3, 3);
INSERT INTO items_cargos VALUES(null, 21, 14, 4);
INSERT INTO items_cargos VALUES(null, 22, 16, 1);
INSERT INTO items_cargos VALUES(null, 22, 7, 2);
INSERT INTO items_cargos VALUES(null, 22, 5, 3);
INSERT INTO items_cargos VALUES(null, 22, 10, 4);
INSERT INTO items_cargos VALUES(null, 23, 8, 1);
INSERT INTO items_cargos VALUES(null, 23, 16, 2);
INSERT INTO items_cargos VALUES(null, 23, 4, 3);
INSERT INTO items_cargos VALUES(null, 23, 7, 4);
INSERT INTO items_cargos VALUES(null, 24, 3, 1);
INSERT INTO items_cargos VALUES(null, 24, 2, 2);
INSERT INTO items_cargos VALUES(null, 24, 4, 3);
INSERT INTO items_cargos VALUES(null, 24, 16, 4);
INSERT INTO items_cargos VALUES(null, 25, 16, 1);
INSERT INTO items_cargos VALUES(null, 25, 7, 2);
INSERT INTO items_cargos VALUES(null, 25, 1, 3);
INSERT INTO items_cargos VALUES(null, 25, 8, 4);
INSERT INTO items_cargos VALUES(null, 26, 3, 1);
INSERT INTO items_cargos VALUES(null, 26, 2, 2);
INSERT INTO items_cargos VALUES(null, 26, 8, 3);
INSERT INTO items_cargos VALUES(null, 26, 13, 4);
INSERT INTO items_cargos VALUES(null, 27, 3, 1);
INSERT INTO items_cargos VALUES(null, 27, 18, 2);
INSERT INTO items_cargos VALUES(null, 27, 17, 3);
INSERT INTO items_cargos VALUES(null, 27, 15, 4);
INSERT INTO items_cargos VALUES(null, 28, 13, 1);
INSERT INTO items_cargos VALUES(null, 28, 16, 2);
INSERT INTO items_cargos VALUES(null, 28, 2, 3);
INSERT INTO items_cargos VALUES(null, 28, 8, 4);
INSERT INTO items_cargos VALUES(null, 29, 1, 1);
INSERT INTO items_cargos VALUES(null, 29, 3, 2);
INSERT INTO items_cargos VALUES(null, 29, 8, 3);
INSERT INTO items_cargos VALUES(null, 29, 11, 4);
INSERT INTO items_cargos VALUES(null, 30, 1, 1);
INSERT INTO items_cargos VALUES(null, 30, 3, 2);
INSERT INTO items_cargos VALUES(null, 30, 4, 3);
INSERT INTO items_cargos VALUES(null, 30, 14, 4);
INSERT INTO items_cargos VALUES(null, 31, 5, 1);
INSERT INTO items_cargos VALUES(null, 31, 6, 2);
INSERT INTO items_cargos VALUES(null, 31, 18, 3);
INSERT INTO items_cargos VALUES(null, 31, 8, 4);
INSERT INTO items_cargos VALUES(null, 32, 5, 1);
INSERT INTO items_cargos VALUES(null, 32, 4, 2);
INSERT INTO items_cargos VALUES(null, 32, 18, 3);
INSERT INTO items_cargos VALUES(null, 32, 6, 4);
INSERT INTO items_cargos VALUES(null, 33, 10, 1);
INSERT INTO items_cargos VALUES(null, 33, 2, 2);
INSERT INTO items_cargos VALUES(null, 33, 18, 3);
INSERT INTO items_cargos VALUES(null, 33, 8, 4);
INSERT INTO items_cargos VALUES(null, 34, 9, 1);
INSERT INTO items_cargos VALUES(null, 34, 2, 2);
INSERT INTO items_cargos VALUES(null, 34, 13, 3);
INSERT INTO items_cargos VALUES(null, 34, 10, 4);
INSERT INTO items_cargos VALUES(null, 35, 5, 1);
INSERT INTO items_cargos VALUES(null, 35, 4, 2);
INSERT INTO items_cargos VALUES(null, 35, 18, 3);
INSERT INTO items_cargos VALUES(null, 35, 9, 4);
INSERT INTO items_cargos VALUES(null, 36, 12, 1);
INSERT INTO items_cargos VALUES(null, 36, 2, 2);
INSERT INTO items_cargos VALUES(null, 36, 5, 3);
INSERT INTO items_cargos VALUES(null, 36, 1, 4);
INSERT INTO items_cargos VALUES(null, 37, 3, 1);
INSERT INTO items_cargos VALUES(null, 37, 2, 2);
INSERT INTO items_cargos VALUES(null, 37, 21, 3);
INSERT INTO items_cargos VALUES(null, 37, 6, 4);
INSERT INTO items_cargos VALUES(null, 38, 7, 1);
INSERT INTO items_cargos VALUES(null, 38, 2, 2);
INSERT INTO items_cargos VALUES(null, 38, 1, 3);
INSERT INTO items_cargos VALUES(null, 38, 8, 4);
INSERT INTO items_cargos VALUES(null, 39, 5, 1);
INSERT INTO items_cargos VALUES(null, 39, 2, 2);
INSERT INTO items_cargos VALUES(null, 39, 3, 3);
INSERT INTO items_cargos VALUES(null, 39, 1, 4);
INSERT INTO items_cargos VALUES(null, 40, 4, 1);
INSERT INTO items_cargos VALUES(null, 40, 2, 2);
INSERT INTO items_cargos VALUES(null, 40, 5, 3);
INSERT INTO items_cargos VALUES(null, 40, 3, 4);
INSERT INTO items_cargos VALUES(null, 41, 4, 1);
INSERT INTO items_cargos VALUES(null, 41, 2, 2);
INSERT INTO items_cargos VALUES(null, 41, 21, 3);
INSERT INTO items_cargos VALUES(null, 41, 6, 4);

INSERT INTO usuarios VALUES(null, 'Prueba', 'Aprendiz', 'aprendiz@soy.sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 1, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Instructor', 'instructor@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 2, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Egresado', 'egresado@soy.sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 3, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Coordinador Academico', 'coordinador.academico@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 4, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Subdirector', 'subdirector@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 5, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Dinamizador Planeacion', 'planeacion@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 6, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Instructor SENNOVA', 'instructor.sennova@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 7, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Equipo Pedagogico', 'epc@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 9, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Profesional ENI', 'eni@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 10, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Lider Contrato Aprendizaje', 'contrato.aprendizaje@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 11, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Profesional Bienestar', 'bienestar@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 12, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Coordinador Formacion', 'coordinador.formacion@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 13, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Profesional Diseno Curricular', 'diseno.curricular@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 14, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Lider Etapa Productiva', 'etapa.productiva@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 15, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Dinamizador SENNOVA', 'dinamizador.sennova@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 16, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Profesional Emprendimiento', 'emprendimiento@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 17, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Coordinador Administracion', 'administracion.educativa@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 18, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Dinamizador SIGA', 'siga@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 19, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Lider Egresados', 'lider.egresados@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 20, 1);
INSERT INTO usuarios VALUES(null, 'Prueba', 'Servicios Tecnologicos', 'servicios.tecnologicos@sena.edu.co', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', CURDATE(), 21, 1);

INSERT INTO usuarios_programas VALUES(null, 1, 1);
INSERT INTO usuarios_programas VALUES(null, 2, 1);
INSERT INTO usuarios_programas VALUES(null, 3, 1);
INSERT INTO usuarios_programas VALUES(null, 4, 1);
