from database import get_db_connection

class DogModel:
    @staticmethod
    def calculate_urgency(injured, aggressive):
        if injured == 'Sim' or aggressive == 'Sim':
            return "Alta"
        return "Média"

    @staticmethod
    def add_dog(description, location, photo_filename, size, aggressive, injured, collar, urgency=None):
        if not urgency or urgency == "Auto":
            urgency = DogModel.calculate_urgency(injured, aggressive)

        conn = get_db_connection()
        conn.execute(
            '''INSERT INTO dogs (description, location, photo, urgency, size, aggressive, injured, collar) 
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
            (description, location, photo_filename, urgency, size, aggressive, injured, collar)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def get_all():
        conn = get_db_connection()
        dogs = conn.execute('SELECT * FROM dogs ORDER BY id DESC').fetchall()
        conn.close()
        return dogs

    @staticmethod
    def get_by_location(region_query):
        if not region_query:
            return []
        conn = get_db_connection()
        dogs = conn.execute(
            'SELECT * FROM dogs WHERE location LIKE ? ORDER BY id DESC', 
            (f'%{region_query}%',)
        ).fetchall()
        conn.close()
        return dogs