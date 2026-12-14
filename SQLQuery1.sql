
-- 1. Table ADHERENT
CREATE TABLE ADHERENT (
    id_adh INT PRIMARY KEY,
    nom NVARCHAR(50) NOT NULL,
    prenom NVARCHAR(50) NOT NULL,
    ville NVARCHAR(50)
);
GO

-- 2. Table LIVRE
CREATE TABLE LIVRE (
    id_livre INT PRIMARY KEY,
    titre NVARCHAR(100) NOT NULL,
    categorie NVARCHAR(50),
    annee INT
);
GO

-- 3. Table EMPRUNT
CREATE TABLE EMPRUNT (
    id_adh INT,
    id_livre INT,
    date_emprunt DATE,
    date_retour DATE NULL,

    CONSTRAINT PK_EMPRUNT
    PRIMARY KEY (id_adh, id_livre, date_emprunt),

    CONSTRAINT FK_EMPRUNT_ADHERENT
    FOREIGN KEY (id_adh)
    REFERENCES ADHERENT(id_adh),

    CONSTRAINT FK_EMPRUNT_LIVRE
    FOREIGN KEY (id_livre)
    REFERENCES LIVRE(id_livre)
);
GO

USE Bibliotheque;
GO


SELECT id_livre, titre
FROM LIVRE L
WHERE NOT EXISTS (
    SELECT 1
    FROM EMPRUNT E
    WHERE E.id_livre = L.id_livre
);






SELECT
    A.id_adh,
    A.nom,
    A.prenom,
    COUNT(E.id_livre) AS nombre_total_emprunts

FROM ADHERENT A

LEFT JOIN EMPRUNT E
ON A.id_adh = E.id_adh

GROUP BY
    A.id_adh,
    A.nom,
    A.prenom

ORDER BY A.id_adh;





SELECT
    A.id_adh,
    A.nom,
    A.prenom,
    COUNT(E.id_livre) AS nombre_emprunts

FROM ADHERENT A

INNER JOIN EMPRUNT E
ON A.id_adh = E.id_adh

GROUP BY
    A.id_adh,
    A.nom,
    A.prenom

HAVING COUNT(E.id_livre) >= 3;






SELECT
    L.id_livre,
    L.titre,
    A.nom,
    A.prenom,
    E.date_emprunt

FROM EMPRUNT E

INNER JOIN LIVRE L
ON E.id_livre = L.id_livre

INNER JOIN ADHERENT A
ON E.id_adh = A.id_adh

WHERE E.date_retour IS NULL

ORDER BY E.date_emprunt;






SELECT
    L.categorie,
    COUNT(*) AS nombre_emprunts
FROM EMPRUNT E
INNER JOIN LIVRE L
    ON E.id_livre = L.id_livre
GROUP BY L.categorie
HAVING COUNT(*) = (
    SELECT MAX(nombre_emprunts)
    FROM (
        SELECT COUNT(*) AS nombre_emprunts
        FROM EMPRUNT E2
        INNER JOIN LIVRE L2
            ON E2.id_livre = L2.id_livre
        GROUP BY L2.categorie
    ) AS T
);





SELECT
    A.id_adh,
    A.nom,
    A.prenom,
    COUNT(DISTINCT L.categorie) AS nombre_categories

FROM ADHERENT A

INNER JOIN EMPRUNT E
ON A.id_adh = E.id_adh

INNER JOIN LIVRE L
ON E.id_livre = L.id_livre

GROUP BY
    A.id_adh,
    A.nom,
    A.prenom

HAVING COUNT(DISTINCT L.categorie) >= 3;





SELECT TOP 1 WITH TIES
    A.id_adh,
    A.nom,
    A.prenom,
    COUNT(E.id_livre) AS nombre_emprunts

FROM ADHERENT A

INNER JOIN EMPRUNT E
ON A.id_adh = E.id_adh

GROUP BY
    A.id_adh,
    A.nom,
    A.prenom

ORDER BY COUNT(E.id_livre) DESC;



INSERT INTO ADHERENT (id_adh, nom, prenom, ville)
VALUES (10, N'Mellouah', N'Messaouda', N'Ouargla');


SELECT *
FROM ADHERENT
WHERE nom =  N'Mellouah'
AND prenom = N'Messaouda';


INSERT INTO EMPRUNT
    (id_adh, id_livre, date_emprunt, date_retour)
VALUES
    (10, 1, '2026-11-30', NULL);