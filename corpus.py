import json
import sqlite3

questions = []
with open("data/musique_dev.jsonl", encoding="utf-8") as fichier:
    for ligne in fichier:
        questions.append(json.loads(ligne))

print(len(questions), "questions")

q = questions[0]
print(q["question"])
print(q["answer"])
print(len(q["paragraphs"]), "passages")
print(q["paragraphs"][0])

for passage in q["paragraphs"]:
    if passage["is_supporting"]:
        print(passage["title"])

numeros = {}
liens=[]
compteur=0
for q in questions:
    for passage in q["paragraphs"]:
        cle = (passage["title"], passage["paragraph_text"])
        if cle not in numeros:
            numeros[cle] = compteur
            compteur+=1
        if passage["is_supporting"]:
            liens.append((q["id"], numeros[cle]))
print(len(numeros), "passages")
print(len(liens), "liens")

base = sqlite3.connect("data/corpus.db")

base.executescript("""
DROP TABLE IF EXISTS liens;
DROP TABLE IF EXISTS questions;
DROP TABLE IF EXISTS passages;

CREATE TABLE passages (
    id    INTEGER PRIMARY KEY,
    titre TEXT NOT NULL,
    texte TEXT NOT NULL
);

CREATE TABLE liens (
    question_id TEXT NOT NULL REFERENCES questions(id),
    passage_id INTEGER NOT NULL REFERENCES passages(id),
    PRIMARY KEY (question_id, passage_id)
);

CREATE TABLE questions (
    id TEXT PRIMARY KEY,
    question TEXT NOT NULL,
    reponse TEXT NOT NULL,
    nb_documents INTEGER
);
""")

base.executemany(
    "INSERT INTO passages (id, titre, texte) VALUES (?, ?, ?)",
    [(numero, titre, texte) for (titre, texte), numero in numeros.items()],
)

base.executemany(
    "INSERT INTO questions (id, question, reponse, nb_documents) VALUES (?, ?, ?, ?)",
    [(q["id"], q["question"], q["answer"], len(q["question_decomposition"])) for q in questions],
)

base.executemany(
    "INSERT INTO liens (question_id, passage_id) VALUES (?, ?)",
    liens,
)


base.commit()
print(base.execute("SELECT COUNT(*) FROM liens").fetchone())
print(base.execute(
    "SELECT nb_documents, COUNT(*) FROM questions GROUP BY nb_documents"
).fetchall())
base.close()