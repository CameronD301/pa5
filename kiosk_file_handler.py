from kiosk import Kiosk


class KioskFileHandler:
    def __init__(self,kiosks):
         self._kiosks = kiosks

def get_all_kiosks(self):
        with open("kiosk.txt","r") as in_file:
            for line in in_file:
                line = line.strip()
                parts = line.split('#')
                kiosk = Kiosk(int(parts[0]), parts[1],parts[2],parts[3],parts[4])
                kiosk = {"kiosk_id": int(parts[0]), "title": parts[1],"genre": parts[2],"rental_price": parts[3],"availability_status": parts[4],"kiosk_location": parts[5], "total_copies": parts[5]}

                self._kiosks.append(kiosk)