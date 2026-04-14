from django.shortcuts import render

from django.http import HttpResponse
import MySQLdb
def student_rec(request):
    if request.method == 'POST':
        stu_id=request.POST.get('student_id')
        stu_name=request.POST.get('student_name')
        stu_class =request.POST.get('student_class')
        stu_age=request.POST.get('student_age')
        stu_marks=request.POST.get('student_marks')
        con =MySQLdb.connect(
            user = 'root',
            host = 'localhost',
            database='stu_pdbc',
            password='Madhu@123',
        )
        cursor =con.cursor()
        sql = '''CREATE TABLE IF NOT EXISTS student(
                    stu_id INT PRIMARY KEY,
                    stu_name VARCHAR(50),
                    stu_class INT,
                    stu_age INT,
                    stu_marks INT
                )'''
        
        cursor.execute(sql)
        data_insert ='''insert into student(stu_id,stu_name,stu_class,stu_age,stu_marks)values(%s,%s,%s,%s,%s)'''

        cursor.execute(data_insert,(
            stu_id,stu_name,stu_class,stu_age,stu_marks))
        con.commit()
        con.close()
        return HttpResponse('<h1 style="color:red">Data stored successfully!😍')
    return render(request,'app2/home.html')

        

