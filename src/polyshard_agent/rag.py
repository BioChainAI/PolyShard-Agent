"""Per-agent SQLite text retrieval, with optional FTS5; no remote LLM required."""
import sqlite3
class LocalRAG:
    def __init__(self,path=':memory:'):
        self.db=sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS documents(id TEXT PRIMARY KEY, body TEXT NOT NULL, source TEXT NOT NULL)')
        try:
            self.db.execute('CREATE VIRTUAL TABLE IF NOT EXISTS document_search USING fts5(id UNINDEXED, body)')
            self.fts=True
        except sqlite3.OperationalError:
            self.fts=False
        self.db.commit()
    def add(self, doc_id, body, source='local'):
        self.db.execute('INSERT OR REPLACE INTO documents VALUES(?,?,?)',(doc_id,body,source))
        if self.fts:
            self.db.execute('DELETE FROM document_search WHERE id=?',(doc_id,))
            self.db.execute('INSERT INTO document_search(id,body) VALUES(?,?)',(doc_id,body))
        self.db.commit()
    def retrieve(self, query, limit=5):
        if self.fts:
            try:
                rows=self.db.execute('SELECT d.id,d.body,d.source FROM document_search f JOIN documents d ON f.id=d.id WHERE document_search MATCH ? LIMIT ?',(query,limit)).fetchall()
                return [{'doc_id':a,'body':b,'source':c} for a,b,c in rows]
            except sqlite3.OperationalError:
                pass
        rows=self.db.execute('SELECT id,body,source FROM documents WHERE body LIKE ? LIMIT ?',('%'+query+'%',limit)).fetchall()
        return [{'doc_id':a,'body':b,'source':c} for a,b,c in rows]
