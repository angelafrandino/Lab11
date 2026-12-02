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
        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM stazione"""
        cursor.execute(query)

        result = []

        if conn is None:
            return result

        for row in cursor:
            result.append(Stazione(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_tratte():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM tratta"""
        cursor.execute(query)

        result = []

        if conn is None:
            return result

        for row in cursor:
            result.append(Tratta(**row))
        cursor.close()
        conn.close()
        return result






