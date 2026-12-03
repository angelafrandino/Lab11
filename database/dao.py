from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM stazione"""
        cursor.execute(query)

        for row in cursor:
            result.append(Stazione(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte_fino_anno(anno: int):
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM tratta WHERE anno <= %s"""
        cursor.execute(query, (anno,))

        for row in cursor:
            result.append(Tratta(**row))
        cursor.close()
        conn.close()
        return result