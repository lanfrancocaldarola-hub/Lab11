from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    @staticmethod
    def get_all_stazioni():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            return result
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM stazione"
        cursor.execute(query)
        for row in cursor:
            result.append(Stazione(
                row["id"],
                row["nome"],
                row["localita"],
                row["altitudine"],
                row["binari"],
                row["attiva"]
            ))
        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte_fino_anno(year: int):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            return result
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM tratta WHERE anno <= %s"
        cursor.execute(query, (year,))
        for row in cursor:
            result.append(Tratta(
                row["id"],
                row["id_stazione1"],
                row["id_stazione2"],
                row["distanza"],
                row["tipo"],
                row["durata"],
                row["anno"]
            ))
        cursor.close()
        cnx.close()
        return result