class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}, {self.age} років, email: {self.email}"

def create_schedule(subjects, teachers):
    uncovered_subjects = set(subjects)
    selected_teachers = [] 
    
    while uncovered_subjects:
        best_teacher = None
        max_new_subjects = 0
        min_age = float('inf')
        
        for teacher in teachers:
            if teacher in selected_teachers:
                continue
                
            new_subjects = teacher.can_teach_subjects.intersection(uncovered_subjects)
            
            if len(new_subjects) > max_new_subjects:
                best_teacher = teacher
                max_new_subjects = len(new_subjects)
                min_age = teacher.age
            elif len(new_subjects) == max_new_subjects and teacher.age < min_age:
                best_teacher = teacher
                min_age = teacher.age
        
        if best_teacher is None:
            return None
        
        selected_teachers.append(best_teacher)
        
        assigned_subjects = best_teacher.can_teach_subjects.intersection(uncovered_subjects)
        best_teacher.assigned_subjects = assigned_subjects
        
        uncovered_subjects -= assigned_subjects
    
    return selected_teachers

if __name__ == '__main__':
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
    ]
    
    schedule = create_schedule(subjects, teachers)
    
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
