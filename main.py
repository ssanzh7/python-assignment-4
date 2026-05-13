from analytics.file_manager import FileManager
from analytics.data_loader import DataLoader
from analytics.analyser import GpaAnalyser, DummyAnalyser
from analytics.result_saver import ResultSaver
from analytics.report import Report

def main():
    filename = 'students.csv'
    
    # 1. Работа с файлами
    fm = FileManager(filename)
    try:
        fm.check_file()
    except FileNotFoundError as e:
        print(e)
        return
    fm.create_output_folder()

    # 2. Загрузка данных
    dl = DataLoader(filename)
    dl.load()

    # 3. Полиморфизм (Task 5)
    print("\n--- Running all analysers (Polymorphism) ---")
    analysers = [GpaAnalyser(dl.students), DummyAnalyser(dl.students)]
    for a in analysers:
        print(a) # Вызов __str__
        a.analyse()
        a.print_results()

    # 4. Ассоциация и Отчет (Task 4)
    print("\n--- Generating Final Report (Association) ---")
    # Используем результат первого анализатора
    active_analyser = analysers[0] 
    saver = ResultSaver(active_analyser.result, 'output/result.json')
    report = Report(active_analyser, saver)
    report.generate()

if __name__ == "__main__":
    main()