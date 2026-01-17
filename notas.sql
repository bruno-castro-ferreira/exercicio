create database notas;
use notas;
CREATE TABLE aluno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    nota1 FLOAT NOT NULL,
    nota2 FLOAT NOT NULL,
    nota3 FLOAT NOT NULL,
    nota4 FLOAT NOT NULL,
    media FLOAT NOT NULL,
    status VARCHAR(20) NOT NULL
);

select * from aluno;