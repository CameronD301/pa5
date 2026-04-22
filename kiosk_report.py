
class KioskReport:

    def print_kiosk_status(kiosks): #kiosk show stat
            for k in kiosks:
                print(k.kiosk_id, k.location, k.status)