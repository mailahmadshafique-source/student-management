from file_manager import FileManager

class StudentManager:
    def __init__(self,filename):
        self.file_manager = FileManager(filename)
    def add_student(self,name,roll_no):
        record=f":{name},:{roll_no}"
        self.file_manager.save_student(record)
    def get_all_students(self):
        return self.file_manager.load_students()
    def delete_student(self,roll_no):
        self.file_manager.delete_student(roll_no)