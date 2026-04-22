class Kiosk:
    def __init__(self,kiosk_id,location,status, machines,service):

        self._kiosk_id = kiosk_id
        self._kiosk_location = location
        self._availability_status = status == "True"
        self._kiosk_num_of_machines = int(machines)
        self._last_date_service = service


###Checkkkkkk
    def get_kiosk_id(self,kiosk_id):
        return kiosk_id
    def set_kiosk_id(self,kiosk_id):
        self._kiosk_id = kiosk_id
    def get_kiosk_location(self,location):
        return location
    def set_kiosk_location(self,location):
        self._kiosk_location = location
    def get_availability_status(self,status):
        return status
    def set_availability_status(self,status):
        self._availability_status = status
    def get_kiosk_num_of_machines(self,machines):
        return machines
    def set_kiosk_num_of_machines(self,machines):
        self._kiosk_num_of_machines = machines
    def get_last_date_service(self,service):
        return service
    def set_last_date_service(self,service):
        self._last_date_service = service
   
    def to_file(self):
        return f"{self._kiosk_id}#{self._kiosk_location}#{self._availability_status}#{self._kiosk_num_of_machines}#{self._last_date_service}"
    def __str__(self):
        return f"{self._kiosk_id}\t{self._kiosk_location}\t{self._availability_status}\t{self._kiosk_num_of_machines}\t{self._last_date_service}"
    
