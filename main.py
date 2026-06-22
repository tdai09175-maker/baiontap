class Student:
    def __init__(self,id,name,theory_score,practice_score,project_score):
        self.id = id
        self.name=name
        self.__theory_score=theory_score
        self.__practice_score = practice_score
        self.__project_score = project_score
        self.__final_score = 0
        self.__academic_rank=''

    @property
    def theory_score(self):
        return self.__theory_score
    @theory_score.setter
    def theory_score(self,theory_score):
         self.__theory_score = theory_score
    
    @property
    def practice_score(self):
         return self.__practice_score
         
    @practice_score.setter
    def practice_score(self,practice_score):
         self.__practice_score = practice_score

    @property
    def project_score(self):
        return self.__project_score
    @project_score.setter
    def project_score(self,project_score):
         self.__project_score = project_score
    
    @property
    def final_score(self):
        return self.__final_score
    
    @property
    def academic_rank(self):
        return self.__academic_rank
    
  
    


    def calculate_final_score(self):
        self.__final_score = (self.__theory_score * 0.2) +(self.__practice_score*0.3)+(self.__project_score*0.5)
    
    def classify_academic_rank(self):
        if self.__final_score >=8.5:
            self.__academic_rank ='Giỏi'
        elif self.__final_score >= 7.0 and self.__final_score < 8.5:
            self.__academic_rank='Khá'
        elif self.__final_score >= 5.0 and self.__final_score < 7.0:
            self.__academic_rank ='Trung bình'
        
        else:
            self.__academic_rank='Yếu'

class StudentManager :
    def __init__(self):
        self.students = []

    def add_student(self):
        flag=False
        student_id = input('Hãy nhập mã sinh viên:').strip().upper()
        if student_id=='':
            print('Không được để trống')
            return
        for i in range(0,len(self.students)):
            if student_id == self.students[i].id:
                flag=True
                print('Trùng id sinh viên')
                return


        student_name = input('Hãy nhập họ tên sinh viên:').title().strip()
        if student_name=='':
            print('Không được để trống')
            return
        stu_theory_score = float(input('Hãy nhập điểm lí thuyết:'))
        if not stu_theory_score >=0 and stu_theory_score <=10:
            print('Điểm không hợp lệ')
            return
        stu_practice_score = float(input('Hãy nhập điểm thực hành:'))
        if not stu_practice_score >=0 and stu_practice_score <=10:
            print('Điểm không hợp lệ')
            return
        stu_project_score = float(input('Hãy nhập điểm dự án:'))
        if not stu_project_score >=0 and stu_project_score <=10:
            print('Điểm không hợp lệ')
            return

        new_student = Student(student_id,student_name,stu_theory_score,stu_practice_score,stu_project_score)
        new_student.calculate_final_score()
        new_student.classify_academic_rank()
        self.students.append(new_student)
        print('Thêm thành công')
    
    def show_all(self):
        print('===Danh sách sinh viên===')
        if len(self.students)==0:
            print('Không có sinh viên nào')
        else:
            for i in range(0,len(self.students)):
                print(f'{self.students[i].id} | {self.students[i].name} | {self.students[i].theory_score} | {self.students[i].practice_score}| {self.students[i].project_score} | {self.students[i].final_score} | { self.students[i].academic_rank}')

    def update_score(self):
        search_id = input('Nhập id bạn cần cập nhập:').strip().upper()
        flag=False
        for i in range(0,len(self.students)):
            if search_id == self.students[i].id:
                flag= True
                new_theory_score= float(input('Bạn hãy nhập điểm lí thuyết:'))
                new_practice_score= float(input('Bạn hãy nhập điểm thực hành:'))
                new_project_score= float(input('Bạn hãy nhập điểm dự án:'))

                if not new_theory_score >=0 and new_theory_score <=10:
                    print('Điểm không hợp lệ')
                    return
                elif not new_practice_score >=0 and new_practice_score <=10:
                    print('Điểm không hợp lệ')
                    return
                elif not new_project_score >=0 and new_project_score <=10:
                    print('Điểm không hợp lệ')
                    return
                else:
                    self.students[i].theory_score = new_theory_score
                    self.students[i].practice_score = new_practice_score
                    self.students[i].project_score = new_project_score
                    self.students[i].calculate_final_score()
                    self.students[i].classify_academic_rank()
                    print('Cập nhập thành công')

        if not flag:
            print('Tìm không thấy')

    def delete_score(self):
        delete_id = input('Hãy nhập id cần xóa:').strip().upper()
        flag=False
        for i in range(0,len(self.students)):
            if delete_id == self.students[i].id:
                flag=True
                confirm = input('Bạn có chắc là muốn xóa không(Y/N):').strip().lower()
                if confirm == 'y':
                    self.students.pop(i)
                    print('Đã xóa thành công')
                else:
                    print('Dữ liệu sẽ đc dữ lại')
        
        if not flag:
            print('Tìm không thấy')
    
    def search_student(self):
        search_name = input('Nhập vào tên bạn cần tìm kiếm:').strip().title()
        flag=False
        print('Kết quả tìm kiếm')
        for i in range(0,len(self.students)):
            if search_name in self.students[i].name:
                flag=True
                print(f'{self.students[i].id} | {self.students[i].name} | {self.students[i].theory_score} | {self.students[i].practice_score}| {self.students[i].project_score} | {self.students[i].final_score} | { self.students[i].academic_rank}')
                
        
        if not flag:
            print('Tìm không thấy')

                
                

manager = StudentManager()
while True:
    print("""================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật thông tin sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên theo tên
6. Thoát
=====================================
""")
    choice= input('Hãy nhập lựa chọn của bạn:')
    match choice:
        case '1':
            manager.show_all()
        case '2':
            manager.add_student()
        case '3':
            manager.update_score()
        case '4':
            manager.delete_score()
        case '5':
            manager.search_student()
        case '6':
            print('Kết thúc')
            break
        
        

    
